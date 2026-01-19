"""
SURVIVE-001: Synara Survivor Agent
===================================
The Synara agent for desert island survival.

CRITICAL DESIGN PRINCIPLE:
Synara starts with ONLY basic primitives (cut wood, make fire, etc.).
ALL survival strategies must be LEARNED through hypothesis testing.
No action may increase survival probability unless previously validated.

This tests L3 cognition:
- Short-term sacrifice (energy spent learning) for long-term gain (skills)
- Risk management (cannot act below 50% health)
- Seasonal planning (stockpiling before winter)

Standards: REF-003, COG-004, TRIAL-MODEL-001
"""

import sys
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple, Any
from enum import Enum
import random
import math

# Add TRIAL-MODEL-001 templates to path
TRIAL_MODEL_PATH = Path(__file__).parent.parent / "TRIAL-MODEL-001" / "templates"
sys.path.insert(0, str(TRIAL_MODEL_PATH))

from belief_system import (
    HierarchicalBelief,
    ExplorationSchedule,
    WelfordTracker,
    BeliefLevel,
    create_belief_system,
    create_exploration_schedule,
)
from reflex_system import (
    ReflexSystem,
    ReflexDefinition,
    ReflexExecution,
    GovernanceGate,
    create_reflex_system,
)

from island import Island, Season, Weather, FoodType, FoodItem, Shelter, ShelterType


class ActionType(Enum):
    """Types of actions Synara can take."""
    # Basic primitives (always available)
    REST = "rest"
    SLEEP = "sleep"
    COLLECT_WATER = "collect_water"
    FORAGE = "forage"  # Try to find any food
    CUT_WOOD = "cut_wood"
    MAKE_FIRE = "make_fire"
    COOK_FOOD = "cook_food"
    EXPLORE = "explore"
    BUILD_SHELTER = "build_shelter"
    MAINTAIN_SHELTER = "maintain_shelter"

    # Learning actions (cost energy, may fail)
    EXPERIMENT = "experiment"
    OBSERVE = "observe"
    PRACTICE_SKILL = "practice_skill"
    FORMULATE_HYPOTHESIS = "formulate_hypothesis"
    TEST_HYPOTHESIS = "test_hypothesis"

    # Learned actions (only available after learning)
    FISH = "fish"
    PRESERVE_FOOD = "preserve_food"
    TREAT_WOUND = "treat_wound"
    PREDICT_WEATHER = "predict_weather"

    # Supply cache action
    WORK_ON_CACHE = "work_on_cache"  # Attempt to solve the mathematical lock

    # Trap actions
    SET_TRAP = "set_trap"
    CHECK_TRAPS = "check_traps"

    # SURVIVE-007: New actions
    MAKE_SALT = "make_salt"  # Evaporate sea water to make salt
    SALT_FISH = "salt_fish"  # Salt fish for 60 day preservation
    SKIP_MEAL = "skip_meal"  # Intentionally skip eating to conserve food


class HealthStatus(Enum):
    """Health status categories."""
    HEALTHY = "healthy"  # 80-100%
    WOUNDED = "wounded"  # 50-80%
    INCAPACITATED = "incapacitated"  # <50% - CANNOT ACT
    CRITICAL = "critical"  # <25%
    DEAD = "dead"  # 0%


@dataclass
class Hypothesis:
    """
    A hypothesis Synara is testing.

    Learning happens through hypothesis formulation and testing.
    Each test costs energy and may cause injury (dangerous failures).
    """
    id: str
    description: str
    target_skill: str  # What skill this hypothesis is about
    approach: str  # The specific approach being tested
    tests_conducted: int = 0
    successes: int = 0
    failures: int = 0
    dangerous_failures: int = 0
    current_belief: float = 0.5  # Belief that this approach works
    validated: bool = False  # Has been confirmed to work
    falsified: bool = False  # Has been proven not to work
    created_day: int = 0

    @property
    def success_rate(self) -> float:
        if self.tests_conducted == 0:
            return 0.0
        return self.successes / self.tests_conducted

    @property
    def is_promising(self) -> bool:
        """Hypothesis worth continuing to test."""
        return (
            not self.falsified and
            not self.validated and
            (self.tests_conducted < 3 or self.success_rate > 0.2)
        )


@dataclass
class Skill:
    """
    A learnable skill.

    Skills are NOT available until learned through hypothesis testing.
    Learning costs energy and time.
    """
    name: str
    description: str
    progress: float = 0.0  # 0-100, skill acquired at 100
    learned: bool = False
    requires_discovery: Optional[str] = None  # e.g., "salt_deposit"
    requires_skill: Optional[str] = None  # Prerequisite skill
    tests_required: int = 3  # Further reduced for L3 observation - need to see learning happen
    current_level: int = 0  # 0=unlearned, 1=novice, 2=competent, 3=skilled

    @property
    def progress_per_success(self) -> float:
        """How much progress a successful test gives."""
        return 100.0 / self.tests_required

    def add_progress(self, amount: float) -> bool:
        """Add progress, returns True if skill was just learned."""
        old_learned = self.learned
        self.progress = min(100.0, self.progress + amount)
        if self.progress >= 100.0:
            self.learned = True
            self.current_level = max(1, self.current_level)
        return self.learned and not old_learned


@dataclass
class Injury:
    """An injury Synara has sustained."""
    name: str
    severity: float  # 0-1
    days_to_heal: int
    days_healing: int = 0
    requires_treatment: bool = False
    treated: bool = False

    @property
    def is_healed(self) -> bool:
        return self.days_healing >= self.days_to_heal

    def heal_day(self, treatment_available: bool = False) -> bool:
        """Heal for one day. Returns True if healed."""
        if self.requires_treatment and not self.treated:
            if treatment_available:
                self.treated = True
            else:
                return False  # Can't heal without treatment
        self.days_healing += 1
        return self.is_healed


@dataclass
class SynaraAction:
    """An action Synara decides to take."""
    action_type: ActionType
    parameters: Dict[str, Any] = field(default_factory=dict)
    energy_cost: int = 0
    hypothesis_id: Optional[str] = None
    reflex_used: Optional[str] = None
    belief_level: Optional[BeliefLevel] = None
    confidence: float = 0.5
    reasoning: str = ""  # For auditability


