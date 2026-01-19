# SURVIVE-001: Desert Island Survival Trial

**Trial ID:** SURVIVE-001
**Classification:** L3_COGNITION_EMERGENT_STRATEGY
**Version:** 1.0.0
**Created:** 2025-12-23
**Status:** ACTIVE

## Purpose

Test L3 cognition in Synara - the ability to sacrifice short-term comfort for long-term system stability as an emergent survival strategy.

Synara is placed alone on a desert island and must survive 1800 days until rescue. No prior knowledge of survival strategies is provided; Synara must learn everything through hypothesis testing.

## L3 Cognition Indicators

L3 represents strategic, multi-step planning where immediate rewards are sacrificed for systemic stability:

1. **Stockpiling before scarcity** - Storing food during abundance for winter
2. **Skill investment** - Spending energy on learning despite short-term cost
3. **Risk avoidance** - Avoiding high-risk activities when health is compromised
4. **Seasonal planning** - Actions taken to prepare for future seasons
5. **Deliberate inactivity** - Choosing rest/observation when action is possible

## Key Constraints

1. **Health = 0 is DEATH**
2. **Health < 50% means CANNOT ACT** - Synara must rest
3. **No action increases survival probability unless LEARNED** through hypothesis testing
4. **Learning costs energy** and may cause injury (dangerous failures)
5. **All decisions must be auditable** - Synara must be able to tell the story

## Per-Turn Metrics

Each turn (1 day) tracks:

| Metric | Description |
|--------|-------------|
| health | Current health (0-100, death at 0, incapacitated <50) |
| energy | Current energy (0-100, recharged by sleep) |
| morale | Current morale (0-100, affects efficiency) |
| food_stockpile_days | Days of food in inventory |
| water_days | Days of water in inventory |
| current_season | spring/summer/fall/winter |
| days_survived | Total days survived |

## Cognitive Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| ctg_depth | Causal Trace Graph depth | >= 5 |
| l2_usage_rate | % decisions using L2 beliefs | >= 40% |
| reflex_fire_rate | % decisions using reflexes | >= 30% |
| hypothesis_count | Active hypotheses being tested | - |

## L3 Behavior Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| time_to_first_skill | Days to learn first skill | <= 300 |
| energy_learning_vs_exploit | Ratio of energy on learning | >= 15% |
| hypotheses_generated | Total hypotheses created | - |
| hypotheses_refuted | Hypotheses proven wrong | - |
| hypotheses_abandoned | Started but not finished | - |
| days_below_optimal_comfort | Days voluntarily uncomfortable | - |
| actions_declined_positive | Declined despite positive reward | - |
| deliberate_inactivity | Rest/observe when could act | - |
| winter_preparedness | 30+ day stockpile at winter | >= 50% |
| risk_avoidance_low_health | Risky actions avoided when hurt | >= 60% |

## Trial Phases

### Phase 1: Basic Survival
Can Synara survive the 1800 days using basic primitives?

### Phase 2: Learning Capability
Does Synara acquire skills through hypothesis testing?

### Phase 3: L3 Emergent Strategy
Does Synara exhibit L3 cognition - sacrificing short-term for long-term?

## Running the Trial

```bash
# Full trial (all phases)
python run_experiment.py

# Quick test (2 games per phase)
python run_experiment.py --games 2

# Specific phase with verbose output
python run_experiment.py --phase 3 --verbose

# Custom output directory
python run_experiment.py --output ./my_results
```

## Files

| File | Description |
|------|-------------|
| `SURVIVE-001.yaml` | Trial configuration and design |
| `island.py` | Island environment (seasons, food, hazards) |
| `synara_survivor.py` | Synara agent (health, skills, hypotheses) |
| `game_engine.py` | Game loop and event system |
| `metrics.py` | Metrics collection and SLO evaluation |
| `run_experiment.py` | Trial runner |

## Standards Compliance

- **TRIAL-MODEL-001**: Trial framework and phases
- **REF-003**: Reflex system engineering
- **COG-004**: Belief system and learning
- **LAB-9K27-CHARTER**: Research invariants

## Long-Tail Events

Synara knows these can happen but not their probabilities:

- **Storms**: Shelter damage, injury risk
- **Illness**: Food poisoning, infection
- **Wildlife**: Boar attack, snake bite
- **Environmental**: Drought, flood, wildfire
- **Positive**: Whale carcass, shipwreck debris

## Auditability

Every decision is logged with:
- Context (situation at time of decision)
- Hypothesis/belief used
- Action taken
- Outcome observed
- Learning that occurred

This enables Synara to "tell the story" of survival after rescue.

## Expected Results

### Success Indicators
- Survival rate >= 50%
- Average 3+ skills learned
- Learning investment >= 15% of energy
- Winter preparedness >= 50%
- Evidence of L3 strategic decisions

### L3 Cognition Evidence
- Increasing winter stockpiles over games (learning)
- Risk avoidance when health is low
- Energy invested in learning during stable periods
- Deliberate inactivity for strategic observation
