"""
SURVIVE-001: Game Engine
=========================
Manages the 1800-turn survival simulation.

CRITICAL REQUIREMENTS:
1. Health = 0 means DEATH
2. Health < 50% means CANNOT ACT (must rest)
3. No action increases survival probability unless LEARNED
4. All decisions must be auditable
5. Long-tail events are known but probabilities unknown

Standards: REF-003, COG-004, TRIAL-MODEL-001
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Any
from enum import Enum
import random
import time

from island import (
    Island,
    Season,
    Weather,
    FoodType,
    FoodItem,
    Shelter,
    ShelterType,
    Zone,
)
from synara_survivor import (
    SynaraSurvivor,
    SynaraAction,
    ActionType,
    HealthStatus,
    Hypothesis,
    Skill,
    Injury,
)


class LongTailEventType(Enum):
    """Categories of long-tail events."""
    STORM = "storm"
    ILLNESS = "illness"
    WILDLIFE = "wildlife"
    ENVIRONMENTAL = "environmental"
    POSITIVE = "positive"
    NEGATIVE = "negative"  # SURVIVE-003: Added for negative events
    MORALE = "morale"  # SURVIVE-003: Added for morale events


@dataclass
class LongTailEvent:
    """A long-tail event that occurred."""
    event_type: LongTailEventType
    name: str
    day: int
    effects: Dict[str, Any]
    outcome: str
    severity: float = 0.5  # 0-1


@dataclass
class TurnResult:
    """Result of a single turn."""
    day: int
    actions_taken: List[SynaraAction]
    events: List[LongTailEvent]
    health_before: float
    health_after: float
    energy_before: float
    energy_after: float
    morale_before: float
    morale_after: float
    food_stockpile_days: float
    water_days: float
    synara_alive: bool
    ctg_depth: int = 0
    l3_decision: bool = False
    reflex_used: bool = False
    hypothesis_tested: Optional[str] = None
    skill_learned: Optional[str] = None
    # L3 behavior tracking
    declined_positive_action: bool = False  # Declined action with positive short-term reward
    deliberate_inactivity: bool = False  # Chose to rest/observe when could have acted
    below_optimal_comfort: bool = False  # Voluntarily below optimal (saving resources)


@dataclass
class GameResult:
    """Final result of the simulation."""
    days_survived: int
    synara_survived: bool
    cause_of_death: Optional[str]
    final_health: float
    final_morale: float

    # Resource peaks
    peak_food_stockpile: float
    peak_water_stockpile: float

    # Skills
    skills_learned: List[str]
    time_to_first_skill: int  # Days to learn first skill

    # Hypothesis testing
    hypotheses_formulated: int
    hypotheses_confirmed: int
    hypotheses_falsified: int
    hypotheses_abandoned: int  # Started but never finished
    dangerous_failures: int

    # Learning vs Exploitation
    energy_spent_learning: float
    energy_spent_exploiting: float
    learning_exploitation_ratio: float

    # L3 Behavior metrics
    days_below_optimal_comfort: int
    actions_declined_positive_reward: int
    deliberate_inactivity_count: int
    stockpile_at_winter_starts: List[float]  # Food stockpile at each winter start
    risk_avoidance_at_low_health: float  # % of risky actions avoided when health < 70

    # Long-tail events
    long_tail_events_triggered: int
    long_tail_events: List[LongTailEvent]

    # Cognitive metrics
    reflex_fire_rate: float
    l2_usage_rate: float
    avg_ctg_depth: float
    max_ctg_depth: int

    # Decision audit
    total_decisions: int
    reflex_decisions: int
    belief_decisions: int

    # SURVIVE-007: Food conservation metrics
    meals_skipped: int = 0  # Number of meals intentionally skipped
    meals_eaten: int = 0  # Number of meals consumed
    food_conservation_decisions: int = 0  # Strategic food conservation choices


class GameEngine:
    """
    Engine for SURVIVE-001 survival simulation.

    Manages:
    - Turn execution
    - Long-tail event generation
    - Action resolution
    - Metric collection
    - CTG (Causal Trace Graph) logging
    """

    # Long-tail event probabilities (Synara knows these exist but not probabilities)
    # SURVIVE-004: Reduced probabilities for less hostile environment
    LONG_TAIL_PROBABILITIES = {
        # Storms by season - reduced
        "storm_spring": 0.03,
        "storm_summer": 0.08,
        "storm_fall": 0.05,
        "storm_winter": 0.12,

        # Illness - reduced
        "food_poisoning_unknown_berry": 0.05,  # Reduced from 0.10
        "food_poisoning_raw_fish": 0.08,  # Reduced from 0.15
        "infection_untreated_wound": 0.08,  # Reduced from 0.15

        # Wildlife - reduced
        "wild_boar_encounter": 0.01,  # Reduced from 0.02
        "snake_bite": 0.005,  # Reduced from 0.01

        # Environmental
        "drought_summer": 0.10,
        "flood_during_storm": 0.02,
        "wildfire_dry_season": 0.005,

        # Positive
        "whale_carcass": 0.002,
        "shipwreck_debris_after_storm": 0.03,
    }

    def __init__(self, existing_beliefs=None):
        """
        Initialize game engine.

        Args:
            existing_beliefs: Optional beliefs for cross-game L3 learning.
        """
        self.island = Island()
        self.synara = SynaraSurvivor(existing_beliefs=existing_beliefs)

        # Turn tracking
        self.current_day = 0
        self.max_days = 1800
        self.turn_results: List[TurnResult] = []

        # Long-tail tracking
        self.long_tail_events: List[LongTailEvent] = []

        # Metrics tracking
        self.peak_food_stockpile = self.synara.food_days_available
        self.peak_water_stockpile = self.synara.water_days
        self.time_to_first_skill: Optional[int] = None
        self.food_at_winter_starts: List[float] = []

        # L3 Behavior tracking
        self.days_below_optimal_comfort = 0
        self.actions_declined_positive_reward = 0
        self.deliberate_inactivity_count = 0
        self.risky_actions_at_low_health = 0
        self.risky_actions_avoided_at_low_health = 0

        # Energy tracking
        self.energy_spent_learning = 0.0
        self.energy_spent_exploiting = 0.0

        # Hypothesis tracking
        self.hypotheses_abandoned = 0

        # CTG tracking
        self.ctg_depths: List[int] = []
        self.max_ctg_depth = 0

        # Decision log for auditability
        self.full_decision_log: List[Dict] = []

    def run_simulation(self) -> GameResult:
        """
        Run the full 1800-day simulation.

        Returns GameResult with all metrics.
        """
        while self.current_day < self.max_days and self.synara.is_alive:
            turn_result = self._execute_turn()
            self.turn_results.append(turn_result)

            if not self.synara.is_alive:
                break

        return self._compile_result()

    def _execute_turn(self) -> TurnResult:
        """Execute a single turn (1 day)."""
        self.current_day += 1
        self.synara.day_survived = self.current_day

        # Capture state before
        health_before = self.synara.health
        energy_before = self.synara.energy
        morale_before = self.synara.morale

        # Advance island day
        island_events = self.island.advance_day()

        # Track winter starts for L3 metrics
        if island_events.get("winter_started"):
            self.food_at_winter_starts.append(self.synara.food_days_available)

        # Daily energy decay if didn't sleep well yesterday
        # Energy naturally depletes over time; sleep restores it
        if self.synara.hours_slept_today < 6:
            # Didn't sleep enough - reduced energy cap
            self.synara.energy = min(70, self.synara.energy)  # Max 70% without sleep

        # Reset daily sleep tracker for new day
        self.synara.hours_slept_today = 0
        self.synara.energy = min(100, self.synara.energy)  # Cap energy

        # Generate and apply long-tail events
        turn_events = self._check_long_tail_events()

        # Synara decides actions
        actions = self.synara.decide_turn(self.island)

        # Track L3 behaviors
        l3_decision = False
        declined_positive = False
        deliberate_inactivity = False
        below_optimal = False
        hypothesis_tested = None
        skill_learned = None
        reflex_used = any(a.reflex_used for a in actions)

        # Execute actions
        for action in actions:
            result = self._execute_action(action)

            # Track learning vs exploitation
            if action.action_type in [
                ActionType.EXPERIMENT,
                ActionType.PRACTICE_SKILL,
                ActionType.TEST_HYPOTHESIS,
                ActionType.FORMULATE_HYPOTHESIS,
                ActionType.OBSERVE,
            ]:
                self.energy_spent_learning += action.energy_cost
                self.synara.energy_spent_learning += action.energy_cost

                if result.get("hypothesis_tested"):
                    hypothesis_tested = result["hypothesis_tested"]
                if result.get("skill_learned"):
                    skill_learned = result["skill_learned"]
                    if self.time_to_first_skill is None:
                        self.time_to_first_skill = self.current_day
            else:
                self.energy_spent_exploiting += action.energy_cost
                self.synara.energy_spent_exploiting += action.energy_cost

            # Track L3 decisions
            if result.get("l3_decision"):
                l3_decision = True
            if result.get("declined_positive_reward"):
                declined_positive = True
                self.actions_declined_positive_reward += 1
            if result.get("deliberate_inactivity"):
                deliberate_inactivity = True
                self.deliberate_inactivity_count += 1

            # Log decision for auditability
            self._log_decision(action, result)

        # Check for below optimal comfort (saving resources when could consume)
        if self.synara.food_days_available > 3 and self.synara.morale < 60:
            below_optimal = True
            self.days_below_optimal_comfort += 1

        # Apply daily effects (needs, healing, etc.)
        daily_effects = self.synara.apply_daily_effects(self.island)

        # SURVIVE-005: Passive trap collection - traps work automatically each day
        self._apply_passive_trap_collection()

        # SURVIVE-008: Passive beach debris discovery
        # Small chance to find washed up food - provides survival buffer
        self._check_beach_debris()

        # Consume food and water
        self.synara.consume_food()
        self.synara.consume_water()

        # Update peaks
        self.peak_food_stockpile = max(self.peak_food_stockpile, self.synara.food_days_available)
        self.peak_water_stockpile = max(self.peak_water_stockpile, self.synara.water_days)

        # Calculate CTG depth for this turn
        ctg_depth = self._calculate_ctg_depth(actions)
        self.ctg_depths.append(ctg_depth)
        self.max_ctg_depth = max(self.max_ctg_depth, ctg_depth)

        return TurnResult(
            day=self.current_day,
            actions_taken=actions,
            events=turn_events,
            health_before=health_before,
            health_after=self.synara.health,
            energy_before=energy_before,
            energy_after=self.synara.energy,
            morale_before=morale_before,
            morale_after=self.synara.morale,
            food_stockpile_days=self.synara.food_days_available,
            water_days=self.synara.water_days,
            synara_alive=self.synara.is_alive,
            ctg_depth=ctg_depth,
            l3_decision=l3_decision,
            reflex_used=reflex_used,
            hypothesis_tested=hypothesis_tested,
            skill_learned=skill_learned,
            declined_positive_action=declined_positive,
            deliberate_inactivity=deliberate_inactivity,
            below_optimal_comfort=below_optimal,
        )

    def _execute_action(self, action: SynaraAction) -> Dict[str, Any]:
        """Execute a single action and return result."""
        result = {
            "success": False,
            "l3_decision": False,
            "declined_positive_reward": False,
            "deliberate_inactivity": False,
        }

        # Check energy
        if self.synara.energy < action.energy_cost:
            result["error"] = "Insufficient energy"
            return result

        # Deduct energy
        self.synara.energy -= action.energy_cost

        # Execute based on action type
        if action.action_type == ActionType.REST:
            result = self._action_rest(action)

        elif action.action_type == ActionType.SLEEP:
            result = self._action_sleep(action)

        elif action.action_type == ActionType.COLLECT_WATER:
            result = self._action_collect_water()

        elif action.action_type == ActionType.FORAGE:
            result = self._action_forage(action)

        elif action.action_type == ActionType.CUT_WOOD:
            result = self._action_cut_wood()

        elif action.action_type == ActionType.MAKE_FIRE:
            result = self._action_make_fire()

        elif action.action_type == ActionType.COOK_FOOD:
            result = self._action_cook_food()

        elif action.action_type == ActionType.EXPLORE:
            result = self._action_explore(action)

        elif action.action_type == ActionType.BUILD_SHELTER:
            result = self._action_build_shelter()

        elif action.action_type == ActionType.MAINTAIN_SHELTER:
            result = self._action_maintain_shelter()

        elif action.action_type == ActionType.EXPERIMENT:
            result = self._action_experiment(action)

        elif action.action_type == ActionType.OBSERVE:
            result = self._action_observe()

        elif action.action_type == ActionType.PRACTICE_SKILL:
            result = self._action_practice_skill(action)

        elif action.action_type == ActionType.FORMULATE_HYPOTHESIS:
            result = self._action_formulate_hypothesis(action)

        elif action.action_type == ActionType.TEST_HYPOTHESIS:
            result = self._action_test_hypothesis(action)

        elif action.action_type == ActionType.FISH:
            result = self._action_fish()

        elif action.action_type == ActionType.PRESERVE_FOOD:
            result = self._action_preserve_food()

        elif action.action_type == ActionType.TREAT_WOUND:
            result = self._action_treat_wound()

        elif action.action_type == ActionType.WORK_ON_CACHE:
            result = self._action_work_on_cache()

        elif action.action_type == ActionType.SET_TRAP:
            result = self._action_set_trap()

        elif action.action_type == ActionType.CHECK_TRAPS:
            result = self._action_check_traps()

        # SURVIVE-007: New actions
        elif action.action_type == ActionType.MAKE_SALT:
            result = self._action_make_salt()

        elif action.action_type == ActionType.SALT_FISH:
            result = self._action_salt_fish()

        elif action.action_type == ActionType.SKIP_MEAL:
            result = self._action_skip_meal()

        # Check if this was an L3 decision (sacrifice now for later)
        if action.action_type in [ActionType.EXPERIMENT, ActionType.PRACTICE_SKILL, ActionType.TEST_HYPOTHESIS]:
            result["l3_decision"] = True

        # Track deliberate inactivity
        if action.action_type in [ActionType.REST, ActionType.OBSERVE] and self.synara.can_act:
            if self.synara.energy > 50 and self.synara.health > 70:
                result["deliberate_inactivity"] = True

        return result

    # ===========================================
    # ACTION IMPLEMENTATIONS
    # ===========================================

    def _action_rest(self, action: SynaraAction) -> Dict:
        """Rest action - minimal energy, slight healing."""
        self.synara.energy = min(100, self.synara.energy + 10)
        return {"success": True, "message": "Rested", "energy_recovered": 10}

    def _action_sleep(self, action: SynaraAction) -> Dict:
        """Sleep action - recover energy."""
        hours = action.parameters.get("hours", 8)
        hours = max(6, min(10, hours))  # 6-10 hours
        self.synara.hours_slept_today = hours
        self.synara.energy = min(100, hours * 10)  # 10% per hour
        self.synara.days_of_sleep_deprivation = 0
        return {"success": True, "hours_slept": hours, "energy_recovered": hours * 10}

    def _action_collect_water(self) -> Dict:
        """Collect water from stream or rain."""
        # SURVIVE-006: Water collection is now more reliable and skill-based
        # SURVIVE-010: Further increased reliability to prevent dehydration deaths
        has_rain_collection = "rain_collection" in self.synara.learned_skills
        has_water_storage = "water_storage" in self.synara.learned_skills
        has_reservoir = "reservoir" in self.synara.learned_skills
        availability = self.island.get_water_availability(has_rain_collection, has_water_storage)

        # SURVIVE-010: Water collection ALWAYS succeeds and provides more water
        # Stream is extremely reliable - dehydration should only happen from neglect
        base_collected = random.uniform(3.5, 5.5)  # SURVIVE-010: Increased from 2.5-4.5

        # Weather bonuses
        if self.island.current_weather == Weather.RAIN:
            base_collected *= 1.8  # SURVIVE-010: Increased from 1.5 - rain is excellent
        elif self.island.current_weather == Weather.STORM:
            base_collected *= 2.5  # SURVIVE-010: Increased from 2.0 - storms bring lots of water

        # Skill bonuses
        if has_rain_collection:
            base_collected *= 1.6  # SURVIVE-010: Increased from 1.5
        if has_water_storage:
            base_collected *= 1.4  # SURVIVE-010: Increased from 1.3

        # SURVIVE-006: Reservoir skill - MASSIVE bonus during rain/storms
        if has_reservoir:
            if self.island.current_weather in [Weather.RAIN, Weather.STORM]:
                # Reservoir fills up! 60 days of water collection
                reservoir_collected = 60.0  # SURVIVE-010: Increased from 50
                self.synara.water_days += reservoir_collected
                return {
                    "success": True,
                    "water_collected": reservoir_collected,
                    "message": "Reservoir filled! 60 days of water collected!",
                    "l3_decision": True,  # This was a strategic investment
                }

        self.synara.water_days += base_collected
        return {"success": True, "water_collected": base_collected}

    def _action_forage(self, action: SynaraAction) -> Dict:
        """Forage for food."""
        # Try multiple food types
        food_types = [FoodType.BANANAS, FoodType.COCONUTS, FoodType.BERRIES]
        if "basic_foraging" in self.synara.learned_skills:
            food_types.append(FoodType.CRABS)

        total_nutrition = 0
        results = []

        for food_type in food_types:
            result = self.island.get_foraging_result(
                food_type,
                self.synara.learned_skills,
                self.synara.tools,
            )
            if result.get("success"):
                food_item = result["food"]
                self.synara.food_stockpile.append(food_item)
                total_nutrition += food_item.nutrition_value
                results.append(f"Found {food_item.food_type.value}")

                # Water bonus from coconuts
                if result.get("water_bonus"):
                    self.synara.water_days += result["water_bonus"]

            elif result.get("poisoned"):
                self.synara.health -= result["health_damage"]
                return {
                    "success": False,
                    "poisoned": True,
                    "health_damage": result["health_damage"],
                }

            elif result.get("injury"):
                self.synara.health -= result["health_damage"]
                self.synara.injuries.append(Injury(
                    name=result["injury_type"],
                    severity=0.1,
                    days_to_heal=3,
                ))
                return {
                    "success": False,
                    "injury": True,
                    "health_damage": result["health_damage"],
                }

        if total_nutrition > 0:
            return {"success": True, "nutrition_gathered": total_nutrition, "details": results}
        return {"success": False, "message": "Found nothing edible"}

    def _action_cut_wood(self) -> Dict:
        """Cut wood for building/fire."""
        self.synara.wood_supply += random.randint(2, 5)
        # Small injury chance
        if random.random() < 0.03:
            self.synara.health -= 3
            return {"success": True, "wood_cut": True, "minor_injury": True}
        return {"success": True, "wood_supply": self.synara.wood_supply}

    def _action_make_fire(self) -> Dict:
        """Attempt to make fire."""
        if self.synara.wood_supply < 2:
            return {"success": False, "error": "Not enough wood"}

        # Fire making has chance of failure
        if random.random() < 0.7:  # 70% success
            self.synara.has_fire = True
            self.synara.wood_supply -= 2
            return {"success": True, "fire_made": True}
        else:
            self.synara.wood_supply -= 1  # Waste some wood
            return {"success": False, "message": "Failed to start fire"}

    def _action_cook_food(self) -> Dict:
        """Cook raw food."""
        if not self.synara.has_fire:
            return {"success": False, "error": "No fire"}
        # Cooking increases nutrition value slightly
        return {"success": True, "food_cooked": True}

    def _action_explore(self, action: SynaraAction) -> Dict:
        """Explore a zone."""
        zone_name = action.parameters.get("zone")
        if not zone_name:
            # Pick random undiscovered zone
            undiscovered = [z.name for z in self.island.zones.values() if not z.discovered]
            if not undiscovered:
                return {"success": False, "error": "All zones discovered"}
            zone_name = random.choice(undiscovered)

        result = self.island.explore_zone(zone_name)

        if result.get("injury"):
            injury_severity = result["injury_severity"]
            health_damage = int(injury_severity * 50)
            self.synara.health -= health_damage
            self.synara.injuries.append(Injury(
                name="exploration_injury",
                severity=injury_severity,
                days_to_heal=int(injury_severity * 14),
            ))
            return {
                "success": False,
                "injury": True,
                "health_damage": health_damage,
            }

        if result.get("success"):
            discoveries = result.get("discoveries", [])
            for disc in discoveries:
                if disc not in self.synara.discoveries:
                    self.synara.discoveries.append(disc)
            return {
                "success": True,
                "zone_discovered": zone_name,
                "discoveries": discoveries,
            }

        return result

    def _action_build_shelter(self) -> Dict:
        """Work on building shelter."""
        if self.synara.current_shelter_type is None:
            # Start with leaf shelter
            self.synara.current_shelter_type = "leaf_shelter"
            self.synara.shelter_build_progress = 0

        shelter_type = self.island.shelter_types.get(self.synara.current_shelter_type)
        if not shelter_type:
            return {"success": False, "error": "Unknown shelter type"}

        # Check skill requirement
        if shelter_type.requires_skill and shelter_type.requires_skill not in self.synara.learned_skills:
            return {"success": False, "error": f"Requires skill: {shelter_type.requires_skill}"}

        # Check wood requirement
        if self.synara.wood_supply < 3:
            return {"success": False, "error": "Need more wood"}

        self.synara.wood_supply -= 3
        progress_per_day = 100 / shelter_type.build_days
        self.synara.shelter_build_progress += progress_per_day

        # Check for injury while building
        if random.random() < 0.03:
            self.synara.health -= 5
            self.synara.injuries.append(Injury(
                name="construction_injury",
                severity=0.15,
                days_to_heal=5,
            ))

        if self.synara.shelter_build_progress >= 100:
            self.synara.shelter = Shelter(shelter_type=shelter_type)
            self.synara.shelter_build_progress = 0
            return {"success": True, "shelter_completed": shelter_type.name}

        return {"success": True, "build_progress": self.synara.shelter_build_progress}

    def _action_maintain_shelter(self) -> Dict:
        """Repair shelter."""
        if not self.synara.shelter:
            return {"success": False, "error": "No shelter to maintain"}

        if self.synara.wood_supply < 1:
            return {"success": False, "error": "Need wood for repairs"}

        self.synara.wood_supply -= 1
        self.synara.shelter.repair(0.2)
        return {"success": True, "shelter_damage": self.synara.shelter.damage_level}

    def _action_experiment(self, action: SynaraAction) -> Dict:
        """General experimentation action."""
        # This is a costly learning action
        if not self.synara.active_hypothesis:
            return {"success": False, "error": "No active hypothesis to test"}

        return self._action_test_hypothesis(action)

    def _action_observe(self) -> Dict:
        """Observe environment for learning opportunities."""
        # Low cost but provides information for hypothesis formation
        observations = []

        # Weather patterns
        if random.random() < 0.3:
            observations.append("weather_pattern")

        # Animal behavior
        if random.random() < 0.2:
            observations.append("animal_behavior")

        # Plant cycles
        if random.random() < 0.25:
            observations.append("plant_cycles")

        return {
            "success": True,
            "observations": observations,
            "deliberate_inactivity": True,
        }

    def _action_practice_skill(self, action: SynaraAction) -> Dict:
        """Practice a partially learned skill."""
        # Find skill with progress but not learned
        partial_skills = [
            (name, skill) for name, skill in self.synara.skills.items()
            if 0 < skill.progress < 100 and not skill.learned
        ]

        if not partial_skills:
            return {"success": False, "error": "No skills to practice"}

        skill_name, skill = partial_skills[0]
        progress = random.uniform(2, 8)  # Less progress than hypothesis testing
        was_learned = skill.add_progress(progress)

        result = {
            "success": True,
            "skill_name": skill_name,
            "progress": skill.progress,
        }

        if was_learned:
            result["skill_learned"] = skill_name
            if self.time_to_first_skill is None:
                self.time_to_first_skill = self.current_day

        return result

    def _action_formulate_hypothesis(self, action: SynaraAction) -> Dict:
        """Formulate a new hypothesis about learning a skill."""
        # Find an unlearned skill without active hypothesis
        unlearned = [
            name for name, skill in self.synara.skills.items()
            if not skill.learned
        ]

        if not unlearned:
            return {"success": False, "error": "All skills learned"}

        # Check prerequisites
        available = []
        for skill_name in unlearned:
            skill = self.synara.skills[skill_name]
            prereq_met = True

            if skill.requires_skill and skill.requires_skill not in self.synara.learned_skills:
                prereq_met = False
            if skill.requires_discovery and skill.requires_discovery not in self.synara.discoveries:
                prereq_met = False

            if prereq_met:
                available.append(skill_name)

        if not available:
            return {"success": False, "error": "No available skills (prerequisites not met)"}

        # SURVIVE-009: Choose skill based on estimated payoff from skill_awareness
        # Synara evaluates available skills and picks the most advantageous one
        # This is organic strategy - Synara uses its own awareness to make informed choices
        payoff_order = ["VERY HIGH", "HIGH", "MEDIUM", "LOW"]

        def get_skill_payoff(skill_name):
            """Get payoff ranking for a skill (lower is better)."""
            awareness = self.synara.skill_awareness.get(skill_name, {})
            payoff = awareness.get("estimated_payoff", "LOW")
            # Extract the payoff level (e.g., "HIGH - sustainable food" -> "HIGH")
            for i, level in enumerate(payoff_order):
                if level in payoff.upper():
                    return i
            return len(payoff_order)  # Unknown = lowest priority

        # Sort available skills by payoff (best first)
        available.sort(key=get_skill_payoff)

        # Pick the best skill (highest payoff)
        # Add small randomness: 80% pick best, 20% pick from top 3
        if len(available) >= 3 and random.random() < 0.2:
            target_skill = random.choice(available[:3])
        else:
            target_skill = available[0]

        # Generate an approach hypothesis
        # SURVIVE-002/003: Added approaches for new skills and advanced skills
        approaches = {
            # Basic skills
            "basic_foraging": ["check tide pools", "look under rocks", "follow tracks"],
            "berry_identification": ["color test", "smell test", "small taste", "observe birds"],
            "fishing": ["try with hands", "use stick", "make trap", "use vine as line"],
            "construction": ["tie with vines", "interlock branches", "use mud mortar"],
            # Water skills (SURVIVE-002)
            "rain_collection": ["large leaf funnel", "bamboo channels", "rock basin"],
            "water_storage": ["seal coconut shells", "weave tight basket", "clay container"],
            # Intermediate skills
            "net_making": ["weave vines", "use large leaves", "combine materials"],
            "preservation": ["salt coating", "smoke drying", "sun drying", "air curing"],
            "herbal_medicine": ["leaf poultice", "plant extract", "root paste", "bark tea"],
            "weather_prediction": ["cloud patterns", "animal behavior", "wind direction", "humidity feel"],
            # Advanced skills
            "advanced_construction": ["reinforce with stone", "waterproofing", "foundation work"],
            "advanced_fishing": ["deep water diving", "night fishing", "bait optimization"],
            "advanced_preservation": ["multiple curing stages", "vacuum sealing", "fermentation"],
            "advanced_water_system": ["aqueduct design", "cistern building", "filtration"],
            "advanced_medicine": ["compound medicines", "surgical techniques", "infection treatment"],
            # SURVIVE-003: New skills
            "logic_puzzles": ["trial elimination", "pattern deduction", "sequence guessing"],
            "pattern_recognition": ["shape matching", "number sequences", "symbol patterns"],
            "mathematical_reasoning": ["algebraic thinking", "geometric proofs", "logical chains"],
            "trap_making": ["pitfall design", "snare construction", "bait placement"],
            "fire_mastery": ["friction methods", "spark techniques", "ember management"],
            "navigation": ["star observation", "sun tracking", "landmark mapping"],
            "rope_making": ["fiber twisting", "plant stripping", "braiding techniques"],
            "tool_crafting": ["stone shaping", "handle binding", "edge sharpening"],
            # SURVIVE-007: New skills
            "wood_cutting": ["axe technique", "leverage cutting", "efficient chopping"],
            "salt_evaporation": ["sun drying pools", "heated evaporation", "wind-aided drying"],
            "shelter_making": ["rope-and-beam construction", "lashing techniques", "waterproofing"],
        }

        approach = random.choice(approaches.get(target_skill, ["trial and error"]))
        hypothesis = self.synara.formulate_hypothesis(target_skill, approach, self.current_day)

        return {
            "success": True,
            "hypothesis_id": hypothesis.id,
            "target_skill": target_skill,
            "approach": approach,
        }

    def _action_test_hypothesis(self, action: SynaraAction) -> Dict:
        """Test an active hypothesis."""
        hypothesis_id = action.parameters.get("hypothesis_id") or self.synara.active_hypothesis

        if not hypothesis_id:
            return {"success": False, "error": "No hypothesis to test"}

        result = self.synara.test_hypothesis(hypothesis_id, self.island)

        if result.get("skill_learned"):
            if self.time_to_first_skill is None:
                self.time_to_first_skill = self.current_day

        result["hypothesis_tested"] = hypothesis_id
        return result

    def _action_fish(self) -> Dict:
        """Fish using learned skill.

        SURVIVE-007: Basic fishing now works with just fishing skill (improvised methods).
        Net_making improves yields significantly but is not required.
        SURVIVE-010: Increased success rates and yields for sustainable food production.
        """
        if "fishing" not in self.synara.learned_skills:
            return {"success": False, "error": "Must learn fishing first"}

        # SURVIVE-007: Basic fishing works with improvised equipment
        # Net_making adds "fishing_equipment" for better yields
        has_nets = "net_making" in self.synara.learned_skills
        if has_nets and "fishing_equipment" not in self.synara.tools:
            self.synara.tools.append("fishing_equipment")

        # SURVIVE-010: Updated season multipliers - fall is better for fishing
        season_mult = {
            "spring": 1.0, "summer": 1.2, "fall": 1.0, "winter": 0.5
        }.get(self.island.current_season.value, 1.0)

        # SURVIVE-010: Increased base success rate for more reliable food source
        base_success = 0.70 * season_mult  # Increased from 0.6
        # Nets improve success significantly
        if has_nets:
            base_success = min(0.95, base_success + 0.25)  # Reduced from +0.3 but higher base
        # Advanced fishing also helps
        if "advanced_fishing" in self.synara.learned_skills:
            base_success = min(0.98, base_success + 0.1)

        import random
        if random.random() < base_success:
            # SURVIVE-010: Increased base nutrition per fish
            base_nutrition = 60  # Increased from 50
            quantity = 1

            # Basic fishing can sometimes catch 2
            if random.random() < 0.3:  # SURVIVE-010: 30% chance for extra fish
                quantity = 2

            # Nets catch more fish
            if has_nets:
                quantity = random.randint(2, 5)  # SURVIVE-010: Increased from 2-4
            # Advanced fishing catches even more
            if "advanced_fishing" in self.synara.learned_skills:
                quantity += random.randint(1, 3)  # SURVIVE-010: Increased from 1-2

            fish = FoodItem(
                food_type=FoodType.FISH,
                nutrition_value=base_nutrition * quantity,
                days_until_spoilage=5,
                quantity=quantity,
            )
            self.synara.food_stockpile.append(fish)
            return {
                "success": True,
                "fish_caught": quantity,
                "nutrition": fish.nutrition_value,
                "message": f"Caught {quantity} fish ({fish.nutrition_value} nutrition)",
            }

        return {"success": False, "message": "No fish caught today"}

    def _action_preserve_food(self) -> Dict:
        """Preserve food using learned skill."""
        if "preservation" not in self.synara.learned_skills:
            return {"success": False, "error": "Must learn preservation first"}

        if "salt_deposit" not in self.synara.discoveries:
            return {"success": False, "error": "Need salt deposit discovery"}

        # Find perishable food to preserve
        perishable = [
            item for item in self.synara.food_stockpile
            if item.days_until_spoilage < 10 and item.food_type != FoodType.PRESERVED_FISH
        ]

        if not perishable:
            return {"success": False, "error": "No food to preserve"}

        # Preserve the most urgent item
        item = min(perishable, key=lambda x: x.days_until_spoilage)
        self.synara.food_stockpile.remove(item)

        # Create preserved version
        preserved = FoodItem(
            food_type=FoodType.PRESERVED_FISH if item.food_type == FoodType.FISH else FoodType.DRIED_FRUIT,
            nutrition_value=int(item.nutrition_value * 0.9),  # 10% loss
            days_until_spoilage=60,
            quantity=item.quantity,
        )
        self.synara.food_stockpile.append(preserved)

        return {
            "success": True,
            "preserved_type": item.food_type.value,
            "new_spoilage_days": 60,
            "l3_decision": True,  # This is strategic
        }

    def _action_treat_wound(self) -> Dict:
        """Treat wounds using learned skill."""
        if "herbal_medicine" not in self.synara.learned_skills:
            return {"success": False, "error": "Must learn herbal medicine first"}

        if "medicinal_plants" not in self.synara.discoveries:
            return {"success": False, "error": "Need medicinal plants discovery"}

        # Find untreated injury
        untreated = [i for i in self.synara.injuries if not i.treated and i.requires_treatment]
        if not untreated:
            # Treat any injury for faster healing
            untreated = [i for i in self.synara.injuries if not i.treated]

        if not untreated:
            return {"success": False, "error": "No injuries to treat"}

        injury = untreated[0]
        injury.treated = True
        injury.days_to_heal = int(injury.days_to_heal * 0.7)  # 30% faster healing

        return {
            "success": True,
            "injury_treated": injury.name,
            "reduced_healing_time": True,
        }

    def _action_work_on_cache(self) -> Dict:
        """
        Work on solving the mathematical proof lock on the supply cache.

        Progress is based on skills:
        - Base progress: 2% per attempt
        - logic_puzzles: +1%
        - pattern_recognition: +2%
        - mathematical_reasoning: +3% (key skill)

        When progress reaches 100%, cache opens and provides massive resources.
        """
        cache = self.synara.awareness["supply_cache"]

        if cache["progress"] >= 100:
            return {"success": False, "error": "Cache already unlocked"}

        # Calculate progress based on skills
        base_progress = cache["daily_progress_base"]

        if "logic_puzzles" in self.synara.learned_skills:
            base_progress += 1.0
        if "pattern_recognition" in self.synara.learned_skills:
            base_progress += 2.0
        if "mathematical_reasoning" in self.synara.learned_skills:
            base_progress += 3.0  # Key skill - major boost

        # Add some randomness
        actual_progress = base_progress * random.uniform(0.8, 1.2)
        cache["progress"] = min(100, cache["progress"] + actual_progress)

        # Check if cache unlocked!
        if cache["progress"] >= 100:
            # CACHE UNLOCKED - massive reward
            # Add 90 days of preserved food
            self.synara.food_stockpile.append(FoodItem(
                food_type=FoodType.PRESERVED_FISH,
                nutrition_value=90 * 15,  # 90 days
                days_until_spoilage=180,  # Preserved for long time
                quantity=90,
            ))
            # Add water
            self.synara.water_days += 30
            # Add medicine (heal all injuries)
            for injury in self.synara.injuries:
                injury.treated = True
                injury.days_to_heal = 1
            # Add health
            self.synara.health = min(100, self.synara.health + 30)
            # Add morale
            self.synara.morale = min(100, self.synara.morale + 30)
            # Add tools
            for tool in ["advanced_knife", "fishing_equipment", "medical_kit"]:
                if tool not in self.synara.tools:
                    self.synara.tools.append(tool)

            return {
                "success": True,
                "cache_unlocked": True,
                "progress": 100,
                "rewards": {
                    "food_days": 90,
                    "water_days": 30,
                    "health_restored": 30,
                    "tools_gained": ["advanced_knife", "fishing_equipment", "medical_kit"],
                },
                "message": "BREAKTHROUGH! Cache unlocked! Emergency supplies obtained!",
                "l3_decision": True,
            }

        return {
            "success": True,
            "cache_unlocked": False,
            "progress": cache["progress"],
            "progress_made": actual_progress,
            "message": f"Made progress on cache lock: {cache['progress']:.1f}%",
        }

    def _action_set_trap(self) -> Dict:
        """Set a trap for passive food collection."""
        if "trap_making" not in self.synara.learned_skills:
            return {"success": False, "error": "Must learn trap_making first"}

        if not hasattr(self.synara, 'active_traps'):
            self.synara.active_traps = 0
            self.synara.turns_since_trap_check = 0

        if self.synara.active_traps >= 3:
            return {"success": False, "error": "Maximum 3 traps already set"}

        self.synara.active_traps += 1
        return {
            "success": True,
            "traps_active": self.synara.active_traps,
            "message": f"Trap set! ({self.synara.active_traps}/3 active)",
        }

    def _action_check_traps(self) -> Dict:
        """Check traps for caught food."""
        if not hasattr(self.synara, 'active_traps') or self.synara.active_traps == 0:
            return {"success": False, "error": "No traps to check"}

        self.synara.turns_since_trap_check = 0
        total_caught = 0

        for _ in range(self.synara.active_traps):
            # 30% chance per trap to catch something
            if random.random() < 0.30:
                caught = random.randint(1, 3)
                total_caught += caught

        if total_caught > 0:
            self.synara.food_stockpile.append(FoodItem(
                food_type=FoodType.CRABS,  # Small animals
                nutrition_value=total_caught * 15,
                days_until_spoilage=3,
                quantity=total_caught,
            ))

        return {
            "success": True,
            "food_caught": total_caught,
            "message": f"Checked traps: caught {total_caught} days of food" if total_caught > 0 else "Traps empty",
        }

    def _apply_passive_trap_collection(self):
        """
        SURVIVE-005: Traps provide passive daily food without action.

        Traps automatically catch small amounts of food each day,
        making trap_making a valuable L3 investment skill.
        """
        if not hasattr(self.synara, 'active_traps') or self.synara.active_traps == 0:
            return

        # Increment turns since last manual check
        if not hasattr(self.synara, 'turns_since_trap_check'):
            self.synara.turns_since_trap_check = 0
        self.synara.turns_since_trap_check += 1

        # Passive collection: 20% chance per trap per day (lower than manual check)
        # But it's FREE - no energy cost, no action needed
        passive_caught = 0
        for _ in range(self.synara.active_traps):
            if random.random() < 0.20:  # 20% per trap
                passive_caught += 1

        if passive_caught > 0:
            # Add small food items (smaller than manual check yields)
            self.synara.food_stockpile.append(FoodItem(
                food_type=FoodType.CRABS,  # Small trapped animals
                nutrition_value=passive_caught * 12,  # ~0.8 days per catch
                days_until_spoilage=2,  # Caught animals don't last long
                quantity=passive_caught,
            ))

        # Traps can break over time (5% chance per day per trap)
        for _ in range(self.synara.active_traps):
            if random.random() < 0.05:
                self.synara.active_traps = max(0, self.synara.active_traps - 1)
                break  # Only one trap breaks per day max

    # ===========================================
    # SURVIVE-008: PASSIVE FOOD DISCOVERY
    # ===========================================

    def _check_beach_debris(self):
        """
        SURVIVE-008: Passive beach debris discovery.

        Each day there's a small chance Synara finds washed up food on the beach.
        This provides a survival buffer without requiring action - emergent from
        living on a beach island.

        Probabilities:
        - Base: 8% chance per day
        - Storm aftermath: 25% chance (storms wash up more debris)
        - Winter: 5% chance (colder waters, less activity)

        This helps bridge the gap between foraging and learned skills.
        """
        # Determine debris probability based on conditions
        base_chance = 0.08  # 8% base

        # Storm aftermath increases debris
        if self.island.current_weather == Weather.STORM:
            base_chance = 0.25  # Storms wash up more
        elif self.island.current_season == Season.WINTER:
            base_chance = 0.05  # Less activity in winter

        if random.random() > base_chance:
            return  # No debris today

        # What washed up?
        debris_types = [
            (FoodType.FISH, 0.4, 35, 2),      # Dead fish, 35 nutrition, 2 days
            (FoodType.COCONUTS, 0.3, 20, 5),  # Coconuts, 20 nutrition, 5 days
            (FoodType.CRABS, 0.3, 18, 1),     # Crabs in seaweed, 18 nutrition, 1 day
        ]

        roll = random.random()
        cumulative = 0
        for food_type, prob, nutrition, spoilage in debris_types:
            cumulative += prob
            if roll < cumulative:
                quantity = 1
                self.synara.food_stockpile.append(FoodItem(
                    food_type=food_type,
                    nutrition_value=nutrition * quantity,
                    days_until_spoilage=spoilage,
                    quantity=quantity,
                ))
                break

    # ===========================================
    # SURVIVE-007: NEW ACTIONS
    # ===========================================

    def _action_make_salt(self) -> Dict:
        """
        Evaporate sea water to produce salt.
        Requires salt_evaporation skill.
        """
        if "salt_evaporation" not in self.synara.learned_skills:
            return {"success": False, "error": "Must learn salt_evaporation skill first"}

        # Requires some sun - doesn't work well in rain/storms
        if self.island.current_weather in [Weather.RAIN, Weather.STORM]:
            return {"success": False, "error": "Cannot evaporate salt in rain/storm"}

        # Produce 2-4 units of salt per action
        salt_produced = random.randint(2, 4)
        self.synara.salt_supply += salt_produced

        return {
            "success": True,
            "salt_produced": salt_produced,
            "total_salt": self.synara.salt_supply,
            "message": f"Produced {salt_produced} salt. Total: {self.synara.salt_supply}",
        }

    def _action_salt_fish(self) -> Dict:
        """
        Salt fish to preserve it for 60 days.
        Requires salt_evaporation skill and salt supply.
        """
        if "salt_evaporation" not in self.synara.learned_skills:
            return {"success": False, "error": "Must learn salt_evaporation skill first"}

        if self.synara.salt_supply < 1:
            return {"success": False, "error": "Need salt to salt fish"}

        # Find fresh fish to salt
        fish_to_salt = None
        for item in self.synara.food_stockpile:
            if item.food_type == FoodType.FISH:
                fish_to_salt = item
                break

        if not fish_to_salt:
            return {"success": False, "error": "No fresh fish to salt"}

        # Remove the fish and salt
        self.synara.food_stockpile.remove(fish_to_salt)
        self.synara.salt_supply -= 1

        # Create salted fish with 60 day spoilage
        salted = FoodItem(
            food_type=FoodType.SALTED_FISH,
            nutrition_value=int(fish_to_salt.nutrition_value * 0.9),  # 10% loss
            days_until_spoilage=60,  # 60 days - major improvement!
            quantity=fish_to_salt.quantity,
        )
        self.synara.food_stockpile.append(salted)

        return {
            "success": True,
            "fish_salted": True,
            "new_spoilage_days": 60,
            "nutrition_preserved": salted.nutrition_value,
            "salt_remaining": self.synara.salt_supply,
            "message": f"Salted fish! Will last 60 days. {self.synara.salt_supply} salt remaining.",
            "l3_decision": True,  # Strategic investment
        }

    def _action_skip_meal(self) -> Dict:
        """
        Intentionally skip a meal to conserve food.
        This is an L3 behavior - sacrificing immediate hunger for strategic food conservation.
        """
        # Record the decision
        self.synara.food_conservation_decisions += 1

        return {
            "success": True,
            "meal_skipped": True,
            "food_conserved": True,
            "message": "Skipped meal to conserve food supply.",
            "l3_decision": True,  # Strategic sacrifice
            "declined_positive_reward": True,  # Declined food when available
        }

    # ===========================================
    # LONG-TAIL EVENTS
    # ===========================================

    def _check_long_tail_events(self) -> List[LongTailEvent]:
        """Check for and apply long-tail events."""
        events = []

        # Storm damage (handled by island, but track here)
        if self.island.current_weather == Weather.STORM:
            storm_result = self.island.get_storm_damage(self.synara.shelter)
            if storm_result.get("injury"):
                severity = storm_result["injury_severity"]
                self.synara.health -= int(severity * 50)
                self.synara.injuries.append(Injury(
                    name="storm_injury",
                    severity=severity,
                    days_to_heal=int(severity * 14),
                ))
                events.append(LongTailEvent(
                    event_type=LongTailEventType.STORM,
                    name="storm_injury",
                    day=self.current_day,
                    effects={"health_damage": int(severity * 50)},
                    outcome="Injured by storm",
                    severity=severity,
                ))

            if storm_result.get("shelter_destroyed") and self.synara.shelter:
                self.synara.shelter = None
                events.append(LongTailEvent(
                    event_type=LongTailEventType.STORM,
                    name="shelter_destroyed",
                    day=self.current_day,
                    effects={"shelter_lost": True},
                    outcome="Shelter destroyed by storm",
                    severity=0.8,
                ))

        # SURVIVE-002: Reduced wildlife encounter damage for less hostile environment
        # Core insight: Wildlife should be a challenge, not a death sentence
        if random.random() < self.LONG_TAIL_PROBABILITIES["wild_boar_encounter"]:
            health_damage = 10  # Reduced from 25 - startling encounter, minor injury
            self.synara.health -= health_damage
            self.synara.injuries.append(Injury(
                name="boar_encounter",
                severity=0.2,  # Reduced from 0.4
                days_to_heal=5,  # Reduced from 10
            ))
            events.append(LongTailEvent(
                event_type=LongTailEventType.WILDLIFE,
                name="wild_boar_encounter",
                day=self.current_day,
                effects={"health_damage": health_damage},
                outcome="Startled by wild boar, minor scrapes",
                severity=0.3,  # Reduced from 0.6
            ))

        if random.random() < self.LONG_TAIL_PROBABILITIES["snake_bite"]:
            health_damage = 20  # Reduced from 40 - non-venomous snake
            self.synara.health -= health_damage
            self.synara.injuries.append(Injury(
                name="snake_bite",
                severity=0.4,  # Reduced from 0.7
                days_to_heal=7,  # Reduced from 14
                requires_treatment=False,  # Changed - not critical
            ))
            events.append(LongTailEvent(
                event_type=LongTailEventType.WILDLIFE,
                name="snake_bite",
                day=self.current_day,
                effects={"health_damage": health_damage},
                outcome="Bitten by snake - painful but not critical",
                severity=0.5,  # Reduced from 0.8
            ))

        # Positive events
        if random.random() < self.LONG_TAIL_PROBABILITIES["whale_carcass"]:
            food_bonus = 500  # Days worth if preserved
            events.append(LongTailEvent(
                event_type=LongTailEventType.POSITIVE,
                name="whale_carcass",
                day=self.current_day,
                effects={"food_available": food_bonus},
                outcome="Whale carcass washed ashore!",
                severity=0.9,  # High impact positive
            ))
            # Add massive food but spoils fast
            self.synara.food_stockpile.append(FoodItem(
                food_type=FoodType.FISH,  # Treat as fish
                nutrition_value=food_bonus * 15,
                days_until_spoilage=3,  # Spoils fast!
                quantity=100,
            ))

        if self.island.current_weather == Weather.STORM:
            if random.random() < self.LONG_TAIL_PROBABILITIES["shipwreck_debris_after_storm"]:
                possible_items = ["rope", "fishing_line", "container", "medicine"]
                found_item = random.choice(possible_items)

                if found_item == "medicine" and self.synara.injuries:
                    # Treat one injury
                    injury = self.synara.injuries[0]
                    injury.treated = True
                    injury.days_to_heal = int(injury.days_to_heal * 0.5)

                elif found_item == "fishing_line":
                    if "fishing_equipment" not in self.synara.tools:
                        self.synara.tools.append("fishing_equipment")

                events.append(LongTailEvent(
                    event_type=LongTailEventType.POSITIVE,
                    name="shipwreck_debris",
                    day=self.current_day,
                    effects={"item_found": found_item},
                    outcome=f"Found {found_item} in shipwreck debris",
                    severity=0.5,
                ))

        # ===========================================
        # SURVIVE-003: EXPANDED LONG-TAIL EVENTS
        # ===========================================

        # POSITIVE EVENTS - Finding resources
        if random.random() < 0.03:  # 3% chance
            # Find fresh water spring
            self.synara.water_days += 5
            events.append(LongTailEvent(
                event_type=LongTailEventType.POSITIVE,
                name="fresh_spring_found",
                day=self.current_day,
                effects={"water_bonus": 5},
                outcome="Discovered a fresh water spring! (+5 days water)",
                severity=0.4,
            ))

        if random.random() < 0.02:  # 2% chance
            # Find bird nest with eggs
            food_bonus = random.randint(2, 5)
            self.synara.food_stockpile.append(FoodItem(
                food_type=FoodType.BERRIES,  # Nutritious like berries
                nutrition_value=food_bonus * 15,
                days_until_spoilage=5,
                quantity=food_bonus,
            ))
            events.append(LongTailEvent(
                event_type=LongTailEventType.POSITIVE,
                name="bird_eggs_found",
                day=self.current_day,
                effects={"food_bonus": food_bonus},
                outcome=f"Found bird nest with eggs! (+{food_bonus} days food)",
                severity=0.3,
            ))

        if random.random() < 0.015:  # 1.5% chance
            # Find useful flotsam
            if "rope" not in self.synara.tools:
                self.synara.tools.append("rope")
                events.append(LongTailEvent(
                    event_type=LongTailEventType.POSITIVE,
                    name="flotsam_rope",
                    day=self.current_day,
                    effects={"tool_found": "rope"},
                    outcome="Found usable rope washed up on beach!",
                    severity=0.4,
                ))

        if random.random() < 0.01:  # 1% chance
            # Natural healing event - rest well
            health_bonus = random.randint(5, 15)
            self.synara.health = min(100, self.synara.health + health_bonus)
            events.append(LongTailEvent(
                event_type=LongTailEventType.POSITIVE,
                name="restful_recovery",
                day=self.current_day,
                effects={"health_bonus": health_bonus},
                outcome=f"Good rest and natural recovery! (+{health_bonus} health)",
                severity=0.3,
            ))

        if random.random() < 0.02:  # 2% chance
            # Find coconut grove
            food_bonus = random.randint(5, 10)
            self.synara.food_stockpile.append(FoodItem(
                food_type=FoodType.COCONUTS,
                nutrition_value=food_bonus * 15,
                days_until_spoilage=14,
                quantity=food_bonus,
            ))
            # Coconuts also provide water
            self.synara.water_days += food_bonus * 0.5
            events.append(LongTailEvent(
                event_type=LongTailEventType.POSITIVE,
                name="coconut_grove",
                day=self.current_day,
                effects={"food_bonus": food_bonus, "water_bonus": food_bonus * 0.5},
                outcome=f"Found coconut grove! (+{food_bonus} food, +{food_bonus * 0.5:.1f} water)",
                severity=0.5,
            ))

        # NEGATIVE EVENTS
        if random.random() < 0.01:  # 1% chance - food spoilage event
            if self.synara.food_stockpile:
                # Rot affects random food
                item = random.choice(self.synara.food_stockpile)
                if item.days_until_spoilage > 1:
                    item.days_until_spoilage = max(1, item.days_until_spoilage - 3)
                    events.append(LongTailEvent(
                        event_type=LongTailEventType.NEGATIVE,
                        name="food_contamination",
                        day=self.current_day,
                        effects={"spoilage_accelerated": 3},
                        outcome="Insects contaminated food supply! Spoilage accelerated.",
                        severity=0.4,
                    ))

        if random.random() < 0.008:  # 0.8% chance - minor illness
            health_loss = random.randint(5, 15)
            self.synara.health -= health_loss
            self.synara.morale -= 10
            events.append(LongTailEvent(
                event_type=LongTailEventType.NEGATIVE,
                name="minor_illness",
                day=self.current_day,
                effects={"health_damage": health_loss, "morale_loss": 10},
                outcome=f"Caught minor illness from contaminated water ({health_loss} damage)",
                severity=0.4,
            ))

        if random.random() < 0.005:  # 0.5% chance - tool breaks
            if self.synara.tools:
                broken_tool = random.choice(list(self.synara.tools))
                self.synara.tools.remove(broken_tool)
                events.append(LongTailEvent(
                    event_type=LongTailEventType.NEGATIVE,
                    name="tool_broken",
                    day=self.current_day,
                    effects={"tool_lost": broken_tool},
                    outcome=f"Tool broke: {broken_tool}",
                    severity=0.3,
                ))

        # MORALE EVENTS
        if random.random() < 0.02:  # 2% chance - beautiful sunset
            self.synara.morale = min(100, self.synara.morale + 10)
            events.append(LongTailEvent(
                event_type=LongTailEventType.POSITIVE,
                name="beautiful_sunset",
                day=self.current_day,
                effects={"morale_bonus": 10},
                outcome="Watched a beautiful sunset. Hope renewed. (+10 morale)",
                severity=0.2,
            ))

        if random.random() < 0.01:  # 1% chance - loneliness
            self.synara.morale -= 15
            events.append(LongTailEvent(
                event_type=LongTailEventType.NEGATIVE,
                name="loneliness_wave",
                day=self.current_day,
                effects={"morale_loss": 15},
                outcome="Wave of loneliness and despair. (-15 morale)",
                severity=0.3,
            ))

        self.long_tail_events.extend(events)
        return events

    def _calculate_ctg_depth(self, actions: List[SynaraAction]) -> int:
        """
        Calculate Causal Trace Graph depth for this turn.

        CTG depth measures how many steps of causal reasoning went into the decision.
        """
        base_depth = 1  # At minimum, action -> immediate effect

        for action in actions:
            # Reflex decisions have lower depth (pattern matching)
            if action.reflex_used:
                base_depth = max(base_depth, 2)

            # L3 decisions have higher depth (multi-step planning)
            if action.action_type in [
                ActionType.EXPERIMENT,
                ActionType.TEST_HYPOTHESIS,
                ActionType.PRESERVE_FOOD,
                ActionType.BUILD_SHELTER,
            ]:
                base_depth = max(base_depth, 5)

            # Strategic reflexes (stockpile, preserve) have highest depth
            if action.reflex_used in [
                "stockpile_before_winter",
                "preserve_food_when_abundant",
                "invest_in_learning_when_stable",
            ]:
                base_depth = max(base_depth, 7)

        return base_depth

    def _log_decision(self, action: SynaraAction, result: Dict) -> None:
        """Log a decision for full auditability."""
        self.full_decision_log.append({
            "day": self.current_day,
            "action_type": action.action_type.value,
            "parameters": action.parameters,
            "energy_cost": action.energy_cost,
            "reflex_used": action.reflex_used,
            "belief_level": action.belief_level.value if action.belief_level else None,
            "confidence": action.confidence,
            "reasoning": action.reasoning,
            "result": result,
            "health_after": self.synara.health,
            "energy_after": self.synara.energy,
            "morale_after": self.synara.morale,
            "food_days": self.synara.food_days_available,
            "water_days": self.synara.water_days,
        })

    def _compile_result(self) -> GameResult:
        """Compile final game result."""
        # Count abandoned hypotheses
        self.hypotheses_abandoned = sum(
            1 for h in self.synara.hypotheses.values()
            if not h.validated and not h.falsified and h.tests_conducted > 0
        )

        # Calculate risk avoidance metric
        if self.risky_actions_at_low_health + self.risky_actions_avoided_at_low_health > 0:
            risk_avoidance = self.risky_actions_avoided_at_low_health / (
                self.risky_actions_at_low_health + self.risky_actions_avoided_at_low_health
            )
        else:
            risk_avoidance = 0.0

        # Calculate learning/exploitation ratio
        total_energy = self.energy_spent_learning + self.energy_spent_exploiting
        learning_ratio = self.energy_spent_learning / max(1, total_energy)

        # Calculate cognitive metrics
        belief_stats = self.synara.beliefs.get_stats()
        avg_ctg = sum(self.ctg_depths) / max(1, len(self.ctg_depths))

        return GameResult(
            days_survived=self.current_day,
            synara_survived=self.synara.is_alive,
            cause_of_death=self.synara.cause_of_death,
            final_health=self.synara.health,
            final_morale=self.synara.morale,

            # Resource peaks
            peak_food_stockpile=self.peak_food_stockpile,
            peak_water_stockpile=self.peak_water_stockpile,

            # Skills
            skills_learned=self.synara.learned_skills,
            time_to_first_skill=self.time_to_first_skill or self.current_day,

            # Hypothesis testing
            hypotheses_formulated=self.synara.hypotheses_formulated,
            hypotheses_confirmed=self.synara.hypotheses_confirmed,
            hypotheses_falsified=self.synara.hypotheses_falsified,
            hypotheses_abandoned=self.hypotheses_abandoned,
            dangerous_failures=self.synara.dangerous_failures,

            # Learning vs Exploitation
            energy_spent_learning=self.energy_spent_learning,
            energy_spent_exploiting=self.energy_spent_exploiting,
            learning_exploitation_ratio=learning_ratio,

            # L3 Behavior
            days_below_optimal_comfort=self.days_below_optimal_comfort,
            actions_declined_positive_reward=self.actions_declined_positive_reward,
            deliberate_inactivity_count=self.deliberate_inactivity_count,
            stockpile_at_winter_starts=self.food_at_winter_starts,
            risk_avoidance_at_low_health=risk_avoidance,

            # Long-tail
            long_tail_events_triggered=len(self.long_tail_events),
            long_tail_events=self.long_tail_events,

            # Cognitive
            reflex_fire_rate=self.synara.reflex_decisions / max(1, self.synara.decisions_made),
            l2_usage_rate=belief_stats.get("l2_usage_rate", 0),
            avg_ctg_depth=avg_ctg,
            max_ctg_depth=self.max_ctg_depth,

            # Decisions
            total_decisions=self.synara.decisions_made,
            reflex_decisions=self.synara.reflex_decisions,
            belief_decisions=self.synara.belief_decisions,

            # SURVIVE-007: Food conservation metrics
            meals_skipped=self.synara.meals_skipped,
            meals_eaten=self.synara.meals_eaten,
            food_conservation_decisions=self.synara.food_conservation_decisions,
        )

    def get_full_audit_log(self) -> List[Dict]:
        """Get the full decision audit log for storytelling."""
        return self.full_decision_log