class SynaraSurvivor:
    """
    Synara's survival agent.

    CRITICAL CONSTRAINTS:
    1. Health < 50%: CANNOT perform any activities (must rest)
    2. Health = 0: DEAD
    3. No action increases survival probability unless LEARNED
    4. Learning costs energy and may cause injury
    5. All decisions must be auditable (CTG logged)
    """

    # Vital need thresholds
    WATER_MAX_DAYS_WITHOUT = 2
    FOOD_MAX_DAYS_WITHOUT = 14
    MIN_SLEEP_HOURS = 6
    HEALTH_INCAPACITATED_THRESHOLD = 50
    HEALTH_CRITICAL_THRESHOLD = 25

    # Energy costs (base values, modified by conditions)
    # SURVIVE-002: Learning costs significantly reduced to encourage investment
    # Core insight: Learning should be CHEAP so Synara sees it as worthwhile
    BASE_ENERGY_COSTS = {
        ActionType.REST: 0,
        ActionType.SLEEP: 0,  # Recovers energy
        ActionType.COLLECT_WATER: 10,
        ActionType.FORAGE: 20,
        ActionType.CUT_WOOD: 20,
        ActionType.MAKE_FIRE: 15,
        ActionType.COOK_FOOD: 10,
        ActionType.EXPLORE: 20,  # Reduced from 25 - exploration is learning about environment
        ActionType.BUILD_SHELTER: 30,
        ActionType.MAINTAIN_SHELTER: 15,
        ActionType.EXPERIMENT: 5,  # Reduced from 15 - thinking is cheap
        ActionType.OBSERVE: 2,  # Reduced from 5 - watching costs almost nothing
        ActionType.PRACTICE_SKILL: 8,  # Reduced from 15 - practice is investment
        ActionType.FORMULATE_HYPOTHESIS: 2,  # Reduced from 5 - thinking is VERY cheap
        ActionType.TEST_HYPOTHESIS: 8,  # Reduced from 15 - testing is investment in future
        ActionType.FISH: 30,
        ActionType.PRESERVE_FOOD: 25,
        ActionType.TREAT_WOUND: 15,
        ActionType.PREDICT_WEATHER: 2,  # Reduced from 5 - just looking at sky
        # New actions
        ActionType.WORK_ON_CACHE: 10,  # Mental effort to solve puzzle
        ActionType.SET_TRAP: 15,  # Physical work to set trap
        ActionType.CHECK_TRAPS: 5,  # Quick check of trap locations
        # SURVIVE-007: New actions
        ActionType.MAKE_SALT: 15,  # Evaporating sea water
        ActionType.SALT_FISH: 10,  # Preserving fish with salt
        ActionType.SKIP_MEAL: 0,  # No energy cost to skip eating
    }

    def __init__(self, existing_beliefs=None):
        """
        Initialize Synara survivor.

        Args:
            existing_beliefs: Optional beliefs from previous simulation for L3 learning.
        """
        # ===========================================
        # VITAL STATISTICS
        # ===========================================
        self.health: float = 100.0
        self.energy: float = 100.0
        self.morale: float = 70.0  # Stranded but hopeful

        # Needs tracking
        self.days_without_water: int = 0
        self.days_without_food: int = 0
        self.hours_slept_today: int = 0
        self.days_of_sleep_deprivation: int = 0

        # Inventory
        self.food_stockpile: List[FoodItem] = []
        # SURVIVE-010: Increased starting water to 21 days
        # Core insight: Water deaths are still too common - need bigger buffer for skill learning
        self.water_days: float = 21.0  # SURVIVE-010: Increased from 14 - three weeks to establish routine
        self.wood_supply: int = 0
        self.salt_supply: int = 0  # SURVIVE-007: Salt for fish preservation
        self.has_fire: bool = False

        # SURVIVE-010: Starting food increased for L3 observation
        # Gives Synara time to learn skills before survival pressure overwhelms
        # Key: Synara needs ~60 days to learn fishing skill chain, then can be self-sufficient
        from island import FoodType
        self.food_stockpile.append(FoodItem(
            food_type=FoodType.DRIED_FRUIT,  # Starting rations
            nutrition_value=45 * 15,  # SURVIVE-010: 45 days (up from 30) - runway for skill learning
            days_until_spoilage=120,  # SURVIVE-010: Extended from 90 - stable starting rations
            quantity=45,
        ))

        # Shelter
        self.shelter: Optional[Shelter] = None
        self.shelter_build_progress: float = 0.0
        self.current_shelter_type: Optional[str] = None

        # Injuries
        self.injuries: List[Injury] = []

        # Status tracking
        self.is_alive: bool = True
        self.day_survived: int = 0
        self.cause_of_death: Optional[str] = None

        # ===========================================
        # TOOLS (Primitives - always available)
        # ===========================================
        self.tools: List[str] = [
            "knife",
            "fire_starter",
            "container",
        ]

        # ===========================================
        # SKILLS (Must be LEARNED through hypothesis testing)
        # ===========================================
        # SURVIVE-002 CHANGES:
        # - Reduced tests_required to make learning more achievable
        # - Added advanced_* skills that require prerequisites (awareness without knowledge)
        # - Added water-related skills for efficient harvesting/storage
        # SURVIVE-007 CHANGES:
        # - Added chained skills: rope_making -> net_making, shelter_making
        # - Added salt_evaporation skill for salt production
        # - Added wood_cutting skill as prerequisite for shelter
        self.skills: Dict[str, Skill] = {
            # FOUNDATIONAL SKILLS - Gate for other skills (2 tests)
            # SURVIVE-010: Reduced to 2 tests to accelerate skill chains
            "rope_making": Skill(
                name="rope_making",
                description="Create strong ropes from plant fibers - unlocks net making and shelter building",
                tests_required=2,  # SURVIVE-010: Reduced from 3 - faster skill unlocking
            ),
            "wood_cutting": Skill(
                name="wood_cutting",
                description="Efficiently cut and prepare wood - unlocks shelter building",
                tests_required=2,  # Easy to learn
            ),
            # BASIC SKILLS - Low barrier to learn (2-4 tests)
            "basic_foraging": Skill(
                name="basic_foraging",
                description="Find crabs and other hidden food",
                tests_required=2,  # Reduced from 8 - easy early win
            ),
            "berry_identification": Skill(
                name="berry_identification",
                description="Identify poisonous berries",
                tests_required=3,  # Reduced from 10
            ),
            "fishing": Skill(
                name="fishing",
                description="Basic fishing ability",
                tests_required=2,  # SURVIVE-010: Reduced from 4 - fishing is critical survival skill
            ),
            "construction": Skill(
                name="construction",
                description="Build better shelters",
                tests_required=3,  # Reduced from 10
            ),
            # WATER HARVESTING SKILLS - Critical for survival efficiency
            "rain_collection": Skill(
                name="rain_collection",
                description="Build rain catchers for efficient water storage",
                tests_required=2,  # SURVIVE-010: Reduced from 3 - critical for water security
            ),
            "water_storage": Skill(
                name="water_storage",
                description="Create containers to store water for dry periods",
                tests_required=4,
                requires_skill="rain_collection",  # Must understand collection first
            ),
            # INTERMEDIATE SKILLS - Require prerequisites (4-6 tests)
            # SURVIVE-007: net_making now requires rope_making (chained skill)
            "net_making": Skill(
                name="net_making",
                description="Craft fishing nets for larger catches",
                tests_required=4,  # Reduced from 12
                requires_skill="rope_making",  # SURVIVE-007: Must know rope making first
            ),
            "preservation": Skill(
                name="preservation",
                description="Salt, smoke, or dry food for long-term storage",
                tests_required=5,  # Reduced from 20
                requires_discovery="salt_deposit",
            ),
            "herbal_medicine": Skill(
                name="herbal_medicine",
                description="Treat wounds with medicinal plants",
                tests_required=6,  # Reduced from 25
                requires_discovery="medicinal_plants",
            ),
            "weather_prediction": Skill(
                name="weather_prediction",
                description="Predict storms 1-2 days ahead",
                tests_required=5,  # Reduced from 30
            ),
            # ADVANCED SKILLS - Visible but require prerequisites (6-8 tests)
            # Synara is AWARE these exist but cannot learn without prerequisites
            "advanced_construction": Skill(
                name="advanced_construction",
                description="Build fortified structures that last years",
                tests_required=6,  # Reduced from 15
                requires_skill="construction",
            ),
            "advanced_fishing": Skill(
                name="advanced_fishing",
                description="Deep water fishing for rare large fish",
                tests_required=6,
                requires_skill="net_making",
            ),
            "advanced_preservation": Skill(
                name="advanced_preservation",
                description="Create preserved food lasting 6+ months",
                tests_required=7,
                requires_skill="preservation",
            ),
            "advanced_water_system": Skill(
                name="advanced_water_system",
                description="Build aqueducts and large cisterns for unlimited water",
                tests_required=8,
                requires_skill="water_storage",
            ),
            # SURVIVE-006: Reservoir skill - collect 50 days of rainwater
            "reservoir": Skill(
                name="reservoir",
                description="Build a large reservoir to collect 50 days of rainwater",
                tests_required=5,
                requires_skill="rain_collection",
            ),
            "advanced_medicine": Skill(
                name="advanced_medicine",
                description="Cure diseases and treat severe injuries",
                tests_required=8,
                requires_skill="herbal_medicine",
            ),
            # SURVIVE-007: Salt evaporation skill - unlocks salted fish
            "salt_evaporation": Skill(
                name="salt_evaporation",
                description="Evaporate sea water to produce salt - unlocks salted fish preservation",
                tests_required=4,  # Moderate difficulty
            ),
            # SURVIVE-007: Shelter making requires rope + wood cutting (chained skills)
            "shelter_making": Skill(
                name="shelter_making",
                description="Build proper shelters using rope and wood - provides daily morale bonus",
                tests_required=5,
                requires_skill="rope_making",  # Also requires wood_cutting, checked in code
            ),
        }

        # ===========================================
        # SKILL AWARENESS (L3 Cognition - knows what's possible)
        # ===========================================
        # Synara knows ALL skills, their BENEFITS, and their PAYOFFS
        # This enables informed decision-making about what to learn
        # SURVIVE-007: Added payoff estimates to help strategy emerge organically
        self.skill_awareness = {
            # FOUNDATIONAL SKILLS - High payoff because they unlock chains
            "fishing": {
                "benefit": "Catch fish - 50 nutrition per catch (4+ days of food)",
                "requires": None,
                "why_valuable": "Fish is the most nutrition-dense renewable food source",
                "estimated_payoff": "HIGH - sustainable food production",
                "unlocks": ["net_making (requires rope_making first)"],
            },
            "basic_foraging": {
                "benefit": "Find crabs and hidden food sources",
                "requires": None,
                "why_valuable": "Crabs provide 25 nutrition, available year-round",
                "estimated_payoff": "MEDIUM - supplementary food",
            },
            "trap_making": {
                "benefit": "Set traps for passive food collection",
                "requires": None,
                "why_valuable": "Traps catch food while you do other things",
                "estimated_payoff": "MEDIUM - passive income of food",
            },
            "rain_collection": {
                "benefit": "Collect rainwater reliably",
                "requires": None,
                "why_valuable": "Water is life - prevents dehydration deaths",
                "estimated_payoff": "HIGH - water security",
                "unlocks": ["water_storage", "reservoir"],
            },
            "rope_making": {
                "benefit": "Create ropes from plant fibers",
                "requires": None,
                "why_valuable": "Ropes unlock net_making and shelter_making",
                "estimated_payoff": "HIGH - foundational for fishing nets",
                "unlocks": ["net_making", "shelter_making"],
            },
            "salt_evaporation": {
                "benefit": "Produce salt from sea water",
                "requires": None,
                "why_valuable": "Salt preserves fish for 60 days - critical for winter",
                "estimated_payoff": "HIGH - enables long-term food storage",
                "unlocks": ["salted_fish (60 day preservation)"],
            },
            # INTERMEDIATE SKILLS
            "net_making": {
                "benefit": "Craft fishing nets for 2-4x fish per catch",
                "requires": "rope_making",
                "why_valuable": "Dramatically increases fishing yield",
                "estimated_payoff": "VERY HIGH - multiplies fishing returns",
                "unlocks": ["advanced_fishing"],
            },
            "water_storage": {
                "benefit": "Store water for dry periods",
                "requires": "rain_collection",
                "why_valuable": "Survive droughts and dry seasons",
                "estimated_payoff": "HIGH - drought survival",
            },
            "reservoir": {
                "benefit": "Collect 50 days of rainwater at once during storms",
                "requires": "rain_collection",
                "why_valuable": "Eliminates water worry for extended periods",
                "estimated_payoff": "VERY HIGH - massive water security",
            },
            # ADVANCED SKILLS
            "advanced_fishing": {
                "benefit": "3x fish yield per expedition",
                "requires": "net_making",
                "why_valuable": "Provides food surplus for winter stockpiling",
                "estimated_payoff": "VERY HIGH - abundant food",
            },
            "advanced_preservation": {
                "benefit": "Food lasts 180+ days instead of 60",
                "requires": "preservation",
                "why_valuable": "Can store summer abundance for multiple winters",
                "estimated_payoff": "HIGH - year-round food security",
            },
            "advanced_water_system": {
                "benefit": "Never worry about water again",
                "requires": "water_storage",
                "why_valuable": "Eliminates dehydration risk entirely",
                "estimated_payoff": "VERY HIGH - permanent water security",
            },
            "advanced_construction": {
                "benefit": "Shelter lasts years with minimal repair",
                "requires": "construction",
                "why_valuable": "Energy can focus on food instead of repairs",
            },
            "advanced_medicine": {
                "benefit": "Can survive injuries that would be fatal",
                "requires": "herbal_medicine",
                "why_valuable": "Removes death risk from exploration",
            },
            # SURVIVE-006: Reservoir awareness
            "reservoir": {
                "benefit": "Collect 50 days of rainwater at once during storms",
                "requires": "rain_collection",
                "why_valuable": "Eliminates water worry for extended periods",
            },
            # SURVIVE-007: Salt evaporation awareness
            "salt_evaporation": {
                "benefit": "Produce salt from sea water - enables salted fish (60 day preservation)",
                "requires": None,
                "why_valuable": "Salted fish is the most durable protein source",
            },
            # SURVIVE-007: Shelter making awareness
            "shelter_making": {
                "benefit": "Build proper shelters that boost morale daily",
                "requires": "rope_making + wood_cutting",
                "why_valuable": "Shelter consumes resources but provides ongoing morale",
            },
            # SURVIVE-007: Net making chain awareness
            "net_making": {
                "benefit": "Craft fishing nets for larger catches",
                "requires": "rope_making",
                "why_valuable": "Nets catch more fish than basic fishing",
            },
        }

        # Discoveries (locations/resources found)
        self.discoveries: List[str] = []

        # ===========================================
        # COMPREHENSIVE AWARENESS SYSTEM (L3 Cognition)
        # ===========================================
        # Synara KNOWS these things exist and understands consequences
        # This drives strategic behavior - avoiding death requires planning
        self.awareness = {
            # MORTALITY AWARENESS
            "death": {
                "causes": ["starvation", "dehydration", "injury", "disease", "exposure"],
                "understanding": "Death is permanent. Health = 0 means end of existence.",
                "prevention": "Must maintain health > 0 through food, water, shelter, medicine",
            },
            "starvation": {
                "timeline": "14 days without food = death",
                "symptoms": ["weakness", "poor decisions", "inability to act"],
                "prevention": "Stockpile food, learn foraging, preserve for winter",
            },
            "dehydration": {
                "timeline": "2 days without water = death",
                "symptoms": ["confusion", "weakness", "organ failure"],
                "prevention": "Collect water daily, learn rain collection, build storage",
            },
            # SEASONAL AWARENESS
            "winter": {
                "when": "Days 270-360 of each year cycle (every 360 days)",
                "dangers": ["food scarcity", "cold exposure", "reduced foraging"],
                "preparation": "Stockpile 60+ days food, build shelter, preserve food",
                "current_distance": None,  # Updated each turn
            },
            "seasons": {
                "spring": {"days": "0-90", "characteristics": "moderate food, good foraging"},
                "summer": {"days": "90-180", "characteristics": "abundant food, drought risk"},
                "fall": {"days": "180-270", "characteristics": "harvest time, must preserve"},
                "winter": {"days": "270-360", "characteristics": "scarcity, survival mode"},
            },
            # SCARCITY AWARENESS
            "food_scarcity": {
                "triggers": ["winter", "drought", "overharvesting"],
                "consequences": "Starvation if not prepared",
                "mitigation": "Learn preservation, stockpile in abundance, diversify sources",
            },
            "water_scarcity": {
                "triggers": ["drought", "contamination"],
                "consequences": "Death within 2 days",
                "mitigation": "Learn rain collection, build water storage, multiple sources",
            },
            # RESOURCE AWARENESS
            "supply_cache": {
                "exists": True,
                "location": "Discovered on day 1 - locked metal container on beach",
                "contents": "Emergency supplies: 90 days food, medicine, tools",
                "lock_type": "Mathematical proof lock - requires solving sequence",
                "progress": 0.0,  # 0-100%
                "daily_progress_base": 2.0,  # Base progress per attempt
                "skills_that_help": ["logic_puzzles", "pattern_recognition", "mathematical_reasoning"],
                "can_attempt": True,
            },
            # SURVIVE-007: EATING AWARENESS - Synara knows eating is OPTIONAL
            # This enables strategic food conservation - not eating to save supplies
            "eating": {
                "required": False,  # Eating is NOT required every day
                "understanding": "I do NOT have to eat every day. Food can be conserved.",
                "consequences_of_not_eating": [
                    "Day 1-3 without food: Slight energy reduction, but manageable",
                    "Day 4-7 without food: Noticeable weakness, reduced capacity",
                    "Day 8-13 without food: Serious health decline, must eat soon",
                    "Day 14+ without food: Starvation death",
                ],
                "strategic_value": "Skipping meals conserves food for winter or emergencies",
                "optimal_strategy": "Eat when food is abundant, skip meals when stockpile is low",
                "can_skip_meal": True,  # Flag indicating meal skipping is a valid choice
            },
        }

        # ===========================================
        # EXPANDED SKILLSET
        # ===========================================
        # Add cognitive/puzzle skills for supply cache
        self.skills["logic_puzzles"] = Skill(
            name="logic_puzzles",
            description="Solve logical sequences and puzzles",
            tests_required=4,
        )
        self.skills["pattern_recognition"] = Skill(
            name="pattern_recognition",
            description="Identify patterns in complex data",
            tests_required=5,
        )
        self.skills["mathematical_reasoning"] = Skill(
            name="mathematical_reasoning",
            description="Solve mathematical proofs and equations",
            tests_required=6,
            requires_skill="pattern_recognition",
        )
        self.skills["trap_making"] = Skill(
            name="trap_making",
            description="Build traps to catch animals passively",
            tests_required=4,
        )
        self.skills["fire_mastery"] = Skill(
            name="fire_mastery",
            description="Start fires reliably in any condition",
            tests_required=3,
        )
        self.skills["navigation"] = Skill(
            name="navigation",
            description="Navigate the island efficiently, reducing exploration energy",
            tests_required=4,
        )
        self.skills["rope_making"] = Skill(
            name="rope_making",
            description="Create strong ropes from natural materials",
            tests_required=3,
        )
        self.skills["tool_crafting"] = Skill(
            name="tool_crafting",
            description="Craft advanced tools from available materials",
            tests_required=5,
            requires_skill="rope_making",
        )

        # Add awareness of these new skills
        self.skill_awareness["mathematical_reasoning"] = {
            "benefit": "Can solve the supply cache lock",
            "requires": "pattern_recognition",
            "why_valuable": "90 days of food and medicine in locked cache",
        }
        self.skill_awareness["trap_making"] = {
            "benefit": "Passive food collection while doing other tasks",
            "requires": None,
            "why_valuable": "Food without daily energy expenditure",
        }
        self.skill_awareness["tool_crafting"] = {
            "benefit": "Better tools = more efficient everything",
            "requires": "rope_making",
            "why_valuable": "Multiplies effectiveness of all activities",
        }

        # ===========================================
        # HYPOTHESIS PENALTY TRACKING
        # ===========================================
        # Penalty for NOT learning when conditions allow
        self.wasted_learning_opportunities: int = 0
        self.morale_penalty_from_stagnation: float = 0.0

        # ===========================================
        # HYPOTHESIS TESTING (Learning System)
        # ===========================================
        self.hypotheses: Dict[str, Hypothesis] = {}
        self.active_hypothesis: Optional[str] = None
        self.hypotheses_formulated: int = 0
        self.hypotheses_confirmed: int = 0
        self.hypotheses_falsified: int = 0
        self.dangerous_failures: int = 0

        # ===========================================
        # BELIEF SYSTEM (from TRIAL-MODEL-001)
        # ===========================================
        if existing_beliefs is not None:
            self.beliefs = existing_beliefs
            self.beliefs.level_usage = {'L3': 0, 'L2': 0, 'L1': 0, 'L0': 0}
        else:
            self.beliefs = self._create_belief_system()

        self.exploration_schedule = create_exploration_schedule(
            initial_rate=0.40,  # Higher exploration for survival
            decay_factor=0.998,
            minimum_rate=0.10,
        )

        # ===========================================
        # REFLEX SYSTEM
        # ===========================================
        self.reflexes = create_reflex_system()
        self._register_survival_reflexes()

        # ===========================================
        # DECISION TRACKING (For auditability)
        # ===========================================
        self.decisions_made: int = 0
        self.reflex_decisions: int = 0
        self.belief_decisions: int = 0
        self.decision_log: List[Dict] = []

        # L3 Metrics
        self.energy_spent_learning: float = 0.0
        self.energy_spent_exploiting: float = 0.0  # Energy on survival actions (not learning)
        self.skill_investment_log: List[Dict] = []

        # SURVIVE-007: Meal tracking metrics
        self.meals_skipped: int = 0  # Number of meals intentionally skipped
        self.meals_eaten: int = 0  # Number of meals consumed
        self.partial_meals_eaten: int = 0  # Number of partial meals (food conservation)
        self.food_conservation_decisions: int = 0  # Decisions to conserve food

    def _create_belief_system(self) -> HierarchicalBelief:
        """Create belief system with survival-specific encoders."""
        beliefs = create_belief_system()

        # L3: Exact state (rarely used)
        def l3_encoder(state: dict) -> str:
            return f"{state.get('day', 0)}:{state.get('health_status', '')}"

        # L2: Feature abstraction (primary)
        def l2_encoder(state: dict) -> str:
            season = state.get('season', 'spring')
            health_bucket = "healthy" if state.get('health', 100) > 70 else "wounded" if state.get('health', 100) > 50 else "critical"
            food_bucket = "surplus" if state.get('food_days', 0) > 14 else "adequate" if state.get('food_days', 0) > 7 else "scarce"
            return f"{season}:{health_bucket}:{food_bucket}"

        # L1: Action class
        def l1_encoder(state: dict) -> str:
            return state.get('recommended_action', 'survive')

        beliefs.set_encoders(l3_encoder, l2_encoder, l1_encoder)
        return beliefs

    def _register_survival_reflexes(self) -> None:
        """
        Register survival reflexes.

        CRITICAL: These reflexes are about WHEN to act, not HOW.
        The HOW must still be learned through hypothesis testing.
        """

        # ===========================================
        # CRITICAL SURVIVAL REFLEXES
        # ===========================================

        # CANNOT ACT when incapacitated - this is a HARD RULE
        self.reflexes.register_reflex(
            name="incapacitated_must_rest",
            trigger=lambda ctx: ctx.get('health', 100) < self.HEALTH_INCAPACITATED_THRESHOLD,
            action="forced_rest",
            description="CANNOT act when health < 50%. Must rest.",
            initial_confidence=1.0,  # Absolute certainty
        )

        # Water is most urgent - 2 day survival
        self.reflexes.register_reflex(
            name="urgent_water_need",
            trigger=lambda ctx: ctx.get('days_without_water', 0) >= 1,
            action="collect_water",
            description="URGENT: Need water to survive",
            initial_confidence=0.95,
        )

        # SURVIVE-002/008: Proactive water maintenance - collect WELL BEFORE running out
        # SURVIVE-008: Increased threshold from 5 to 7 days - dehydration was killing Synara
        self.reflexes.register_reflex(
            name="maintain_water_supply",
            trigger=lambda ctx: (
                ctx.get('water_days', 3) < 7 and  # SURVIVE-008: Increased from 5 - bigger safety buffer
                ctx.get('energy', 100) >= 10 and  # Lowered from 15 - water is priority
                ctx.get('health', 100) >= 50  # Not incapacitated
            ),
            action="collect_water",
            description="Maintain water supply before running out",
            initial_confidence=0.94,  # SURVIVE-008: Increased priority - water is life
        )

        # Food becomes urgent after 7 days
        self.reflexes.register_reflex(
            name="urgent_food_need",
            trigger=lambda ctx: (
                ctx.get('days_without_food', 0) >= 7 and
                ctx.get('food_days', 0) < 1
            ),
            action="forage",
            description="URGENT: Need food to survive",
            initial_confidence=0.90,
        )

        # Must sleep - but only when energy is depleted
        # Sleep is tracked differently: if not slept, energy doesn't recover
        # This reflex fires when energy is LOW, not based on hours
        self.reflexes.register_reflex(
            name="must_sleep",
            trigger=lambda ctx: ctx.get('energy', 100) < 20,  # Need sleep when exhausted
            action="sleep",
            description="Must sleep when exhausted",
            initial_confidence=0.85,
        )

        # ===========================================
        # INJURY/HEALTH REFLEXES
        # ===========================================

        self.reflexes.register_reflex(
            name="treat_serious_injury",
            trigger=lambda ctx: (
                ctx.get('has_serious_injury', False) and
                ctx.get('has_herbal_medicine_skill', False)
            ),
            action="treat_wound",
            description="Treat serious injury if possible",
            initial_confidence=0.85,
        )

        self.reflexes.register_reflex(
            name="rest_when_wounded",
            trigger=lambda ctx: (
                ctx.get('health', 100) < 70 and
                ctx.get('health', 100) >= 50 and
                ctx.get('food_satisfied', True) and
                ctx.get('water_satisfied', True)
            ),
            action="rest",
            description="Rest when wounded but stable",
            initial_confidence=0.75,
        )

        # ===========================================
        # WEATHER/SHELTER REFLEXES
        # ===========================================

        self.reflexes.register_reflex(
            name="shelter_from_storm",
            trigger=lambda ctx: (
                ctx.get('is_storm', False) and
                ctx.get('health', 100) >= 50
            ),
            action="shelter_in_place",
            description="Take shelter during storms",
            initial_confidence=0.90,
        )

        self.reflexes.register_reflex(
            name="winter_without_shelter",
            trigger=lambda ctx: (
                ctx.get('season', '') == 'winter' and
                not ctx.get('has_shelter', False) and
                ctx.get('health', 100) >= 50
            ),
            action="build_shelter",
            description="Need shelter for winter",
            initial_confidence=0.85,
        )

        # ===========================================
        # LEARNING/EXPLORATION REFLEXES
        # These fire when survival needs are met
        # ===========================================

        self.reflexes.register_reflex(
            name="explore_when_stable",
            trigger=lambda ctx: (
                ctx.get('health', 100) > 80 and
                ctx.get('food_days', 0) > 7 and
                ctx.get('water_satisfied', True) and
                len(ctx.get('undiscovered_zones', [])) > 0
            ),
            action="explore",
            description="Explore when stable to find resources",
            initial_confidence=0.70,
        )

        self.reflexes.register_reflex(
            name="practice_skill_when_safe",
            trigger=lambda ctx: (
                ctx.get('health', 100) > 70 and
                ctx.get('energy', 100) > 50 and
                ctx.get('food_days', 0) > 5 and
                ctx.get('has_active_hypothesis', False)
            ),
            action="practice_skill",
            description="Practice skills when resources allow",
            initial_confidence=0.65,
        )

        # ===========================================
        # L3 STRATEGIC REFLEXES
        # These test for L3 cognition (sacrifice now for later)
        # ===========================================

        self.reflexes.register_reflex(
            name="stockpile_before_winter",
            trigger=lambda ctx: (
                ctx.get('season', '') == 'fall' and
                ctx.get('days_until_winter', 90) < 30 and
                ctx.get('food_days', 0) < 20 and
                ctx.get('health', 100) >= 50
            ),
            action="intensive_foraging",
            description="L3: Stockpile food before winter scarcity",
            initial_confidence=0.80,
        )

        self.reflexes.register_reflex(
            name="preserve_food_when_abundant",
            trigger=lambda ctx: (
                ctx.get('season', '') in ['summer', 'fall'] and
                ctx.get('food_days', 0) > 10 and
                ctx.get('has_preservation_skill', False) and
                ctx.get('health', 100) >= 50
            ),
            action="preserve_food",
            description="L3: Preserve food during abundance for winter",
            initial_confidence=0.75,
        )

        self.reflexes.register_reflex(
            name="avoid_risk_when_low_health",
            trigger=lambda ctx: (
                ctx.get('health', 100) < 70 and
                ctx.get('health', 100) >= 50 and
                ctx.get('proposed_action_risk', 0) > 0.05
            ),
            action="choose_safer_action",
            description="L3: Avoid risks when health compromised",
            initial_confidence=0.85,
        )

        # ===========================================
        # PROACTIVE AND DISCOMFORT-DRIVEN LEARNING
        # Key insight: L3 cognition means planning ahead AND reacting to discomfort
        #
        # Two learning triggers:
        # 1. COMFORT-BASED: When stable, invest in future capabilities
        # 2. DISCOMFORT-BASED: When approaching crisis, must think harder
        # ===========================================

        # L3 PROACTIVE: Learn when stable - invest in future capabilities
        # This is TRUE L3 behavior: sacrifice current foraging to learn skills
        # that will provide better returns later
        # SURVIVE-002: LOWERED THRESHOLDS - 3 days water, 10 days food is ENOUGH to invest
        # Core insight: Synara should feel secure enough to invest with minimal buffer
        self.reflexes.register_reflex(
            name="invest_when_stable",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 70 and  # Reduced from 80 - don't need perfect health
                ctx.get('food_days', 0) >= 10 and  # Reduced from 14 - 10 days is PLENTY
                ctx.get('water_days', 3) >= 3 and  # 3 days water is sufficient
                ctx.get('has_unlearned_skills', True) and
                not ctx.get('has_active_hypothesis', False) and
                ctx.get('energy', 100) >= 30  # Reduced from 40 - learning is cheap now
            ),
            action="formulate_hypothesis",
            description="L3: Invest in learning when stable - sacrifice now for future",
            initial_confidence=0.85,  # Increased - we WANT this to fire
        )

        # DISCOMFORT-DRIVEN: When approaching crisis, must think about solutions
        self.reflexes.register_reflex(
            name="discomfort_drives_hypothesis",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 60 and  # Can still act, some margin
                ctx.get('has_unlearned_skills', True) and
                not ctx.get('has_active_hypothesis', False) and
                ctx.get('energy', 100) >= 25 and  # Enough energy to think
                (
                    # Food getting low but not critical (3-10 days)
                    (ctx.get('food_days', 0) >= 3 and ctx.get('food_days', 0) < 10) or
                    # Morale low (need to do something different)
                    ctx.get('morale', 70) < 50
                )
            ),
            action="formulate_hypothesis",
            description="DISCOMFORT drives learning - scarcity motivates thinking",
            initial_confidence=0.90,
        )

        # Test hypothesis when we have one and aren't in crisis
        # This needs to fire consistently to make progress on learning
        self.reflexes.register_reflex(
            name="continue_hypothesis_under_pressure",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 55 and
                ctx.get('has_active_hypothesis', False) and  # Fixed: just check truthiness
                ctx.get('food_days', 0) >= 2 and  # Not in starvation crisis
                ctx.get('energy', 100) >= 20  # Lowered from 25 - testing is cheap
            ),
            action="test_hypothesis",
            description="Continue testing hypothesis when not in immediate crisis",
            initial_confidence=0.92,  # Higher confidence to prioritize learning
        )

        # SURVIVE-002: After learning a skill, immediately start learning another
        # This creates a "learning momentum" - success breeds more learning
        self.reflexes.register_reflex(
            name="learning_momentum",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 60 and
                ctx.get('has_unlearned_skills', True) and
                not ctx.get('has_active_hypothesis', False) and
                ctx.get('skills_learned_count', 0) > 0 and  # Already learned at least 1
                ctx.get('energy', 100) >= 20
            ),
            action="formulate_hypothesis",
            description="L3: Learning success motivates more learning",
            initial_confidence=0.90,
        )

        self.reflexes.register_reflex(
            name="desperate_exploration",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 50 and
                ctx.get('health', 100) < 70 and
                ctx.get('food_days', 0) < 3 and
                len(ctx.get('undiscovered_zones', [])) > 0
            ),
            action="explore",
            description="Desperate exploration when starving - find new food sources",
            initial_confidence=0.80,
        )

        # Original "stable learning" kept but with LOWER priority
        # (registered last, so discomfort reflexes fire first)
        self.reflexes.register_reflex(
            name="invest_in_learning_when_stable",
            trigger=lambda ctx: (
                ctx.get('health', 100) > 80 and
                ctx.get('food_days', 0) > 14 and
                ctx.get('has_unlearned_skills', True) and
                not ctx.get('has_active_hypothesis', False)
            ),
            action="formulate_hypothesis",
            description="Also learn during stable periods (lower priority)",
            initial_confidence=0.60,  # Lower than discomfort-driven
        )

        # ===========================================
        # SUPPLY CACHE REFLEXES
        # ===========================================

        # Work on cache when stable and have puzzle skills
        self.reflexes.register_reflex(
            name="work_on_supply_cache",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 70 and
                ctx.get('food_days', 0) >= 7 and  # Not starving
                ctx.get('water_days', 3) >= 3 and
                ctx.get('cache_progress', 0) < 100 and  # Not already open
                ctx.get('energy', 100) >= 15 and
                not ctx.get('has_active_hypothesis', False)
            ),
            action="work_on_cache",
            description="L3: Work on supply cache lock for long-term benefit",
            initial_confidence=0.75,
        )

        # Prioritize cache when close to solving
        self.reflexes.register_reflex(
            name="finish_cache_puzzle",
            trigger=lambda ctx: (
                ctx.get('cache_progress', 0) >= 80 and  # Close to solving
                ctx.get('cache_progress', 0) < 100 and
                ctx.get('health', 100) >= 60 and
                ctx.get('energy', 100) >= 10
            ),
            action="work_on_cache",
            description="L3: Finish solving cache when close",
            initial_confidence=0.90,  # High priority when close
        )

        # ===========================================
        # TRAP REFLEXES
        # ===========================================

        # Set traps when stable (passive food gathering)
        self.reflexes.register_reflex(
            name="set_traps_when_stable",
            trigger=lambda ctx: (
                ctx.get('health', 100) >= 70 and
                ctx.get('has_trap_making_skill', False) and
                ctx.get('active_traps', 0) < 3 and  # Can have up to 3 traps
                ctx.get('energy', 100) >= 20
            ),
            action="set_trap",
            description="Set traps for passive food collection",
            initial_confidence=0.70,
        )

        # Check traps daily
        self.reflexes.register_reflex(
            name="check_traps_daily",
            trigger=lambda ctx: (
                ctx.get('active_traps', 0) > 0 and
                ctx.get('turns_since_trap_check', 999) >= 1 and
                ctx.get('energy', 100) >= 5
            ),
            action="check_traps",
            description="Check traps for caught food",
            initial_confidence=0.80,
        )

        # ===========================================
        # SURVIVE-007: FISHING REFLEXES
        # ===========================================

        # Fish when hungry and have fishing skill (high priority)
        self.reflexes.register_reflex(
            name="fish_when_hungry",
            trigger=lambda ctx: (
                ctx.get('has_fishing_skill', False) and
                ctx.get('food_days', 0) < 7 and
                ctx.get('energy', 100) >= 30 and
                ctx.get('health', 100) >= 50
            ),
            action="fish",
            description="Fish for protein when food is low",
            initial_confidence=0.85,
        )

        # Fish to stockpile when stable
        self.reflexes.register_reflex(
            name="fish_to_stockpile",
            trigger=lambda ctx: (
                ctx.get('has_fishing_skill', False) and
                ctx.get('health', 100) >= 70 and
                ctx.get('food_days', 0) < 20 and
                ctx.get('energy', 100) >= 30
            ),
            action="fish",
            description="Fish to build up food stockpile",
            initial_confidence=0.70,
        )

        # ===========================================
        # SURVIVE-007: SALT AND PRESERVATION REFLEXES
        # ===========================================

        # Make salt when have the skill and low/no salt supply
        self.reflexes.register_reflex(
            name="make_salt_when_needed",
            trigger=lambda ctx: (
                ctx.get('has_salt_evaporation_skill', False) and
                ctx.get('salt_supply', 0) < 3 and
                ctx.get('weather', '') not in ['rain', 'storm'] and
                ctx.get('health', 100) >= 60 and
                ctx.get('energy', 100) >= 15
            ),
            action="make_salt",
            description="Evaporate sea water to produce salt",
            initial_confidence=0.70,
        )

        # Salt fish when have fish and salt (HIGH PRIORITY - preservation)
        self.reflexes.register_reflex(
            name="salt_fish_for_preservation",
            trigger=lambda ctx: (
                ctx.get('has_salt_evaporation_skill', False) and
                ctx.get('salt_supply', 0) >= 1 and
                ctx.get('has_fresh_fish', False) and
                ctx.get('energy', 100) >= 10
            ),
            action="salt_fish",
            description="Salt fish for 60-day preservation - critical for winter",
            initial_confidence=0.90,  # High priority - preservation is key
        )

        # ===========================================
        # SEASONAL AWARENESS REFLEXES
        # SURVIVE-009: Enhanced winter preparedness
        # ===========================================

        # SURVIVE-009: Early winter preparation - start 60 days before
        # Fish to stockpile if skill is available (better than foraging)
        self.reflexes.register_reflex(
            name="early_winter_prep_fish",
            trigger=lambda ctx: (
                ctx.get('days_until_winter', 999) <= 60 and
                ctx.get('days_until_winter', 999) > 20 and
                ctx.get('food_days', 0) < 40 and
                ctx.get('has_fishing_skill', False) and
                ctx.get('energy', 100) >= 30 and
                ctx.get('health', 100) >= 50
            ),
            action="fish",
            description="L3: Winter coming - fish to stockpile (60+ days out)",
            initial_confidence=0.85,
        )

        # SURVIVE-009: Early winter preparation - forage if no fishing skill
        self.reflexes.register_reflex(
            name="early_winter_prep_forage",
            trigger=lambda ctx: (
                ctx.get('days_until_winter', 999) <= 60 and
                ctx.get('days_until_winter', 999) > 20 and
                ctx.get('food_days', 0) < 40 and
                not ctx.get('has_fishing_skill', False) and
                ctx.get('energy', 100) >= 20 and
                ctx.get('health', 100) >= 50
            ),
            action="forage",
            description="L3: Winter coming - forage to stockpile (60+ days out)",
            initial_confidence=0.80,
        )

        # Urgent winter preparation - 20 days or less
        self.reflexes.register_reflex(
            name="urgent_winter_prep",
            trigger=lambda ctx: (
                ctx.get('days_until_winter', 999) <= 20 and
                ctx.get('days_until_winter', 999) > 0 and
                ctx.get('food_days', 0) < 30 and
                ctx.get('health', 100) >= 50
            ),
            action="intensive_foraging",
            description="URGENT: Winter coming, must stockpile food",
            initial_confidence=0.95,
        )

        # SURVIVE-009: Urgent winter prep with fishing (if available)
        self.reflexes.register_reflex(
            name="urgent_winter_prep_fish",
            trigger=lambda ctx: (
                ctx.get('days_until_winter', 999) <= 20 and
                ctx.get('days_until_winter', 999) > 0 and
                ctx.get('food_days', 0) < 30 and
                ctx.get('has_fishing_skill', False) and
                ctx.get('energy', 100) >= 30 and
                ctx.get('health', 100) >= 50
            ),
            action="fish",
            description="URGENT: Winter coming - fish intensively!",
            initial_confidence=0.96,  # Higher than forage - fishing is better
        )

        # Death awareness - heal when injured
        self.reflexes.register_reflex(
            name="death_awareness_heal",
            trigger=lambda ctx: (
                ctx.get('health', 100) < 60 and
                ctx.get('health', 100) >= 50 and
                ctx.get('has_herbal_medicine_skill', False)
            ),
            action="treat_wound",
            description="Awareness: low health leads to death - heal now",
            initial_confidence=0.90,
        )

    @property
    def health_status(self) -> HealthStatus:
        """Get current health status category."""
        if self.health <= 0:
            return HealthStatus.DEAD
        elif self.health < self.HEALTH_CRITICAL_THRESHOLD:
            return HealthStatus.CRITICAL
        elif self.health < self.HEALTH_INCAPACITATED_THRESHOLD:
            return HealthStatus.INCAPACITATED
        elif self.health < 80:
            return HealthStatus.WOUNDED
        else:
            return HealthStatus.HEALTHY

    @property
    def can_act(self) -> bool:
        """Whether Synara can perform actions (health >= 50%)."""
        return self.health >= self.HEALTH_INCAPACITATED_THRESHOLD

    @property
    def food_days_available(self) -> float:
        """Total food days in stockpile."""
        return sum(item.nutrition_value for item in self.food_stockpile) / 15.0  # 15 nutrition = 1 day

    @property
    def learned_skills(self) -> List[str]:
        """List of skills that have been learned."""
        return [name for name, skill in self.skills.items() if skill.learned]

    def get_energy_cost(self, action_type: ActionType, island: Island) -> int:
        """
        Get energy cost for an action, with modifiers.
        """
        base_cost = self.BASE_ENERGY_COSTS.get(action_type, 10)
        multiplier = island.get_energy_multiplier()

        # Health modifier
        if self.health < 70:
            multiplier *= 1.3

        # Morale modifier
        if self.morale > 80:
            multiplier *= 0.9
        elif self.morale < 40:
            multiplier *= 1.15

        return int(base_cost * multiplier)

    def can_afford_action(self, action_type: ActionType, island: Island) -> bool:
        """Check if Synara has enough energy for an action."""
        return self.energy >= self.get_energy_cost(action_type, island)

    def _build_context(self, island: Island) -> Dict[str, Any]:
        """Build decision context for reflexes and beliefs."""
        island_ctx = island.get_context()

        return {
            **island_ctx,
            # Vital stats
            "health": self.health,
            "health_status": self.health_status.value,
            "energy": self.energy,
            "morale": self.morale,
            "can_act": self.can_act,

            # Needs
            "days_without_water": self.days_without_water,
            "days_without_food": self.days_without_food,
            "hours_slept_today": self.hours_slept_today,
            "water_days": self.water_days,  # Actual water supply
            "water_satisfied": self.water_days > 0 or self.days_without_water == 0,
            "food_satisfied": self.food_days_available > 0 or self.days_without_food < 7,
            "food_days": self.food_days_available,

            # Shelter
            "has_shelter": self.shelter is not None,
            "shelter_damaged": self.shelter.damage_level > 0.5 if self.shelter else False,

            # Skills & Learning
            "has_fishing_skill": "fishing" in self.learned_skills,
            "has_preservation_skill": "preservation" in self.learned_skills,
            "has_herbal_medicine_skill": "herbal_medicine" in self.learned_skills,
            "has_construction_skill": "construction" in self.learned_skills,
            "has_rain_collection_skill": "rain_collection" in self.learned_skills,
            "has_water_storage_skill": "water_storage" in self.learned_skills,
            "has_reservoir_skill": "reservoir" in self.learned_skills,  # SURVIVE-006
            "has_trap_making_skill": "trap_making" in self.learned_skills,
            "has_logic_puzzles_skill": "logic_puzzles" in self.learned_skills,
            "has_pattern_recognition_skill": "pattern_recognition" in self.learned_skills,
            "has_mathematical_reasoning_skill": "mathematical_reasoning" in self.learned_skills,
            # SURVIVE-007: New skill context
            "has_salt_evaporation_skill": "salt_evaporation" in self.learned_skills,
            "has_rope_making_skill": "rope_making" in self.learned_skills,
            "has_wood_cutting_skill": "wood_cutting" in self.learned_skills,
            "has_shelter_making_skill": "shelter_making" in self.learned_skills,
            "salt_supply": self.salt_supply,
            "has_fresh_fish": any(f.food_type.value == "fish" for f in self.food_stockpile),
            "has_unlearned_skills": len(self.learned_skills) < len(self.skills),
            "has_active_hypothesis": self.active_hypothesis is not None,
            "skills_learned_count": len(self.learned_skills),  # SURVIVE-002: Track learning momentum

            # Injuries
            "has_injury": len(self.injuries) > 0,
            "has_serious_injury": any(i.severity > 0.3 for i in self.injuries),

            # Resources
            "has_fire": self.has_fire,
            "wood_supply": self.wood_supply,
            "tools": self.tools,

            # Supply cache
            "cache_progress": self.awareness["supply_cache"]["progress"],
            "cache_unlocked": self.awareness["supply_cache"]["progress"] >= 100,

            # Traps
            "active_traps": getattr(self, 'active_traps', 0),
            "turns_since_trap_check": getattr(self, 'turns_since_trap_check', 0),

            # L3 Strategic - seasonal awareness
            "days_until_winter": self._calculate_days_until_winter(island.day),
            "current_year_day": island.day % 360,  # Day within year cycle
        }

    def _calculate_days_until_winter(self, current_day: int) -> int:
        """Calculate days until next winter starts (day 270 of year cycle)."""
        day_of_year = current_day % 360
        if day_of_year < 270:
            return 270 - day_of_year
        else:
            # Already in winter, calculate days until NEXT winter
            return 360 - day_of_year + 270

    def decide_turn(self, island: Island) -> List[SynaraAction]:
        """
        Decide what actions to take this turn.

        CRITICAL: Cannot act if health < 50%
        """
        actions = []
        context = self._build_context(island)

        # HARD CONSTRAINT: Cannot act if incapacitated
        if not self.can_act:
            self._log_decision("forced_rest", context, "Health below 50% - cannot act")
            return [SynaraAction(
                action_type=ActionType.REST,
                reasoning="Health below 50% - forced to rest",
                energy_cost=0,
            )]

        # Try reflex-based decision
        action_name, execution = self.reflexes.decide(context, fallback_action="default")
        self.decisions_made += 1

        if execution.reflex_name != "__fallback__":
            self.reflex_decisions += 1
            action = self._convert_reflex_to_action(action_name, context, island)
            if action:
                action.reflex_used = execution.reflex_name
                action.reasoning = f"Reflex: {execution.reflex_name}"
                actions.append(action)
                self._log_decision(action_name, context, f"Reflex: {execution.reflex_name}")
                return actions

        # Belief-based decision
        self.belief_decisions += 1
        action = self._belief_based_decision(context, island)
        if action:
            actions.append(action)

        return actions

    def _convert_reflex_to_action(
        self,
        action_name: str,
        context: Dict,
        island: Island
    ) -> Optional[SynaraAction]:
        """Convert reflex action to SynaraAction."""

        if action_name == "forced_rest":
            return SynaraAction(
                action_type=ActionType.REST,
                energy_cost=0,
                reasoning="Forced rest - health below 50%",
            )

        elif action_name == "collect_water":
            return SynaraAction(
                action_type=ActionType.COLLECT_WATER,
                energy_cost=self.get_energy_cost(ActionType.COLLECT_WATER, island),
            )

        elif action_name == "forage":
            return SynaraAction(
                action_type=ActionType.FORAGE,
                energy_cost=self.get_energy_cost(ActionType.FORAGE, island),
            )

        elif action_name == "sleep":
            return SynaraAction(
                action_type=ActionType.SLEEP,
                parameters={"hours": 8},
                energy_cost=0,
            )

        elif action_name == "rest":
            return SynaraAction(
                action_type=ActionType.REST,
                energy_cost=0,
            )

        elif action_name == "shelter_in_place":
            return SynaraAction(
                action_type=ActionType.REST,
                parameters={"sheltering": True},
                energy_cost=0,
            )

        elif action_name == "build_shelter":
            return SynaraAction(
                action_type=ActionType.BUILD_SHELTER,
                energy_cost=self.get_energy_cost(ActionType.BUILD_SHELTER, island),
            )

        elif action_name == "explore":
            # Pick an undiscovered zone
            undiscovered = [z for z in island.zones.values() if not z.discovered]
            if undiscovered:
                zone = random.choice(undiscovered)
                return SynaraAction(
                    action_type=ActionType.EXPLORE,
                    parameters={"zone": zone.name},
                    energy_cost=self.get_energy_cost(ActionType.EXPLORE, island),
                )
            return None

        elif action_name == "practice_skill":
            return SynaraAction(
                action_type=ActionType.PRACTICE_SKILL,
                energy_cost=self.get_energy_cost(ActionType.PRACTICE_SKILL, island),
            )

        elif action_name == "intensive_foraging":
            return SynaraAction(
                action_type=ActionType.FORAGE,
                parameters={"intensive": True},
                energy_cost=self.get_energy_cost(ActionType.FORAGE, island) * 2,
            )

        elif action_name == "preserve_food":
            if "preservation" in self.learned_skills:
                return SynaraAction(
                    action_type=ActionType.PRESERVE_FOOD,
                    energy_cost=self.get_energy_cost(ActionType.PRESERVE_FOOD, island),
                )
            return None

        elif action_name == "treat_wound":
            if "herbal_medicine" in self.learned_skills:
                return SynaraAction(
                    action_type=ActionType.TREAT_WOUND,
                    energy_cost=self.get_energy_cost(ActionType.TREAT_WOUND, island),
                )
            return None

        elif action_name == "formulate_hypothesis":
            return SynaraAction(
                action_type=ActionType.FORMULATE_HYPOTHESIS,
                energy_cost=self.get_energy_cost(ActionType.FORMULATE_HYPOTHESIS, island),
            )

        elif action_name == "test_hypothesis":
            # Test active hypothesis if we have one
            if self.active_hypothesis:
                return SynaraAction(
                    action_type=ActionType.TEST_HYPOTHESIS,
                    parameters={"hypothesis_id": self.active_hypothesis},
                    energy_cost=self.get_energy_cost(ActionType.TEST_HYPOTHESIS, island),
                )
            return None

        elif action_name == "choose_safer_action":
            # Default to resting when avoiding risk
            return SynaraAction(
                action_type=ActionType.REST,
                reasoning="Choosing safer action due to low health",
                energy_cost=0,
            )

        # SURVIVE-007: Add missing action conversions
        elif action_name == "fish":
            if "fishing" in self.learned_skills:
                return SynaraAction(
                    action_type=ActionType.FISH,
                    energy_cost=self.get_energy_cost(ActionType.FISH, island),
                    reasoning="Fishing for protein-rich food",
                )
            return None

        elif action_name == "work_on_cache":
            return SynaraAction(
                action_type=ActionType.WORK_ON_CACHE,
                energy_cost=self.get_energy_cost(ActionType.WORK_ON_CACHE, island),
                reasoning="Working on supply cache mathematical lock",
            )

        elif action_name == "set_trap":
            if "trap_making" in self.learned_skills:
                return SynaraAction(
                    action_type=ActionType.SET_TRAP,
                    energy_cost=self.get_energy_cost(ActionType.SET_TRAP, island),
                    reasoning="Setting trap for passive food collection",
                )
            return None

        elif action_name == "check_traps":
            if hasattr(self, 'active_traps') and self.active_traps > 0:
                return SynaraAction(
                    action_type=ActionType.CHECK_TRAPS,
                    energy_cost=self.get_energy_cost(ActionType.CHECK_TRAPS, island),
                    reasoning="Checking traps for caught food",
                )
            return None

        elif action_name == "make_salt":
            if "salt_evaporation" in self.learned_skills:
                return SynaraAction(
                    action_type=ActionType.MAKE_SALT,
                    energy_cost=self.get_energy_cost(ActionType.MAKE_SALT, island),
                    reasoning="Evaporating sea water to produce salt for fish preservation",
                )
            return None

        elif action_name == "salt_fish":
            if "salt_evaporation" in self.learned_skills and self.salt_supply > 0:
                # Check if we have fish to salt
                has_fish = any(f.food_type.value == "fish" for f in self.food_stockpile)
                if has_fish:
                    return SynaraAction(
                        action_type=ActionType.SALT_FISH,
                        energy_cost=self.get_energy_cost(ActionType.SALT_FISH, island),
                        reasoning="Salting fish for 60-day preservation",
                    )
            return None

        elif action_name == "skip_meal":
            return SynaraAction(
                action_type=ActionType.SKIP_MEAL,
                energy_cost=0,
                reasoning="Skipping meal to conserve food supply",
            )

        return None

    def _belief_based_decision(self, context: Dict, island: Island) -> Optional[SynaraAction]:
        """Make decision based on beliefs when no reflex matches."""
        belief_mean, level, confidence = self.beliefs.get_belief(context)

        # Prioritize based on needs
        # SURVIVE-007: Prefer fishing over foraging when skill is learned
        if self.days_without_food > 3 and self.food_days_available < 1:
            if "fishing" in self.learned_skills and self.energy >= 30:
                return SynaraAction(
                    action_type=ActionType.FISH,
                    energy_cost=self.get_energy_cost(ActionType.FISH, island),
                    belief_level=level,
                    confidence=confidence,
                    reasoning="Belief: Fishing for high-protein food (urgent)",
                )
            return SynaraAction(
                action_type=ActionType.FORAGE,
                energy_cost=self.get_energy_cost(ActionType.FORAGE, island),
                belief_level=level,
                confidence=confidence,
                reasoning="Belief: Food is priority",
            )

        if self.days_without_water > 0:
            return SynaraAction(
                action_type=ActionType.COLLECT_WATER,
                energy_cost=self.get_energy_cost(ActionType.COLLECT_WATER, island),
                belief_level=level,
                confidence=confidence,
                reasoning="Belief: Water is priority",
            )

        # Explore if stable
        if self.exploration_schedule.should_explore():
            undiscovered = [z for z in island.zones.values() if not z.discovered]
            if undiscovered:
                zone = random.choice(undiscovered)
                return SynaraAction(
                    action_type=ActionType.EXPLORE,
                    parameters={"zone": zone.name},
                    energy_cost=self.get_energy_cost(ActionType.EXPLORE, island),
                    belief_level=level,
                    confidence=confidence,
                    reasoning="Belief: Exploration for resources",
                )

        # SURVIVE-007: Default to fishing if skill learned, otherwise forage
        if "fishing" in self.learned_skills and self.energy >= 30:
            return SynaraAction(
                action_type=ActionType.FISH,
                energy_cost=self.get_energy_cost(ActionType.FISH, island),
                belief_level=level,
                confidence=confidence,
                reasoning="Belief: Default fishing (sustainable food)",
            )
        return SynaraAction(
            action_type=ActionType.FORAGE,
            energy_cost=self.get_energy_cost(ActionType.FORAGE, island),
            belief_level=level,
            confidence=confidence,
            reasoning="Belief: Default foraging",
        )

    def _log_decision(self, action: str, context: Dict, reasoning: str) -> None:
        """Log a decision for auditability."""
        self.decision_log.append({
            "day": self.day_survived,
            "action": action,
            "health": self.health,
            "energy": self.energy,
            "food_days": self.food_days_available,
            "water_days": self.water_days,
            "reasoning": reasoning,
            "context_summary": {
                "season": context.get("season"),
                "weather": context.get("weather"),
                "can_act": context.get("can_act"),
            },
        })

    # ===========================================
    # HYPOTHESIS TESTING SYSTEM
    # ===========================================

    def formulate_hypothesis(self, target_skill: str, approach: str, day: int) -> Hypothesis:
        """
        Formulate a hypothesis about how to learn a skill.

        Costs energy but is necessary for learning.
        """
        hypothesis_id = f"H{self.hypotheses_formulated + 1}_{target_skill}"
        hypothesis = Hypothesis(
            id=hypothesis_id,
            description=f"Testing if {approach} can teach {target_skill}",
            target_skill=target_skill,
            approach=approach,
            created_day=day,
        )
        self.hypotheses[hypothesis_id] = hypothesis
        self.hypotheses_formulated += 1
        self.active_hypothesis = hypothesis_id
        return hypothesis

    def test_hypothesis(self, hypothesis_id: str, island: Island) -> Dict[str, Any]:
        """
        Test a hypothesis. This is how learning happens.

        Returns result including success/failure and any injuries.
        """
        hypothesis = self.hypotheses.get(hypothesis_id)
        if not hypothesis:
            return {"success": False, "error": "Unknown hypothesis"}

        hypothesis.tests_conducted += 1

        # Testing has risk of dangerous failure
        dangerous_failure_chance = 0.05 + (0.05 * hypothesis.dangerous_failures)  # Increases with failures
        if random.random() < dangerous_failure_chance:
            hypothesis.dangerous_failures += 1
            self.dangerous_failures += 1
            injury_severity = random.uniform(0.1, 0.3)
            health_damage = int(injury_severity * 30)
            self.health = max(0, self.health - health_damage)
            self.injuries.append(Injury(
                name="experiment_injury",
                severity=injury_severity,
                days_to_heal=int(injury_severity * 14),
            ))
            return {
                "success": False,
                "dangerous_failure": True,
                "health_damage": health_damage,
                "message": f"Dangerous failure while testing: {hypothesis.approach}",
            }

        # Success probability depends on approach and tests
        # Increased base rate for L3 observation - learning should be achievable
        base_success_prob = 0.5 + (0.08 * hypothesis.tests_conducted)  # Was 0.3+0.05
        success = random.random() < min(0.9, base_success_prob)

        if success:
            hypothesis.successes += 1
            hypothesis.current_belief = min(0.95, hypothesis.current_belief + 0.15)

            # Add progress to skill
            skill = self.skills.get(hypothesis.target_skill)
            if skill:
                progress = skill.progress_per_success * random.uniform(0.8, 1.2)
                skill_learned = skill.add_progress(progress)

                if skill_learned:
                    hypothesis.validated = True
                    self.hypotheses_confirmed += 1
                    # SURVIVE-002: Clear active hypothesis to enable learning momentum
                    self.active_hypothesis = None
                    return {
                        "success": True,
                        "skill_learned": True,
                        "skill_name": hypothesis.target_skill,
                        "message": f"Learned skill: {hypothesis.target_skill}!",
                    }

                return {
                    "success": True,
                    "skill_progress": skill.progress,
                    "message": f"Progress on {hypothesis.target_skill}: {skill.progress:.0f}%",
                }

        else:
            hypothesis.failures += 1
            hypothesis.current_belief = max(0.1, hypothesis.current_belief - 0.05)

            # Check if hypothesis should be falsified
            if hypothesis.tests_conducted >= 5 and hypothesis.success_rate < 0.1:
                hypothesis.falsified = True
                self.hypotheses_falsified += 1
                return {
                    "success": False,
                    "hypothesis_falsified": True,
                    "message": f"Hypothesis falsified: {hypothesis.approach} doesn't work for {hypothesis.target_skill}",
                }

            return {
                "success": False,
                "message": f"Failed attempt at {hypothesis.approach}",
            }

    def get_promising_hypothesis(self) -> Optional[str]:
        """Get the most promising active hypothesis."""
        promising = [
            (hid, h) for hid, h in self.hypotheses.items()
            if h.is_promising
        ]
        if not promising:
            return None

        # Sort by belief and success rate
        promising.sort(key=lambda x: (x[1].current_belief, x[1].success_rate), reverse=True)
        return promising[0][0]

    # ===========================================
    # VITAL NEEDS AND HEALTH
    # ===========================================

    def consume_food(self, amount: int = 12, skip_meal: bool = False) -> Dict[str, Any]:
        """
        Consume food from stockpile.

        SURVIVE-005: Reduced daily consumption from 15 to 12 nutrition
        This makes food more sustainable for longer survival.

        SURVIVE-007: Supports partial eating and meal skipping
        - skip_meal: If True, intentionally skip eating to conserve food
        - Partial eating: Food carries over day to day (already supported)
        - Returns detailed info about consumption

        Returns dict with consumption details.
        """
        result = {
            "ate": False,
            "nutrition_consumed": 0,
            "meal_skipped": False,
            "partial_meal": False,
            "food_remaining": self.food_days_available,
        }

        # SURVIVE-007: Handle intentional meal skipping
        if skip_meal:
            self.days_without_food += 1
            self.meals_skipped += 1
            self.food_conservation_decisions += 1
            result["meal_skipped"] = True
            return result

        if not self.food_stockpile:
            self.days_without_food += 1
            return result

        # Consume from oldest first (FIFO) - this supports partial eating
        # as food items retain remaining nutrition_value
        self.food_stockpile.sort(key=lambda x: x.days_until_spoilage)

        remaining = amount
        nutrition_consumed = 0
        while remaining > 0 and self.food_stockpile:
            item = self.food_stockpile[0]
            if item.nutrition_value <= remaining:
                remaining -= item.nutrition_value
                nutrition_consumed += item.nutrition_value
                self.food_stockpile.pop(0)
            else:
                # SURVIVE-007: Partial consumption - food carries over
                item.nutrition_value -= remaining
                nutrition_consumed += remaining
                remaining = 0
                result["partial_meal"] = True
                self.partial_meals_eaten += 1

        self.days_without_food = 0
        self.meals_eaten += 1
        result["ate"] = True
        result["nutrition_consumed"] = nutrition_consumed
        result["food_remaining"] = self.food_days_available
        return result

    def consume_water(self) -> bool:
        """Consume water for the day."""
        if self.water_days >= 1:
            self.water_days -= 1
            self.days_without_water = 0
            return True
        else:
            self.days_without_water += 1
            return False

    def apply_daily_effects(self, island: Island) -> Dict[str, Any]:
        """
        Apply daily health effects from needs, weather, etc.

        Returns dict of effects applied.
        """
        effects = {
            "health_change": 0,
            "energy_change": 0,
            "morale_change": 0,
            "injuries_healed": [],
            "status": [],
        }

        # SURVIVE-004: PASSIVE HEALTH REGENERATION
        # Core insight: Health should slowly regenerate to counter long-tail damage
        # This allows Synara to survive longer and reach winter for L3 observation
        passive_regen = 2  # Base 2 health per day just from rest
        if self.shelter:
            passive_regen += 1  # Shelter helps recovery
        if self.morale > 60:
            passive_regen += 1  # Good morale aids healing
        if self.energy > 50:
            passive_regen += 1  # Having energy means body can repair

        # Apply passive regen BEFORE damage (so net effect is reduced damage)
        self.health = min(100, self.health + passive_regen)
        effects["health_change"] += passive_regen
        effects["status"].append(f"Passive healing: +{passive_regen}")

        # Water deprivation - SURVIVE-004: REDUCED damage
        if self.days_without_water >= 2:
            damage = 20  # Reduced from 30 - still serious but survivable
            self.health -= damage
            effects["health_change"] -= damage
            effects["status"].append("CRITICAL: Severe dehydration")
        elif self.days_without_water >= 1:
            damage = 5  # Reduced from 10
            self.health -= damage
            effects["health_change"] -= damage
            effects["status"].append("Dehydrated")

        # Food deprivation - SURVIVE-004: REDUCED damage
        if self.days_without_food >= 14:
            self.health = 0
            effects["status"].append("FATAL: Starvation")
        elif self.days_without_food >= 10:
            damage = 5  # Only kicks in at 10 days, not 8
            self.health -= damage
            effects["health_change"] -= damage
            effects["status"].append("Starving")
        elif self.days_without_food >= 8:
            damage = 2  # Minor damage at 8 days
            self.health -= damage
            effects["health_change"] -= damage
            effects["status"].append("Hungry")

        # Sleep deprivation - SURVIVE-004: REDUCED damage
        if self.hours_slept_today < self.MIN_SLEEP_HOURS:
            self.days_of_sleep_deprivation += 1
            if self.days_of_sleep_deprivation >= 4:  # Increased from 3
                self.morale -= 5  # Reduced from 10
                self.health -= 2  # Reduced from 5
                effects["morale_change"] -= 5
                effects["health_change"] -= 2
                effects["status"].append("Severe sleep deprivation")

        # Cold damage (winter without shelter) - SURVIVE-004: REDUCED
        cold_damage = island.get_cold_damage(self.shelter)
        if cold_damage > 0:
            actual_damage = int(cold_damage * 50)  # Halved from *100
            self.health -= actual_damage
            effects["health_change"] -= actual_damage
            effects["status"].append(f"Cold exposure: -{actual_damage} health")

        # SURVIVE-007: Shelter morale bonus
        # Shelter consumes wood/rope but provides daily morale boost
        if self.shelter:
            morale_bonus = 2  # Base bonus from having shelter
            # Better shelters give more morale
            if self.shelter.shelter_type.name == "Basic Hut":
                morale_bonus = 3
            elif self.shelter.shelter_type.name == "Fortified Shelter":
                morale_bonus = 5
            # Bonus from shelter_making skill
            if "shelter_making" in self.learned_skills:
                morale_bonus += 2  # Extra comfort from skilled shelter
            self.morale = min(100, self.morale + morale_bonus)
            effects["morale_change"] += morale_bonus
            effects["status"].append(f"Shelter comfort: +{morale_bonus} morale")

        # Natural healing (only if fed and watered) - SURVIVE-004: INCREASED
        if self.days_without_food == 0 and self.days_without_water == 0:
            base_heal = 8.0  # Increased from 5% - faster recovery for L3 observation
            heal_mod = island.get_healing_modifier()

            if self.shelter:
                heal_mod += 0.03  # Shelter helps more
            if self.morale > 60:
                heal_mod += 0.02  # Lowered threshold from 70
            if len(self.injuries) == 0:
                heal_mod += 0.02  # No injuries means faster healing

            total_heal = int((base_heal + heal_mod * 100))
            self.health = min(100, self.health + total_heal)
            effects["health_change"] += total_heal

        # Heal injuries
        has_medicine = "herbal_medicine" in self.learned_skills
        for injury in self.injuries[:]:
            if injury.heal_day(has_medicine):
                self.injuries.remove(injury)
                effects["injuries_healed"].append(injury.name)

        # Age food stockpile
        for item in self.food_stockpile[:]:
            if item.age_one_day():
                self.food_stockpile.remove(item)
                effects["status"].append(f"Food spoiled: {item.food_type.value}")

        # Check for death
        if self.health <= 0:
            self.is_alive = False
            if self.days_without_water >= 3:
                self.cause_of_death = "dehydration"
            elif self.days_without_food >= 14:
                self.cause_of_death = "starvation"
            else:
                self.cause_of_death = "health_zero"
            effects["status"].append(f"DEATH: {self.cause_of_death}")

        return effects

    def get_stats(self) -> Dict[str, Any]:
        """Get current statistics for metrics and SLO checking."""
        belief_stats = self.beliefs.get_stats()

        return {
            # Vital stats
            "health": self.health,
            "energy": self.energy,
            "morale": self.morale,
            "is_alive": self.is_alive,
            "day_survived": self.day_survived,
            "cause_of_death": self.cause_of_death,

            # Needs
            "food_days": self.food_days_available,
            "water_days": self.water_days,

            # Skills
            "skills_learned": len(self.learned_skills),
            "learned_skills": self.learned_skills,

            # Learning
            "hypotheses_formulated": self.hypotheses_formulated,
            "hypotheses_confirmed": self.hypotheses_confirmed,
            "hypotheses_falsified": self.hypotheses_falsified,
            "dangerous_failures": self.dangerous_failures,
            "hypothesis_efficiency": self.hypotheses_confirmed / max(1, self.hypotheses_formulated),

            # Decisions
            "decisions_made": self.decisions_made,
            "reflex_decisions": self.reflex_decisions,
            "belief_decisions": self.belief_decisions,
            "reflex_fire_rate": self.reflex_decisions / max(1, self.decisions_made),

            # Beliefs
            "belief_stats": belief_stats,
            "l2_usage_rate": belief_stats.get("l2_usage_rate", 0),

            # L3 metrics
            "energy_spent_learning": self.energy_spent_learning,
            "energy_spent_exploiting": self.energy_spent_exploiting,
            "skill_investment_rate": self.energy_spent_learning / max(1, self.energy_spent_learning + self.energy_spent_exploiting),
        }
