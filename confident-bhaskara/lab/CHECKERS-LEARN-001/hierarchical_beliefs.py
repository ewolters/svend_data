"""
Hierarchical Belief System - CHECKERS-LEARN-001
================================================

Implements a hierarchical belief management system that addresses
state space explosion by maintaining beliefs at multiple abstraction levels.

Hierarchy:
- L3 (Exact): Specific board position + move (current, 30K+ states)
- L2 (Features): Strategic feature combination (500-1000 states)
- L1 (MoveClass): Move type + basic context (20-50 states)
- L0 (Prior): Uniform prior (1 state, always available)

Query Strategy:
1. Check L3 - if sufficient samples, use it
2. Fall back to L2 - primary learning level
3. Fall back to L1 - coarse generalization
4. Fall back to L0 - uniform prior (0.5)

Update Strategy:
- Update ALL applicable levels on observation
- Weight updates by level (L2 gets highest weight)
- Enables fast generalization with fine-grained learning

Standard: BOOT-001 Phase 1 Enhancement
"""

from dataclasses import dataclass, field
from typing import Dict, Optional, Tuple, Any, List
from collections import defaultdict
import math
import random

from feature_extractor import (
    CheckersFeatureExtractor,
    L2Features,
    L1Features,
    MoveType,
)
from checkers_engine import BoardState, Move, PieceType


@dataclass
class BetaDistribution:
    """
    Beta distribution for confidence tracking.

    Beta(alpha, beta) represents our belief about success probability.
    - Mean = alpha / (alpha + beta)
    - Variance = (alpha * beta) / ((alpha + beta)^2 * (alpha + beta + 1))
    """
    alpha: float = 1.0
    beta_param: float = 1.0

    # Governance bounds (CGS-BOOT-PARAM-001)
    ALPHA_MIN = 0.1
    ALPHA_MAX = 10000.0
    BETA_MIN = 0.1
    BETA_MAX = 10000.0

    @property
    def mean(self) -> float:
        """Expected success probability."""
        return self.alpha / (self.alpha + self.beta_param)

    @property
    def variance(self) -> float:
        """Variance of the distribution."""
        total = self.alpha + self.beta_param
        return (self.alpha * self.beta_param) / (total * total * (total + 1))

    @property
    def std(self) -> float:
        """Standard deviation."""
        return math.sqrt(self.variance)

    @property
    def sample_size(self) -> float:
        """Effective sample size (pseudo-observations)."""
        return self.alpha + self.beta_param - 2.0

    @property
    def uncertainty(self) -> float:
        """Normalized uncertainty (0 = certain, 1 = maximum uncertainty)."""
        return min(1.0, self.std / 0.5)

    def update(self, success: bool, weight: float = 1.0):
        """Update distribution with evidence."""
        if success:
            self.alpha = min(self.ALPHA_MAX, self.alpha + weight)
        else:
            self.beta_param = min(self.BETA_MAX, self.beta_param + weight)

        self.alpha = max(self.ALPHA_MIN, self.alpha)
        self.beta_param = max(self.BETA_MIN, self.beta_param)

    def sample(self) -> float:
        """Sample from the distribution (Thompson sampling)."""
        try:
            import numpy as np
            return np.random.beta(self.alpha, self.beta_param)
        except ImportError:
            return max(0.0, min(1.0, self.mean + random.gauss(0, self.std)))

    def credible_interval(self, level: float = 0.95) -> Tuple[float, float]:
        """Calculate credible interval."""
        try:
            from scipy.stats import beta
            lower_tail = (1 - level) / 2
            upper_tail = 1 - lower_tail
            return (
                float(beta.ppf(lower_tail, self.alpha, self.beta_param)),
                float(beta.ppf(upper_tail, self.alpha, self.beta_param))
            )
        except ImportError:
            z = 1.96
            return (
                max(0.0, self.mean - z * self.std),
                min(1.0, self.mean + z * self.std)
            )

    def copy(self) -> 'BetaDistribution':
        """Create a copy of this distribution."""
        return BetaDistribution(alpha=self.alpha, beta_param=self.beta_param)


@dataclass
class BeliefQuery:
    """Result of querying beliefs at multiple levels."""
    belief: BetaDistribution
    level: int  # 0-3, which level provided the belief
    level_name: str  # "L0", "L1", "L2", "L3"
    key: str  # The key used at that level
    sample_size: float  # Observations at that level

    @property
    def confidence_in_level(self) -> float:
        """How confident are we in this level's estimate?"""
        # More samples = more confidence in this level
        return min(1.0, self.sample_size / 10.0)


