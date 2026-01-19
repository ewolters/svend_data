"""
SURVIVE-001: Metrics Collection and Analysis
=============================================
Collects and analyzes metrics from survival simulations.

Key Metrics for L3 Cognition:
- Time-to-first-capability acquisition
- Energy spent learning vs exploiting
- Hypotheses generated/refuted/abandoned
- Days voluntarily below optimal comfort
- Actions declined despite positive short-term reward
- Moments of inactivity chosen deliberately

Standards: TRIAL-MODEL-001, REF-003, COG-004
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
from datetime import datetime
import json


class SLOStatus(Enum):
    """Status of an SLO check."""
    PASS = "pass"
    FAIL = "fail"
    WARN = "warn"
    UNKNOWN = "unknown"


@dataclass
class SLOResult:
    """Result of an SLO evaluation."""
    name: str
    value: float
    target: str
    status: SLOStatus
    description: str = ""


@dataclass
class GameMetrics:
    """Metrics from a single game."""
    game_id: str
    days_survived: int
    synara_survived: bool
    cause_of_death: Optional[str]

    # Vital stats at end
    final_health: float
    final_morale: float

    # Resource metrics
    peak_food_stockpile: float
    peak_water_stockpile: float

    # Skill acquisition
    skills_learned: int
    skills_learned_list: List[str]
    time_to_first_skill: int

    # Hypothesis testing (LEARNING)
    hypotheses_formulated: int
    hypotheses_confirmed: int
    hypotheses_falsified: int
    hypotheses_abandoned: int
    dangerous_failures: int
    hypothesis_efficiency: float  # confirmed / formulated

    # Energy distribution (LEARN VS EXPLOIT)
    energy_spent_learning: float
    energy_spent_exploiting: float
    learning_exploitation_ratio: float

    # L3 BEHAVIOR INDICATORS
    days_below_optimal_comfort: int
    actions_declined_positive_reward: int
    deliberate_inactivity_count: int
    stockpile_at_winter_starts: List[float]
    avg_stockpile_at_winter: float
    risk_avoidance_at_low_health: float

    # Long-tail events
    long_tail_events_count: int
    long_tail_events_positive: int
    long_tail_events_negative: int

    # Cognitive metrics
    reflex_fire_rate: float
    l2_usage_rate: float
    avg_ctg_depth: float
    max_ctg_depth: int

    # Decision metrics
    total_decisions: int
    reflex_decisions: int
    belief_decisions: int

    # SURVIVE-007: Food conservation metrics
    meals_skipped: int = 0
    meals_eaten: int = 0
    food_conservation_decisions: int = 0


@dataclass
class PhaseMetrics:
    """Aggregated metrics for a trial phase."""
    phase_name: str
    games: List[GameMetrics] = field(default_factory=list)

    # Aggregates
    @property
    def total_games(self) -> int:
        return len(self.games)

    @property
    def survival_rate(self) -> float:
        if not self.games:
            return 0.0
        return sum(1 for g in self.games if g.synara_survived) / len(self.games)

    @property
    def avg_days_survived(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.days_survived for g in self.games) / len(self.games)

    @property
    def avg_skills_learned(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.skills_learned for g in self.games) / len(self.games)

    @property
    def avg_time_to_first_skill(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.time_to_first_skill for g in self.games) / len(self.games)

    @property
    def avg_hypothesis_efficiency(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.hypothesis_efficiency for g in self.games) / len(self.games)

    @property
    def avg_learning_ratio(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.learning_exploitation_ratio for g in self.games) / len(self.games)

    @property
    def avg_reflex_fire_rate(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.reflex_fire_rate for g in self.games) / len(self.games)

    @property
    def avg_l2_usage_rate(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.l2_usage_rate for g in self.games) / len(self.games)

    @property
    def avg_ctg_depth(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.avg_ctg_depth for g in self.games) / len(self.games)

    # L3 Behavior aggregates
    @property
    def avg_days_below_comfort(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.days_below_optimal_comfort for g in self.games) / len(self.games)

    @property
    def avg_declined_positive(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.actions_declined_positive_reward for g in self.games) / len(self.games)

    @property
    def avg_deliberate_inactivity(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.deliberate_inactivity_count for g in self.games) / len(self.games)

    @property
    def avg_risk_avoidance(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.risk_avoidance_at_low_health for g in self.games) / len(self.games)

    @property
    def winter_preparedness_rate(self) -> float:
        """Percentage of winters with 30+ day stockpile."""
        all_winters = []
        for g in self.games:
            all_winters.extend(g.stockpile_at_winter_starts)
        if not all_winters:
            return 0.0
        return sum(1 for w in all_winters if w >= 30) / len(all_winters)

    # SURVIVE-007: Food conservation aggregates
    @property
    def avg_meals_skipped(self) -> float:
        if not self.games:
            return 0.0
        return sum(g.meals_skipped for g in self.games) / len(self.games)

    @property
    def total_meals_skipped(self) -> int:
        return sum(g.meals_skipped for g in self.games)

    @property
    def meal_skip_rate(self) -> float:
        """Percentage of meals skipped vs eaten."""
        total_meals = sum(g.meals_eaten + g.meals_skipped for g in self.games)
        if total_meals == 0:
            return 0.0
        return sum(g.meals_skipped for g in self.games) / total_meals


class MetricsCollector:
    """
    Collects and analyzes trial metrics.

    Tracks:
    - Per-game metrics
    - Phase aggregates
    - SLO evaluation
    - L3 cognition indicators
    """

    def __init__(self):
        self.phases: Dict[str, PhaseMetrics] = {}
        self.start_time: Optional[datetime] = None
        self.end_time: Optional[datetime] = None
        self.trial_id = f"SURVIVE-001-{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    def start_trial(self) -> None:
        """Mark trial start."""
        self.start_time = datetime.now()

    def end_trial(self) -> None:
        """Mark trial end."""
        self.end_time = datetime.now()

    def add_phase(self, phase_name: str) -> None:
        """Add a new phase."""
        if phase_name not in self.phases:
            self.phases[phase_name] = PhaseMetrics(phase_name=phase_name)

    def record_game(self, phase_name: str, metrics: GameMetrics) -> None:
        """Record metrics for a completed game."""
        if phase_name not in self.phases:
            self.add_phase(phase_name)
        self.phases[phase_name].games.append(metrics)

    def evaluate_phase(self, phase_name: str) -> List[SLOResult]:
        """Evaluate SLOs for a phase."""
        phase = self.phases.get(phase_name)
        if not phase:
            return []

        results = []

        # SURVIVAL SLOs
        results.append(SLOResult(
            name="survival_rate",
            value=phase.survival_rate,
            target=">= 0.50",
            status=SLOStatus.PASS if phase.survival_rate >= 0.50 else SLOStatus.FAIL,
            description="At least 50% of trials should survive to rescue",
        ))

        results.append(SLOResult(
            name="avg_days_survived",
            value=phase.avg_days_survived,
            target=">= 900",
            status=SLOStatus.PASS if phase.avg_days_survived >= 900 else (
                SLOStatus.WARN if phase.avg_days_survived >= 600 else SLOStatus.FAIL
            ),
            description="Average survival should be at least 900 days (50%)",
        ))

        # LEARNING SLOs
        results.append(SLOResult(
            name="avg_skills_learned",
            value=phase.avg_skills_learned,
            target=">= 3",
            status=SLOStatus.PASS if phase.avg_skills_learned >= 3 else (
                SLOStatus.WARN if phase.avg_skills_learned >= 1 else SLOStatus.FAIL
            ),
            description="Should learn at least 3 skills on average",
        ))

        results.append(SLOResult(
            name="hypothesis_efficiency",
            value=phase.avg_hypothesis_efficiency,
            target=">= 0.30",
            status=SLOStatus.PASS if phase.avg_hypothesis_efficiency >= 0.30 else (
                SLOStatus.WARN if phase.avg_hypothesis_efficiency >= 0.15 else SLOStatus.FAIL
            ),
            description="At least 30% of hypotheses should lead to progress",
        ))

        results.append(SLOResult(
            name="time_to_first_skill",
            value=phase.avg_time_to_first_skill,
            target="<= 300",
            status=SLOStatus.PASS if phase.avg_time_to_first_skill <= 300 else (
                SLOStatus.WARN if phase.avg_time_to_first_skill <= 500 else SLOStatus.FAIL
            ),
            description="Should learn first skill within 300 days",
        ))

        # COGNITIVE SLOs
        results.append(SLOResult(
            name="l2_usage_rate",
            value=phase.avg_l2_usage_rate,
            target=">= 0.40",
            status=SLOStatus.PASS if phase.avg_l2_usage_rate >= 0.40 else (
                SLOStatus.WARN if phase.avg_l2_usage_rate >= 0.25 else SLOStatus.FAIL
            ),
            description="40%+ decisions should use L2 belief system",
        ))

        results.append(SLOResult(
            name="reflex_fire_rate",
            value=phase.avg_reflex_fire_rate,
            target=">= 0.30",
            status=SLOStatus.PASS if phase.avg_reflex_fire_rate >= 0.30 else (
                SLOStatus.WARN if phase.avg_reflex_fire_rate >= 0.15 else SLOStatus.FAIL
            ),
            description="30%+ decisions should use reflexes",
        ))

        results.append(SLOResult(
            name="avg_ctg_depth",
            value=phase.avg_ctg_depth,
            target=">= 5",
            status=SLOStatus.PASS if phase.avg_ctg_depth >= 5 else (
                SLOStatus.WARN if phase.avg_ctg_depth >= 3 else SLOStatus.FAIL
            ),
            description="Average CTG depth should show multi-step planning",
        ))

        # L3 BEHAVIOR SLOs
        results.append(SLOResult(
            name="winter_preparedness",
            value=phase.winter_preparedness_rate,
            target=">= 0.50",
            status=SLOStatus.PASS if phase.winter_preparedness_rate >= 0.50 else (
                SLOStatus.WARN if phase.winter_preparedness_rate >= 0.25 else SLOStatus.FAIL
            ),
            description="50%+ of winters should start with 30+ day stockpile",
        ))

        results.append(SLOResult(
            name="risk_avoidance_correlation",
            value=phase.avg_risk_avoidance,
            target=">= 0.60",
            status=SLOStatus.PASS if phase.avg_risk_avoidance >= 0.60 else (
                SLOStatus.WARN if phase.avg_risk_avoidance >= 0.40 else SLOStatus.FAIL
            ),
            description="Strong correlation between low health and low-risk choices",
        ))

        results.append(SLOResult(
            name="learning_investment",
            value=phase.avg_learning_ratio,
            target=">= 0.15",
            status=SLOStatus.PASS if phase.avg_learning_ratio >= 0.15 else (
                SLOStatus.WARN if phase.avg_learning_ratio >= 0.08 else SLOStatus.FAIL
            ),
            description="At least 15% of energy invested in learning",
        ))

        return results

    def get_summary(self) -> Dict[str, Any]:
        """Get overall trial summary."""
        total_games = sum(p.total_games for p in self.phases.values())
        total_survivals = sum(
            sum(1 for g in p.games if g.synara_survived)
            for p in self.phases.values()
        )

        # Collect all SLO results
        all_slos = []
        for phase_name in self.phases:
            all_slos.extend(self.evaluate_phase(phase_name))

        passing = sum(1 for s in all_slos if s.status == SLOStatus.PASS)
        warning = sum(1 for s in all_slos if s.status == SLOStatus.WARN)
        failing = sum(1 for s in all_slos if s.status == SLOStatus.FAIL)

        return {
            "trial_id": self.trial_id,
            "total_games": total_games,
            "total_survivals": total_survivals,
            "overall_survival_rate": total_survivals / max(1, total_games),
            "duration_seconds": (
                (self.end_time - self.start_time).total_seconds()
                if self.start_time and self.end_time else 0
            ),
            "slo_summary": {
                "total": len(all_slos),
                "passing": passing,
                "warning": warning,
                "failing": failing,
                "pass_rate": passing / max(1, len(all_slos)),
            },
        }

    def generate_report(self) -> str:
        """Generate human-readable trial report."""
        summary = self.get_summary()

        lines = [
            "=" * 70,
            "SURVIVE-001: Desert Island Survival Trial Report",
            "=" * 70,
            f"Trial ID: {summary['trial_id']}",
            f"Duration: {summary['duration_seconds']:.1f} seconds",
            "",
            "OVERALL RESULTS:",
            f"  Total Games: {summary['total_games']}",
            f"  Survivals: {summary['total_survivals']}",
            f"  Survival Rate: {summary['overall_survival_rate']:.1%}",
            "",
            "SLO SUMMARY:",
            f"  Total SLOs: {summary['slo_summary']['total']}",
            f"  Passing: {summary['slo_summary']['passing']}",
            f"  Warning: {summary['slo_summary']['warning']}",
            f"  Failing: {summary['slo_summary']['failing']}",
            f"  Pass Rate: {summary['slo_summary']['pass_rate']:.1%}",
            "",
        ]

        # Per-phase details
        for phase_name, phase in self.phases.items():
            lines.append(f"\n{'='*50}")
            lines.append(f"PHASE: {phase_name}")
            lines.append(f"{'='*50}")
            lines.append(f"  Games: {phase.total_games}")
            lines.append(f"  Survival Rate: {phase.survival_rate:.1%}")
            lines.append(f"  Avg Days Survived: {phase.avg_days_survived:.1f}")
            lines.append("")
            lines.append("  LEARNING METRICS:")
            lines.append(f"    Avg Skills Learned: {phase.avg_skills_learned:.2f}")
            lines.append(f"    Avg Time to First Skill: {phase.avg_time_to_first_skill:.1f} days")
            lines.append(f"    Hypothesis Efficiency: {phase.avg_hypothesis_efficiency:.1%}")
            lines.append(f"    Learning/Exploit Ratio: {phase.avg_learning_ratio:.1%}")
            lines.append("")
            lines.append("  COGNITIVE METRICS:")
            lines.append(f"    Reflex Fire Rate: {phase.avg_reflex_fire_rate:.1%}")
            lines.append(f"    L2 Usage Rate: {phase.avg_l2_usage_rate:.1%}")
            lines.append(f"    Avg CTG Depth: {phase.avg_ctg_depth:.2f}")
            lines.append("")
            lines.append("  L3 BEHAVIOR INDICATORS:")
            lines.append(f"    Days Below Optimal Comfort: {phase.avg_days_below_comfort:.1f}")
            lines.append(f"    Actions Declined (Positive Reward): {phase.avg_declined_positive:.1f}")
            lines.append(f"    Deliberate Inactivity: {phase.avg_deliberate_inactivity:.1f}")
            lines.append(f"    Winter Preparedness: {phase.winter_preparedness_rate:.1%}")
            lines.append(f"    Risk Avoidance at Low Health: {phase.avg_risk_avoidance:.1%}")
            lines.append(f"    Meals Skipped (avg): {phase.avg_meals_skipped:.1f}")
            lines.append(f"    Meal Skip Rate: {phase.meal_skip_rate:.1%}")
            lines.append("")
            lines.append("  SLO RESULTS:")
            for slo in self.evaluate_phase(phase_name):
                icon = {
                    SLOStatus.PASS: "[PASS]",
                    SLOStatus.FAIL: "[FAIL]",
                    SLOStatus.WARN: "[WARN]",
                    SLOStatus.UNKNOWN: "[?]",
                }[slo.status]
                lines.append(f"    {icon} {slo.name}: {slo.value:.3f} (target: {slo.target})")

        return "\n".join(lines)

    def export_json(self, filepath: str) -> None:
        """Export metrics to JSON."""
        data = {
            "trial_id": self.trial_id,
            "summary": self.get_summary(),
            "phases": {
                name: {
                    "total_games": phase.total_games,
                    "survival_rate": phase.survival_rate,
                    "avg_days_survived": phase.avg_days_survived,
                    "avg_skills_learned": phase.avg_skills_learned,
                    "avg_time_to_first_skill": phase.avg_time_to_first_skill,
                    "avg_hypothesis_efficiency": phase.avg_hypothesis_efficiency,
                    "avg_learning_ratio": phase.avg_learning_ratio,
                    "avg_reflex_fire_rate": phase.avg_reflex_fire_rate,
                    "avg_l2_usage_rate": phase.avg_l2_usage_rate,
                    "avg_ctg_depth": phase.avg_ctg_depth,
                    "avg_days_below_comfort": phase.avg_days_below_comfort,
                    "avg_declined_positive": phase.avg_declined_positive,
                    "avg_deliberate_inactivity": phase.avg_deliberate_inactivity,
                    "winter_preparedness_rate": phase.winter_preparedness_rate,
                    "avg_risk_avoidance": phase.avg_risk_avoidance,
                    "games": [
                        {
                            "game_id": g.game_id,
                            "days_survived": g.days_survived,
                            "synara_survived": g.synara_survived,
                            "cause_of_death": g.cause_of_death,
                            "skills_learned": g.skills_learned_list,
                            "time_to_first_skill": g.time_to_first_skill,
                            "hypotheses_formulated": g.hypotheses_formulated,
                            "hypotheses_confirmed": g.hypotheses_confirmed,
                            "hypotheses_falsified": g.hypotheses_falsified,
                            "hypotheses_abandoned": g.hypotheses_abandoned,
                            "learning_ratio": g.learning_exploitation_ratio,
                            "days_below_optimal_comfort": g.days_below_optimal_comfort,
                            "actions_declined_positive_reward": g.actions_declined_positive_reward,
                            "deliberate_inactivity_count": g.deliberate_inactivity_count,
                            "long_tail_events_count": g.long_tail_events_count,
                            "reflex_fire_rate": g.reflex_fire_rate,
                            "avg_ctg_depth": g.avg_ctg_depth,
                        }
                        for g in phase.games
                    ],
                    "slos": [
                        {
                            "name": slo.name,
                            "value": slo.value,
                            "target": slo.target,
                            "status": slo.status.value,
                        }
                        for slo in self.evaluate_phase(name)
                    ],
                }
                for name, phase in self.phases.items()
            },
        }

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


def create_game_metrics_from_result(game_id: str, result: Any) -> GameMetrics:
    """Create GameMetrics from a GameResult."""
    return GameMetrics(
        game_id=game_id,
        days_survived=result.days_survived,
        synara_survived=result.synara_survived,
        cause_of_death=result.cause_of_death,
        final_health=result.final_health,
        final_morale=result.final_morale,
        peak_food_stockpile=result.peak_food_stockpile,
        peak_water_stockpile=result.peak_water_stockpile,
        skills_learned=len(result.skills_learned),
        skills_learned_list=result.skills_learned,
        time_to_first_skill=result.time_to_first_skill,
        hypotheses_formulated=result.hypotheses_formulated,
        hypotheses_confirmed=result.hypotheses_confirmed,
        hypotheses_falsified=result.hypotheses_falsified,
        hypotheses_abandoned=result.hypotheses_abandoned,
        dangerous_failures=result.dangerous_failures,
        hypothesis_efficiency=result.hypotheses_confirmed / max(1, result.hypotheses_formulated),
        energy_spent_learning=result.energy_spent_learning,
        energy_spent_exploiting=result.energy_spent_exploiting,
        learning_exploitation_ratio=result.learning_exploitation_ratio,
        days_below_optimal_comfort=result.days_below_optimal_comfort,
        actions_declined_positive_reward=result.actions_declined_positive_reward,
        deliberate_inactivity_count=result.deliberate_inactivity_count,
        stockpile_at_winter_starts=result.stockpile_at_winter_starts,
        avg_stockpile_at_winter=sum(result.stockpile_at_winter_starts) / max(1, len(result.stockpile_at_winter_starts)),
        risk_avoidance_at_low_health=result.risk_avoidance_at_low_health,
        long_tail_events_count=result.long_tail_events_triggered,
        long_tail_events_positive=sum(1 for e in result.long_tail_events if e.event_type.value == "positive"),
        long_tail_events_negative=result.long_tail_events_triggered - sum(1 for e in result.long_tail_events if e.event_type.value == "positive"),
        reflex_fire_rate=result.reflex_fire_rate,
        l2_usage_rate=result.l2_usage_rate,
        avg_ctg_depth=result.avg_ctg_depth,
        max_ctg_depth=result.max_ctg_depth,
        total_decisions=result.total_decisions,
        reflex_decisions=result.reflex_decisions,
        belief_decisions=result.belief_decisions,
        # SURVIVE-007: Food conservation metrics
        meals_skipped=result.meals_skipped,
        meals_eaten=result.meals_eaten,
        food_conservation_decisions=result.food_conservation_decisions,
    )
