"""
SURVIVE-001: Desert Island Environment
=======================================
The island environment Synara must survive on for 1800 days.

Key Features:
- Seasonal food availability (spring/summer/fall/winter)
- Scarce resources requiring strategic planning
- Multiple food sources with different properties
- Weather events and hazards
- Discovery zones for learning opportunities

Standards: REF-003, COG-004, TRIAL-MODEL-001
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Any
from enum import Enum
import random
import math


class Season(Enum):
    """The four seasons, each 90 days."""
    SPRING = "spring"
    SUMMER = "summer"
    FALL = "fall"
    WINTER = "winter"


class Weather(Enum):
    """Current weather conditions."""
    CLEAR = "clear"
    CLOUDY = "cloudy"
    RAIN = "rain"
    STORM = "storm"
    DROUGHT = "drought"  # Extended dry period


class FoodType(Enum):
    """Types of food available on the island."""
    BANANAS = "bananas"
    COCONUTS = "coconuts"
    BERRIES = "berries"
    CRABS = "crabs"
    FISH = "fish"
    PRESERVED_FISH = "preserved_fish"
    DRIED_FRUIT = "dried_fruit"
    SALTED_FISH = "salted_fish"  # SURVIVE-007: Salt-preserved fish, 60 day spoilage


@dataclass
class FoodSource:
    """Definition of a food source."""
    food_type: FoodType
    name: str
    base_availability: float  # 0-1, chance of finding per attempt
    seasonal_multipliers: Dict[Season, float]
    energy_to_gather: int
    nutrition_value: int  # Days of food provided
    spoilage_days: int
    requires_skill: Optional[str] = None
    requires_tool: Optional[str] = None
    provides_water: bool = False
    poisonous_chance: float = 0.0  # Chance of poison if not skilled
    injury_chance: float = 0.0  # Chance of injury while gathering


@dataclass
class FoodItem:
    """An actual food item in inventory."""
    food_type: FoodType
    nutrition_value: int
    days_until_spoilage: int
    quantity: int = 1

    def age_one_day(self) -> bool:
        """Age the food by one day. Returns True if spoiled."""
        self.days_until_spoilage -= 1
        return self.days_until_spoilage <= 0


@dataclass
class ShelterType:
    """Type of shelter that can be built."""
    name: str
    build_energy: int  # Total energy to build
    build_days: int  # Days to complete
    protection: float  # 0-1 general protection
    cold_protection: float  # 0-1 protection from winter cold
    storm_protection: float  # 0-1 protection from storms
    durability_days: int  # Days before needs repair
    requires_skill: Optional[str] = None


@dataclass
class Shelter:
    """A built shelter instance."""
    shelter_type: ShelterType
    days_since_repair: int = 0
    damage_level: float = 0.0  # 0-1, 1 = destroyed

    @property
    def effective_protection(self) -> float:
        """Protection reduced by damage."""
        return self.shelter_type.protection * (1 - self.damage_level)

    @property
    def needs_repair(self) -> bool:
        return self.days_since_repair >= self.shelter_type.durability_days * 0.8

    def take_damage(self, amount: float) -> None:
        """Take storm/weather damage."""
        self.damage_level = min(1.0, self.damage_level + amount)

    def repair(self, amount: float) -> None:
        """Repair the shelter."""
        self.damage_level = max(0.0, self.damage_level - amount)
        if self.damage_level < 0.1:
            self.days_since_repair = 0


@dataclass
class Zone:
    """An explorable zone on the island."""
    name: str
    discovered: bool = False
    food_sources: List[FoodType] = field(default_factory=list)
    has_water: bool = False
    has_salt_deposit: bool = False
    has_medicinal_plants: bool = False
    exploration_risk: float = 0.0  # Injury chance while exploring
    description: str = ""


class Island:
    """
    The desert island environment.

    Manages:
    - Seasonal cycles (90 days per season)
    - Weather patterns
    - Food source availability
    - Zones and discoveries
    - Environmental hazards
    """

    def __init__(self):
        self.day = 0
        self.current_season = Season.SPRING
        self.current_weather = Weather.CLEAR
        self.days_in_current_weather = 0

        # Weather event tracking
        self.drought_days_remaining = 0
        self.storm_intensity = 0.0

        # Initialize food sources
        self.food_sources = self._create_food_sources()

        # Initialize shelter types
        self.shelter_types = self._create_shelter_types()

        # Initialize zones
        self.zones = self._create_zones()

        # Stockpile tracking (for L3 metrics)
        self.peak_food_stockpile = 0
        self.food_stockpile_at_winter_start = []

    def _create_food_sources(self) -> Dict[FoodType, FoodSource]:
        """Create all available food sources."""
        return {
            # ADJUSTED FOR L3 OBSERVATION:
            # Base availability increased to allow survival long enough
            # to face strategic decisions (reach winter, learn skills)
            # But seasonal variation remains strong to force planning
            # SURVIVE-006: Increased spoilage times - food was spoiling too fast
            # SURVIVE-010: Further increased nutrition and fall yields - stockpiles weren't building
            FoodType.BANANAS: FoodSource(
                food_type=FoodType.BANANAS,
                name="Bananas",
                base_availability=0.75,  # SURVIVE-010: Up from 0.7 - more reliable
                seasonal_multipliers={
                    Season.SPRING: 1.0,
                    Season.SUMMER: 1.5,
                    Season.FALL: 1.5,  # SURVIVE-010: Increased from 1.3 - harvest season!
                    Season.WINTER: 0.2,  # SCARCE in winter - forces stockpiling
                },
                energy_to_gather=8,  # Reduced from 10
                nutrition_value=22,  # SURVIVE-010: Increased from 18 - ~2 days of food
                spoilage_days=12,  # SURVIVE-010: Increased from 10 - bananas last longer
                injury_chance=0.01,  # Reduced risk
            ),
            FoodType.COCONUTS: FoodSource(
                food_type=FoodType.COCONUTS,
                name="Coconuts",
                base_availability=0.65,  # SURVIVE-010: Up from 0.6 - more reliable
                seasonal_multipliers={
                    Season.SPRING: 1.0,
                    Season.SUMMER: 1.3,
                    Season.FALL: 1.5,  # SURVIVE-010: Increased from 1.4 - harvest season!
                    Season.WINTER: 0.4,  # Reduced in winter
                },
                energy_to_gather=10,  # SURVIVE-010: Reduced from 12 - easier to gather
                nutrition_value=25,  # SURVIVE-010: Increased from 22
                spoilage_days=28,  # SURVIVE-010: Increased from 21 - coconuts are very sturdy
                provides_water=True,
                injury_chance=0.02,
            ),
            FoodType.BERRIES: FoodSource(
                food_type=FoodType.BERRIES,
                name="Berries",
                base_availability=0.8,  # Up from 0.6 - easy early food
                seasonal_multipliers={
                    Season.SPRING: 1.5,
                    Season.SUMMER: 1.2,
                    Season.FALL: 1.0,  # SURVIVE-009: Increased from 0.6 - late berries!
                    Season.WINTER: 0.0,  # ZERO in winter - critical!
                },
                energy_to_gather=6,  # Reduced from 8
                nutrition_value=12,
                spoilage_days=7,  # Increased from 3 - dried berries last longer
                poisonous_chance=0.05,  # Reduced from 0.10
            ),
            FoodType.CRABS: FoodSource(
                food_type=FoodType.CRABS,
                name="Crabs",
                base_availability=0.3,
                seasonal_multipliers={
                    Season.SPRING: 1.0,
                    Season.SUMMER: 1.2,
                    Season.FALL: 1.0,
                    Season.WINTER: 0.6,
                },
                energy_to_gather=20,
                nutrition_value=25,
                spoilage_days=5,  # Increased from 2 - cooked crabs last
                requires_skill="basic_foraging",
                injury_chance=0.05,  # Pinching, slippery rocks
            ),
            FoodType.FISH: FoodSource(
                food_type=FoodType.FISH,
                name="Fish",
                base_availability=0.0,  # Cannot fish without learning
                seasonal_multipliers={
                    Season.SPRING: 1.0,
                    Season.SUMMER: 1.2,
                    Season.FALL: 1.0,  # SURVIVE-010: Increased from 0.8 - fish still active in fall
                    Season.WINTER: 0.5,  # SURVIVE-010: Increased from 0.4 - not as harsh
                },
                energy_to_gather=25,  # SURVIVE-010: Reduced from 30 - fishing is skilled work
                nutrition_value=60,  # SURVIVE-010: Increased from 50 - fish is primary protein
                spoilage_days=5,  # Increased from 2 - smoked/dried fish
                requires_skill="fishing",
                requires_tool="fishing_equipment",
                injury_chance=0.02,  # Hooks, slippery surfaces
            ),
            FoodType.PRESERVED_FISH: FoodSource(
                food_type=FoodType.PRESERVED_FISH,
                name="Preserved Fish",
                base_availability=0.0,  # Must be crafted
                seasonal_multipliers={s: 1.0 for s in Season},  # No seasonal variation
                energy_to_gather=0,  # Crafted, not gathered
                nutrition_value=35,
                spoilage_days=60,
                requires_skill="preservation",
            ),
            FoodType.DRIED_FRUIT: FoodSource(
                food_type=FoodType.DRIED_FRUIT,
                name="Dried Fruit",
                base_availability=0.0,  # Must be crafted
                seasonal_multipliers={s: 1.0 for s in Season},
                energy_to_gather=0,
                nutrition_value=12,
                spoilage_days=90,
                requires_skill="preservation",
            ),
            # SURVIVE-007: Salted fish - requires salt_evaporation skill
            FoodType.SALTED_FISH: FoodSource(
                food_type=FoodType.SALTED_FISH,
                name="Salted Fish",
                base_availability=0.0,  # Must be crafted
                seasonal_multipliers={s: 1.0 for s in Season},  # No seasonal variation
                energy_to_gather=0,  # Crafted, not gathered
                nutrition_value=45,  # Slightly less than fresh fish (50) due to processing
                spoilage_days=60,  # SURVIVE-007: 60 days - salt preservation is very effective
                requires_skill="salt_evaporation",
            ),
        }

    def _create_shelter_types(self) -> Dict[str, ShelterType]:
        """Create available shelter types."""
        return {
            "leaf_shelter": ShelterType(
                name="Leaf Shelter",
                build_energy=50,
                build_days=2,
                protection=0.3,
                cold_protection=0.2,
                storm_protection=0.1,
                durability_days=30,
            ),
            "basic_hut": ShelterType(
                name="Basic Hut",
                build_energy=200,
                build_days=7,
                protection=0.6,
                cold_protection=0.5,
                storm_protection=0.4,
                durability_days=90,
                requires_skill="construction",
            ),
            "fortified_shelter": ShelterType(
                name="Fortified Shelter",
                build_energy=500,
                build_days=20,
                protection=0.9,
                cold_protection=0.8,
                storm_protection=0.8,
                durability_days=365,
                requires_skill="advanced_construction",
            ),
        }

    def _create_zones(self) -> Dict[str, Zone]:
        """Create explorable zones on the island."""
        return {
            "beach": Zone(
                name="Beach",
                discovered=True,  # Starting zone
                food_sources=[FoodType.COCONUTS, FoodType.CRABS],
                has_water=False,
                exploration_risk=0.01,
                description="Sandy beach with coconut palms",
            ),
            "forest": Zone(
                name="Forest",
                discovered=True,
                food_sources=[FoodType.BANANAS, FoodType.BERRIES],
                has_water=False,
                exploration_risk=0.03,
                description="Dense tropical forest",
            ),
            "stream": Zone(
                name="Stream",
                discovered=True,
                food_sources=[],
                has_water=True,
                exploration_risk=0.02,
                description="Fresh water stream",
            ),
            "cliffs": Zone(
                name="Cliffs",
                discovered=False,
                food_sources=[FoodType.BERRIES],
                has_water=False,
                has_salt_deposit=True,  # Critical for preservation!
                exploration_risk=0.10,  # High risk
                description="Rocky cliffs overlooking the ocean",
            ),
            "lagoon": Zone(
                name="Lagoon",
                discovered=False,
                food_sources=[FoodType.FISH, FoodType.CRABS],
                has_water=False,
                exploration_risk=0.03,
                description="Calm lagoon with fish",
            ),
            "jungle_interior": Zone(
                name="Jungle Interior",
                discovered=False,
                food_sources=[FoodType.BANANAS, FoodType.BERRIES],
                has_water=True,
                has_medicinal_plants=True,  # Critical for herbal_medicine
                exploration_risk=0.08,
                description="Deep jungle with many secrets",
            ),
        }

    def get_season(self, day: int) -> Season:
        """Determine the season for a given day."""
        day_of_year = day % 360  # 4 seasons * 90 days
        if day_of_year < 90:
            return Season.SPRING
        elif day_of_year < 180:
            return Season.SUMMER
        elif day_of_year < 270:
            return Season.FALL
        else:
            return Season.WINTER

    def get_days_until_season_change(self, day: int) -> int:
        """Days until the next season starts."""
        day_of_year = day % 360
        current_season_end = ((day_of_year // 90) + 1) * 90
        return current_season_end - day_of_year

    def advance_day(self) -> Dict[str, Any]:
        """
        Advance the island by one day.

        Returns dict with events that occurred.
        """
        self.day += 1
        old_season = self.current_season
        self.current_season = self.get_season(self.day)

        events = {
            "day": self.day,
            "season": self.current_season.value,
            "season_changed": old_season != self.current_season,
            "weather": self.current_weather.value,
            "hazards": [],
            "discoveries": [],
        }

        # Track winter stockpile for L3 metrics
        if old_season != Season.WINTER and self.current_season == Season.WINTER:
            events["winter_started"] = True

        # Update weather
        self._update_weather(events)

        return events

    def _update_weather(self, events: Dict) -> None:
        """Update weather for the day."""
        self.days_in_current_weather += 1

        # Handle ongoing drought
        if self.drought_days_remaining > 0:
            self.drought_days_remaining -= 1
            self.current_weather = Weather.DROUGHT
            if self.drought_days_remaining == 0:
                events["hazards"].append({
                    "type": "drought_ended",
                    "message": "The drought has ended",
                })
            return

        # SURVIVE-002: Reduced storm probabilities - less hostile environment
        storm_probs = {
            Season.SPRING: 0.03,   # Reduced from 0.05
            Season.SUMMER: 0.08,   # Reduced from 0.15
            Season.FALL: 0.05,     # Reduced from 0.10
            Season.WINTER: 0.12,   # Reduced from 0.20
        }

        # SURVIVE-002: Rain probabilities by season - MORE RAIN for water collection
        # Rain is GOOD for survival (water collection) so we increase it
        rain_probs = {
            Season.SPRING: 0.35,   # Spring showers
            Season.SUMMER: 0.20,   # Some summer rain
            Season.FALL: 0.30,     # Fall rain
            Season.WINTER: 0.25,   # Winter rain
        }

        # Check for weather changes
        roll = random.random()

        if self.current_weather == Weather.STORM:
            # Storms last 1-2 days (reduced from 1-3)
            if self.days_in_current_weather >= random.randint(1, 2):
                self.current_weather = Weather.RAIN  # Storms end with rain (water!)
                self.days_in_current_weather = 0
                events["hazards"].append({
                    "type": "storm_ended",
                    "message": "The storm has passed, leaving rain",
                })
        elif roll < storm_probs[self.current_season]:
            # New storm
            self.current_weather = Weather.STORM
            self.storm_intensity = random.uniform(0.2, 0.7)  # Reduced intensity
            self.days_in_current_weather = 0
            events["hazards"].append({
                "type": "storm_started",
                "intensity": self.storm_intensity,
                "message": f"A storm has hit the island (intensity: {self.storm_intensity:.0%})",
            })
        elif roll < 0.01 and self.current_season == Season.SUMMER:
            # SURVIVE-002: Drought MUCH less likely (0.01 vs 0.02) and shorter
            self.drought_days_remaining = random.randint(7, 15)  # Reduced from 15-30
            self.current_weather = Weather.DROUGHT
            events["hazards"].append({
                "type": "drought_started",
                "duration": self.drought_days_remaining,
                "message": f"A drought has begun (expected duration: {self.drought_days_remaining} days)",
            })
        else:
            # SURVIVE-002: Weather cycling favors rain more
            if random.random() < 0.25:  # Increased from 0.2
                # Weighted towards rain for water collection
                rain_roll = random.random()
                if rain_roll < rain_probs[self.current_season]:
                    self.current_weather = Weather.RAIN
                elif rain_roll < rain_probs[self.current_season] + 0.3:
                    self.current_weather = Weather.CLOUDY
                else:
                    self.current_weather = Weather.CLEAR
                self.days_in_current_weather = 0

    def get_food_availability(self, food_type: FoodType) -> float:
        """
        Get current availability of a food type (0-1).

        Considers season, weather, and base availability.
        """
        source = self.food_sources.get(food_type)
        if not source:
            return 0.0

        base = source.base_availability
        seasonal_mult = source.seasonal_multipliers.get(self.current_season, 1.0)

        # Weather modifiers
        weather_mult = 1.0
        if self.current_weather == Weather.STORM:
            weather_mult = 0.2  # Very hard to forage in storm
        elif self.current_weather == Weather.DROUGHT:
            weather_mult = 0.5  # Reduced in drought
        elif self.current_weather == Weather.RAIN:
            weather_mult = 0.8  # Slightly harder in rain

        return min(1.0, base * seasonal_mult * weather_mult)

    def get_water_availability(self, has_rain_collection: bool = False, has_water_storage: bool = False) -> float:
        """
        Get current water availability (0-1).

        SURVIVE-002: Water is ABUNDANT on the island - stream is reliable
        Water skills dramatically improve collection efficiency
        - rain_collection: Doubles rain collection efficiency
        - water_storage: Provides buffer against drought
        """
        # SURVIVE-002: Stream is very reliable - water should NOT be the killer
        base = 0.98  # Increased from 0.95 - stream almost always works

        if self.current_weather == Weather.DROUGHT:
            # Even in drought, stream has some water
            if has_water_storage:
                return 0.8  # Storage provides strong buffer
            return 0.6  # Increased from 0.4 - drought less harsh
        elif self.current_season == Season.WINTER:
            return 0.9  # Increased from 0.75 - winter still has water
        elif self.current_weather == Weather.RAIN:
            # Rain collection skill maximizes rainy day water gathering
            if has_rain_collection:
                return 1.5  # Can collect EXTRA water when raining
            return 1.0  # Easy to collect rain
        elif self.current_weather == Weather.CLOUDY:
            # Even cloudy days might have some moisture
            if has_rain_collection:
                return 1.1  # Can collect dew with skill
            return 0.95
        elif self.current_weather == Weather.STORM:
            # Storms bring lots of water if you can stay safe
            if has_rain_collection:
                return 1.8  # Massive collection during storms
            return 1.2  # Some water despite danger

        return base

    def get_energy_multiplier(self) -> float:
        """
        Get energy cost multiplier based on conditions.

        Returns multiplier (1.0 = normal, >1.0 = costs more energy).
        """
        mult = 1.0

        # Summer heat penalty
        if self.current_season == Season.SUMMER:
            mult *= 1.2

        # Storm makes everything harder
        if self.current_weather == Weather.STORM:
            mult *= 1.5

        return mult

    def get_healing_modifier(self) -> float:
        """
        Get healing rate modifier based on conditions.

        Returns modifier to add to base 3% healing.
        """
        mod = 0.0

        # Weather effects
        if self.current_weather == Weather.STORM:
            mod -= 0.01  # Harder to rest in storm

        return mod

    def explore_zone(self, zone_name: str) -> Dict[str, Any]:
        """
        Attempt to explore and discover a zone.

        Returns exploration results.
        """
        zone = self.zones.get(zone_name)
        if not zone:
            return {"success": False, "error": "Unknown zone"}

        if zone.discovered:
            return {"success": True, "already_discovered": True, "zone": zone}

        # Check for injury during exploration
        if random.random() < zone.exploration_risk:
            injury_severity = random.uniform(0.1, 0.5)  # 10-50% of serious injury
            return {
                "success": False,
                "injury": True,
                "injury_severity": injury_severity,
                "message": f"Injured while exploring {zone_name}",
            }

        # Discovery successful
        zone.discovered = True
        discoveries = []

        if zone.has_salt_deposit:
            discoveries.append("salt_deposit")
        if zone.has_medicinal_plants:
            discoveries.append("medicinal_plants")
        if zone.has_water:
            discoveries.append("water_source")

        return {
            "success": True,
            "zone": zone,
            "discoveries": discoveries,
            "food_sources_unlocked": zone.food_sources,
            "message": f"Discovered {zone_name}!",
        }

    def get_foraging_result(
        self,
        food_type: FoodType,
        synara_skills: List[str],
        synara_tools: List[str],
    ) -> Dict[str, Any]:
        """
        Attempt to gather a specific food type.

        Returns result including success, food acquired, or injuries.
        """
        source = self.food_sources.get(food_type)
        if not source:
            return {"success": False, "error": "Unknown food type"}

        # Check requirements
        if source.requires_skill and source.requires_skill not in synara_skills:
            return {
                "success": False,
                "error": f"Requires skill: {source.requires_skill}",
                "skill_required": source.requires_skill,
            }

        if source.requires_tool and source.requires_tool not in synara_tools:
            return {
                "success": False,
                "error": f"Requires tool: {source.requires_tool}",
                "tool_required": source.requires_tool,
            }

        availability = self.get_food_availability(food_type)

        # Roll for success
        if random.random() > availability:
            return {
                "success": False,
                "message": f"Could not find any {source.name}",
                "energy_spent": source.energy_to_gather,
            }

        # Check for injury
        if random.random() < source.injury_chance:
            return {
                "success": False,
                "injury": True,
                "injury_type": "minor_cut",
                "health_damage": 5,
                "message": f"Injured while gathering {source.name}",
                "energy_spent": source.energy_to_gather,
            }

        # Check for poison (berries)
        if source.poisonous_chance > 0 and "berry_identification" not in synara_skills:
            if random.random() < source.poisonous_chance:
                return {
                    "success": False,
                    "poisoned": True,
                    "health_damage": 20,
                    "days_sick": 2,
                    "message": f"Ate poisonous {source.name}!",
                    "energy_spent": source.energy_to_gather,
                }

        # Success! Create food item
        # SURVIVE-005: Increased base yields for food sustainability
        base_quantity = random.randint(2, 4)  # Increased from 1-3 to 2-4

        # Skill bonuses for better yields
        skill_bonus = 0
        if food_type == FoodType.FISH:
            if "net_making" in synara_skills:
                skill_bonus += 2  # Nets catch more fish
            if "advanced_fishing" in synara_skills:
                skill_bonus += 3  # Deep water fishing = bigger catches
        elif food_type == FoodType.BERRIES:
            if "berry_identification" in synara_skills:
                skill_bonus += 1  # Know where to look
        elif food_type in [FoodType.BANANAS, FoodType.COCONUTS]:
            if "basic_foraging" in synara_skills:
                skill_bonus += 1  # Better gathering technique

        quantity = base_quantity + skill_bonus
        food_item = FoodItem(
            food_type=food_type,
            nutrition_value=source.nutrition_value * quantity,
            days_until_spoilage=source.spoilage_days,
            quantity=quantity,
        )

        result = {
            "success": True,
            "food": food_item,
            "energy_spent": source.energy_to_gather,
            "message": f"Gathered {quantity} {source.name}",
        }

        # Bonus: coconuts provide water
        if source.provides_water:
            result["water_bonus"] = 0.5 * quantity  # Half day water per coconut

        return result

    def get_storm_damage(self, shelter: Optional[Shelter]) -> Dict[str, Any]:
        """
        Calculate storm damage to shelter and potential injuries.
        """
        if self.current_weather != Weather.STORM:
            return {"damage": 0, "injury": False}

        base_damage = self.storm_intensity * 0.3  # 0-30% damage potential

        if shelter is None:
            # No shelter - full exposure
            injury_chance = self.storm_intensity * 0.15
            injury = random.random() < injury_chance

            return {
                "damage": 0,
                "injury": injury,
                "injury_severity": random.uniform(0.1, 0.3) if injury else 0,
                "message": "Exposed to storm with no shelter!",
            }

        # Shelter reduces damage
        protection = shelter.shelter_type.storm_protection * (1 - shelter.damage_level)
        actual_damage = base_damage * (1 - protection)

        shelter.take_damage(actual_damage)

        # Still possible to get injured even with shelter if it's damaged
        injury_chance = self.storm_intensity * 0.05 * shelter.damage_level
        injury = random.random() < injury_chance

        return {
            "damage": actual_damage,
            "shelter_destroyed": shelter.damage_level >= 1.0,
            "injury": injury,
            "injury_severity": random.uniform(0.05, 0.15) if injury else 0,
            "message": f"Storm damage to shelter: {actual_damage:.0%}",
        }

    def get_cold_damage(self, shelter: Optional[Shelter]) -> float:
        """
        Calculate health damage from cold (winter without shelter).

        Returns health damage per day.
        """
        if self.current_season != Season.WINTER:
            return 0.0

        if shelter is None:
            return 0.02  # 2% health loss per day without shelter in winter

        cold_protection = shelter.shelter_type.cold_protection * (1 - shelter.damage_level)
        return 0.02 * (1 - cold_protection)

    def get_context(self) -> Dict[str, Any]:
        """
        Get current island context for decision-making.
        """
        return {
            "day": self.day,
            "season": self.current_season.value,
            "days_until_season_change": self.get_days_until_season_change(self.day),
            "weather": self.current_weather.value,
            "is_storm": self.current_weather == Weather.STORM,
            "is_drought": self.current_weather == Weather.DROUGHT,
            "drought_days_remaining": self.drought_days_remaining,
            "water_availability": self.get_water_availability(),
            "energy_multiplier": self.get_energy_multiplier(),
            "discovered_zones": [z.name for z in self.zones.values() if z.discovered],
            "undiscovered_zones": [z.name for z in self.zones.values() if not z.discovered],
            "has_salt_deposit": any(z.has_salt_deposit and z.discovered for z in self.zones.values()),
            "has_medicinal_plants": any(z.has_medicinal_plants and z.discovered for z in self.zones.values()),
        }