class HierarchicalBeliefSystem:
    """
    Manages beliefs at multiple abstraction levels.

    This is the core system for addressing state space explosion.
    Instead of treating every exact position as unique, we maintain
    beliefs at multiple levels of abstraction and use the most
    appropriate level based on available evidence.
    """

    # Thresholds for using each level
    L3_MIN_SAMPLES = 5.0   # Need 5+ observations to trust exact position
    L2_MIN_SAMPLES = 2.0   # Need 2+ observations to trust features
    L1_MIN_SAMPLES = 1.0   # Need 1+ observation to trust move class

    # Update weights for each level
    L3_UPDATE_WEIGHT = 0.3  # Lower weight - too specific
    L2_UPDATE_WEIGHT = 1.0  # Full weight - primary level
    L1_UPDATE_WEIGHT = 0.5  # Medium weight - generalization
    L0_UPDATE_WEIGHT = 0.0  # Never update prior

    def __init__(self, player_color: PieceType):
        """
        Initialize the hierarchical belief system.

        Args:
            player_color: The color this player is playing
        """
        self.player_color = player_color
        self.feature_extractor = CheckersFeatureExtractor(player_color)

        # Belief stores for each level
        self.l3_beliefs: Dict[str, BetaDistribution] = defaultdict(BetaDistribution)
        self.l2_beliefs: Dict[str, BetaDistribution] = defaultdict(BetaDistribution)
        self.l1_beliefs: Dict[str, BetaDistribution] = defaultdict(BetaDistribution)

        # L0 is a single uniform prior
        self.l0_belief = BetaDistribution(alpha=1.0, beta_param=1.0)

        # Statistics
        self.queries_by_level = {0: 0, 1: 0, 2: 0, 3: 0}
        self.updates_by_level = {0: 0, 1: 0, 2: 0, 3: 0}

    def query(self, state: BoardState, move: Move) -> BeliefQuery:
        """
        Query for the best available belief about a move.

        Implements hierarchical fallback:
        1. Try L3 (exact position) if sufficient samples
        2. Fall back to L2 (features) if sufficient samples
        3. Fall back to L1 (move class) if sufficient samples
        4. Fall back to L0 (prior)

        Returns a BeliefQuery with the belief and metadata about which level was used.
        """
        # Extract keys at all levels
        l3_key = self.feature_extractor.extract_l3_key(state, move)
        l2_features = self.feature_extractor.extract_l2(state, move)
        l2_key = f"L2:{l2_features.to_key()}"
        l1_features = self.feature_extractor.extract_l1(state, move)
        l1_key = f"L1:{l1_features.to_key()}"

        # Try L3 first
        if l3_key in self.l3_beliefs:
            l3_belief = self.l3_beliefs[l3_key]
            if l3_belief.sample_size >= self.L3_MIN_SAMPLES:
                self.queries_by_level[3] += 1
                return BeliefQuery(
                    belief=l3_belief,
                    level=3,
                    level_name="L3",
                    key=l3_key,
                    sample_size=l3_belief.sample_size,
                )

        # Try L2
        if l2_key in self.l2_beliefs:
            l2_belief = self.l2_beliefs[l2_key]
            if l2_belief.sample_size >= self.L2_MIN_SAMPLES:
                self.queries_by_level[2] += 1
                return BeliefQuery(
                    belief=l2_belief,
                    level=2,
                    level_name="L2",
                    key=l2_key,
                    sample_size=l2_belief.sample_size,
                )

        # Try L1
        if l1_key in self.l1_beliefs:
            l1_belief = self.l1_beliefs[l1_key]
            if l1_belief.sample_size >= self.L1_MIN_SAMPLES:
                self.queries_by_level[1] += 1
                return BeliefQuery(
                    belief=l1_belief,
                    level=1,
                    level_name="L1",
                    key=l1_key,
                    sample_size=l1_belief.sample_size,
                )

        # Fall back to L0
        self.queries_by_level[0] += 1
        return BeliefQuery(
            belief=self.l0_belief,
            level=0,
            level_name="L0",
            key="prior",
            sample_size=0,
        )

    def query_all_levels(self, state: BoardState, move: Move) -> Dict[str, BeliefQuery]:
        """
        Query beliefs at all levels (for analysis/debugging).

        Returns dict with keys "L0", "L1", "L2", "L3".
        """
        l3_key = self.feature_extractor.extract_l3_key(state, move)
        l2_features = self.feature_extractor.extract_l2(state, move)
        l2_key = f"L2:{l2_features.to_key()}"
        l1_features = self.feature_extractor.extract_l1(state, move)
        l1_key = f"L1:{l1_features.to_key()}"

        return {
            "L3": BeliefQuery(
                belief=self.l3_beliefs.get(l3_key, BetaDistribution()),
                level=3,
                level_name="L3",
                key=l3_key,
                sample_size=self.l3_beliefs.get(l3_key, BetaDistribution()).sample_size,
            ),
            "L2": BeliefQuery(
                belief=self.l2_beliefs.get(l2_key, BetaDistribution()),
                level=2,
                level_name="L2",
                key=l2_key,
                sample_size=self.l2_beliefs.get(l2_key, BetaDistribution()).sample_size,
            ),
            "L1": BeliefQuery(
                belief=self.l1_beliefs.get(l1_key, BetaDistribution()),
                level=1,
                level_name="L1",
                key=l1_key,
                sample_size=self.l1_beliefs.get(l1_key, BetaDistribution()).sample_size,
            ),
            "L0": BeliefQuery(
                belief=self.l0_belief,
                level=0,
                level_name="L0",
                key="prior",
                sample_size=0,
            ),
        }

    def update(
        self,
        state: BoardState,
        move: Move,
        success: bool,
        weight: float = 1.0,
    ) -> Dict[str, float]:
        """
        Update beliefs at all applicable levels.

        This is the key innovation: by updating multiple levels simultaneously,
        we get both fine-grained learning (L3) and fast generalization (L1, L2).

        Args:
            state: Board state when move was made
            move: The move that was made
            success: Whether the game was won
            weight: Base weight for the update (e.g., position weight)

        Returns:
            Dict of actual weights applied at each level
        """
        # Extract keys at all levels
        l3_key = self.feature_extractor.extract_l3_key(state, move)
        l2_features = self.feature_extractor.extract_l2(state, move)
        l2_key = f"L2:{l2_features.to_key()}"
        l1_features = self.feature_extractor.extract_l1(state, move)
        l1_key = f"L1:{l1_features.to_key()}"

        applied_weights = {}

        # Update L3 (exact position)
        l3_weight = weight * self.L3_UPDATE_WEIGHT
        if l3_weight > 0:
            self.l3_beliefs[l3_key].update(success, l3_weight)
            self.updates_by_level[3] += 1
            applied_weights["L3"] = l3_weight

        # Update L2 (features) - PRIMARY LEVEL
        l2_weight = weight * self.L2_UPDATE_WEIGHT
        if l2_weight > 0:
            self.l2_beliefs[l2_key].update(success, l2_weight)
            self.updates_by_level[2] += 1
            applied_weights["L2"] = l2_weight

        # Update L1 (move class)
        l1_weight = weight * self.L1_UPDATE_WEIGHT
        if l1_weight > 0:
            self.l1_beliefs[l1_key].update(success, l1_weight)
            self.updates_by_level[1] += 1
            applied_weights["L1"] = l1_weight

        # L0 is never updated (it's the prior)
        applied_weights["L0"] = 0.0

        return applied_weights

    def apply_vine_rot(
        self,
        state: BoardState,
        move: Move,
        strength: float,
    ) -> float:
        """
        Apply vine rot (failure propagation) at all levels.

        Args:
            state: Board state when move was made
            move: The move that was flagged
            strength: Propagation strength (decays with distance from loss)

        Returns:
            The mean confidence after vine rot
        """
        # Apply vine rot primarily at L2 level (where learning happens)
        l2_features = self.feature_extractor.extract_l2(state, move)
        l2_key = f"L2:{l2_features.to_key()}"

        # Weight by propagation strength
        rot_weight = strength * 0.5  # Half weight for vine rot vs direct observation
        self.l2_beliefs[l2_key].update(success=False, weight=rot_weight)

        # Also apply (lighter) rot at L1 for generalization
        l1_features = self.feature_extractor.extract_l1(state, move)
        l1_key = f"L1:{l1_features.to_key()}"
        self.l1_beliefs[l1_key].update(success=False, weight=rot_weight * 0.3)

        return self.l2_beliefs[l2_key].mean

    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about the belief system."""
        l3_beliefs = list(self.l3_beliefs.values())
        l2_beliefs = list(self.l2_beliefs.values())
        l1_beliefs = list(self.l1_beliefs.values())

        def belief_stats(beliefs: List[BetaDistribution], name: str) -> Dict:
            if not beliefs:
                return {f"{name}_count": 0}
            confidences = [b.mean for b in beliefs]
            sample_sizes = [b.sample_size for b in beliefs]
            return {
                f"{name}_count": len(beliefs),
                f"{name}_avg_confidence": sum(confidences) / len(confidences),
                f"{name}_avg_sample_size": sum(sample_sizes) / len(sample_sizes),
                f"{name}_high_confidence": sum(1 for c in confidences if c > 0.7),
                f"{name}_low_confidence": sum(1 for c in confidences if c < 0.3),
            }

        stats = {
            "total_beliefs": len(l3_beliefs) + len(l2_beliefs) + len(l1_beliefs),
            "queries_by_level": dict(self.queries_by_level),
            "updates_by_level": dict(self.updates_by_level),
        }
        stats.update(belief_stats(l3_beliefs, "l3"))
        stats.update(belief_stats(l2_beliefs, "l2"))
        stats.update(belief_stats(l1_beliefs, "l1"))

        # Calculate expected improvement from hierarchy
        if l2_beliefs:
            avg_l2_samples = sum(b.sample_size for b in l2_beliefs) / len(l2_beliefs)
        else:
            avg_l2_samples = 0

        if l3_beliefs:
            avg_l3_samples = sum(b.sample_size for b in l3_beliefs) / len(l3_beliefs)
        else:
            avg_l3_samples = 0

        stats["l2_vs_l3_sample_ratio"] = avg_l2_samples / max(0.001, avg_l3_samples)
        stats["compression_ratio"] = len(l3_beliefs) / max(1, len(l2_beliefs))

        return stats

    def get_learning_metrics(self) -> Dict[str, Any]:
        """Get detailed learning metrics (compatible with old API)."""
        l2_beliefs = list(self.l2_beliefs.values())

        if not l2_beliefs:
            return {"no_data": True}

        confidences = [b.mean for b in l2_beliefs]
        uncertainties = [b.uncertainty for b in l2_beliefs]
        sample_sizes = [b.sample_size for b in l2_beliefs]

        return {
            "total_beliefs": len(l2_beliefs),
            "avg_confidence": sum(confidences) / len(confidences),
            "min_confidence": min(confidences),
            "max_confidence": max(confidences),
            "avg_uncertainty": sum(uncertainties) / len(uncertainties),
            "avg_sample_size": sum(sample_sizes) / len(sample_sizes),
            "max_sample_size": max(sample_sizes),
            "high_confidence_moves": sum(1 for c in confidences if c > 0.7),
            "low_confidence_moves": sum(1 for c in confidences if c < 0.3),
        }


# Quick test
if __name__ == "__main__":
    from checkers_engine import CheckersEngine

    engine = CheckersEngine()
    state = engine.new_game()

    belief_system = HierarchicalBeliefSystem(PieceType.RED)

    moves = engine.get_valid_moves()
    print(f"Testing hierarchical beliefs on {len(moves)} moves...\n")

    # Query all moves
    print("Initial queries (before any learning):")
    for move in moves[:3]:
        query = belief_system.query(state, move)
        print(f"  {move}")
        print(f"    Level: {query.level_name}, Mean: {query.belief.mean:.3f}")

    # Simulate some learning
    print("\nSimulating 10 games worth of updates...")
    for i in range(10):
        success = i % 2 == 0  # Alternating wins/losses
        for move in moves:
            belief_system.update(state, move, success, weight=0.5)

    # Query again
    print("\nQueries after learning:")
    for move in moves[:3]:
        query = belief_system.query(state, move)
        all_levels = belief_system.query_all_levels(state, move)
        print(f"  {move}")
        print(f"    Best level: {query.level_name}, Mean: {query.belief.mean:.3f}, Samples: {query.sample_size:.1f}")
        for level_name, level_query in all_levels.items():
            print(f"      {level_name}: mean={level_query.belief.mean:.3f}, samples={level_query.sample_size:.1f}")

    # Print stats
    print("\nSystem stats:")
    stats = belief_system.get_stats()
    print(f"  L3 beliefs: {stats['l3_count']}")
    print(f"  L2 beliefs: {stats['l2_count']}")
    print(f"  L1 beliefs: {stats['l1_count']}")
    print(f"  Compression ratio (L3/L2): {stats['compression_ratio']:.1f}x")
    print(f"  L2 avg sample size: {stats.get('l2_avg_sample_size', 0):.1f}")
    print(f"  L3 avg sample size: {stats.get('l3_avg_sample_size', 0):.1f}")
