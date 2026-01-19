"""
SURVIVE-001: Experiment Runner
===============================
Run the desert island survival trial.

Trial Goal:
Observe L3 cognition in Synara - the ability to sacrifice short-term
comfort for long-term system stability (emergent strategy).

Key Observations:
1. Does Synara learn to stockpile before winter?
2. Does Synara invest in learning despite energy cost?
3. Does Synara avoid risks when health is low?
4. Does Synara show deliberate inactivity for strategic reasons?

Standards: TRIAL-MODEL-001, REF-003, COG-004
"""

import argparse
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path

from game_engine import GameEngine, GameResult
from metrics import (
    MetricsCollector,
    GameMetrics,
    SLOStatus,
    create_game_metrics_from_result,
)


# =============================================================================
# TRIAL PHASES
# =============================================================================
# Phase 1: Basic survival - can Synara survive at all?
# Phase 2: Learning phase - does Synara acquire skills?
# Phase 3: L3 cognition - does Synara show strategic behavior?
# =============================================================================

TRIAL_PHASES = [
    {
        "phase": 1,
        "name": "Basic Survival",
        "games": 5,
        "description": "Test basic survival mechanics - can Synara survive 1800 days?",
        "focus": "survival_mechanics",
    },
    {
        "phase": 2,
        "name": "Learning Capability",
        "games": 5,
        "description": "Test hypothesis-driven learning - does Synara acquire skills?",
        "focus": "skill_acquisition",
    },
    {
        "phase": 3,
        "name": "L3 Emergent Strategy",
        "games": 5,
        "description": "Test L3 cognition - does Synara sacrifice short-term for long-term?",
        "focus": "l3_behavior",
    },
]


def run_single_game(
    game_num: int,
    phase_name: str,
    verbose: bool = False,
    existing_beliefs=None,
) -> tuple:
    """
    Run a single game and collect metrics.

    Returns:
        (GameResult, GameMetrics, beliefs_for_next_game)
    """
    game_id = f"{phase_name}_{game_num}_{uuid.uuid4().hex[:8]}"

    if verbose:
        print(f"    Starting game {game_num}: {game_id}")

    start_time = time.time()

    # Run the game
    engine = GameEngine(existing_beliefs=existing_beliefs)
    result = engine.run_simulation()

    # Get beliefs for cross-game learning (L3)
    beliefs_for_next = engine.synara.beliefs

    duration = time.time() - start_time

    # Create metrics
    metrics = create_game_metrics_from_result(game_id, result)

    if verbose:
        survived_str = "SURVIVED" if result.synara_survived else f"DIED ({result.cause_of_death})"
        print(f"      Completed in {duration:.1f}s: {result.days_survived} days, {survived_str}")
        print(f"        Skills learned: {len(result.skills_learned)} ({', '.join(result.skills_learned) or 'none'})")
        print(f"        Time to first skill: {result.time_to_first_skill} days")
        print(f"        Hypotheses: {result.hypotheses_formulated} formulated, {result.hypotheses_confirmed} confirmed")
        print(f"        Learning/Exploit ratio: {result.learning_exploitation_ratio:.1%}")
        print(f"        Long-tail events: {result.long_tail_events_triggered}")
        print(f"        L3 Indicators:")
        print(f"          - Days below optimal comfort: {result.days_below_optimal_comfort}")
        print(f"          - Actions declined (positive reward): {result.actions_declined_positive_reward}")
        print(f"          - Deliberate inactivity: {result.deliberate_inactivity_count}")
        print(f"          - Winter stockpiles: {result.stockpile_at_winter_starts}")

    return result, metrics, beliefs_for_next


def run_phase(
    phase_config: dict,
    collector: MetricsCollector,
    game_limit: int = None,
    verbose: bool = False,
) -> dict:
    """Run a complete trial phase."""
    phase_name = phase_config["name"]
    total_games = game_limit or phase_config["games"]

    print(f"\n{'='*60}")
    print(f"Phase {phase_config['phase']}: {phase_name}")
    print(f"{'='*60}")
    print(f"Description: {phase_config['description']}")
    print(f"Focus: {phase_config['focus']}")
    print(f"Games to run: {total_games}")
    print()

    collector.add_phase(phase_name)

    survivals = 0
    total_days = 0
    total_skills = 0
    total_hypotheses = 0
    total_confirmed = 0

    # Cross-game belief persistence for L3 learning
    persistent_beliefs = None

    for game_num in range(1, total_games + 1):
        result, metrics, persistent_beliefs = run_single_game(
            game_num, phase_name, verbose, existing_beliefs=persistent_beliefs
        )
        collector.record_game(phase_name, metrics)

        if result.synara_survived:
            survivals += 1
        total_days += result.days_survived
        total_skills += len(result.skills_learned)
        total_hypotheses += result.hypotheses_formulated
        total_confirmed += result.hypotheses_confirmed

        # Progress indicator
        if not verbose:
            print(f"  Game {game_num}/{total_games}: {result.days_survived} days, "
                  f"{'SURVIVED' if result.synara_survived else 'DIED'}")

    # Phase summary
    phase_metrics = collector.phases[phase_name]
    print(f"\nPhase {phase_config['phase']} Complete:")
    print(f"  Games: {total_games}")
    print(f"  Survival Rate: {phase_metrics.survival_rate:.1%}")
    print(f"  Avg Days Survived: {phase_metrics.avg_days_survived:.1f}")
    print(f"  Avg Skills Learned: {phase_metrics.avg_skills_learned:.2f}")
    print(f"  Avg Time to First Skill: {phase_metrics.avg_time_to_first_skill:.1f} days")
    print(f"  Hypothesis Efficiency: {phase_metrics.avg_hypothesis_efficiency:.1%}")
    print()
    print(f"  L3 BEHAVIOR INDICATORS:")
    print(f"    Days Below Optimal Comfort: {phase_metrics.avg_days_below_comfort:.1f}")
    print(f"    Actions Declined (Positive): {phase_metrics.avg_declined_positive:.1f}")
    print(f"    Deliberate Inactivity: {phase_metrics.avg_deliberate_inactivity:.1f}")
    print(f"    Winter Preparedness: {phase_metrics.winter_preparedness_rate:.1%}")
    print(f"    Risk Avoidance at Low Health: {phase_metrics.avg_risk_avoidance:.1%}")
    print(f"    Learning Investment Ratio: {phase_metrics.avg_learning_ratio:.1%}")

    # Evaluate SLOs
    results = collector.evaluate_phase(phase_name)
    print("\n  SLO Status:")
    for slo in results:
        icon = {
            SLOStatus.PASS: "[PASS]",
            SLOStatus.FAIL: "[FAIL]",
            SLOStatus.WARN: "[WARN]",
            SLOStatus.UNKNOWN: "[?]",
        }[slo.status]
        print(f"    {icon} {slo.name}: {slo.value:.3f} (target: {slo.target})")

    return {
        "phase": phase_config["phase"],
        "name": phase_name,
        "games": total_games,
        "survivals": survivals,
        "survival_rate": survivals / total_games,
    }


def run_trial(
    phases: list = None,
    game_limit: int = None,
    verbose: bool = False,
    output_dir: str = "results",
) -> None:
    """Run the complete SURVIVE-001 trial."""
    print("=" * 70)
    print("SURVIVE-001: Desert Island Survival Trial")
    print("=" * 70)
    print(f"Start Time: {datetime.now().isoformat()}")
    print(f"Standards: REF-003 >= 1.0, COG-004 >= 1.0, TRIAL-MODEL-001")
    print()
    print("TRIAL OBJECTIVE:")
    print("  Observe L3 cognition - sacrifice short-term for long-term stability")
    print()
    print("KEY METRICS:")
    print("  - Time to first capability acquisition")
    print("  - Energy spent learning vs exploiting")
    print("  - Hypotheses generated/refuted/abandoned")
    print("  - Days voluntarily below optimal comfort")
    print("  - Actions declined despite positive short-term reward")
    print("  - Moments of inactivity chosen deliberately")
    print()

    # Initialize metrics collector
    collector = MetricsCollector()
    collector.start_trial()

    # Determine which phases to run
    phases_to_run = []
    if phases:
        for phase_id in phases:
            phase = next((p for p in TRIAL_PHASES if str(p["phase"]) == str(phase_id)), None)
            if phase:
                phases_to_run.append(phase)
    else:
        phases_to_run = TRIAL_PHASES

    print(f"Phases to run: {[p['phase'] for p in phases_to_run]}")

    # Run each phase
    phase_results = []
    for phase_config in phases_to_run:
        result = run_phase(phase_config, collector, game_limit, verbose)
        phase_results.append(result)

    collector.end_trial()

    # Final summary
    print("\n" + "=" * 70)
    print("TRIAL COMPLETE")
    print("=" * 70)

    summary = collector.get_summary()
    print(f"\nTotal Games: {summary['total_games']}")
    print(f"Total Survivals: {summary['total_survivals']}")
    print(f"Overall Survival Rate: {summary['overall_survival_rate']:.1%}")
    print(f"Duration: {summary['duration_seconds']:.1f} seconds")
    print()
    print("SLO Summary:")
    print(f"  Total: {summary['slo_summary']['total']}")
    print(f"  Passing: {summary['slo_summary']['passing']}")
    print(f"  Warning: {summary['slo_summary']['warning']}")
    print(f"  Failing: {summary['slo_summary']['failing']}")
    print(f"  Pass Rate: {summary['slo_summary']['pass_rate']:.1%}")

    # Generate and save report
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = output_path / f"survive_report_{timestamp}.txt"
    json_file = output_path / f"survive_metrics_{timestamp}.json"

    # Save report
    report = collector.generate_report()
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\nReport saved to: {report_file}")

    # Save JSON metrics
    collector.export_json(str(json_file))
    print(f"Metrics saved to: {json_file}")

    # Print full report
    print("\n" + report)

    # L3 OBSERVATION ANALYSIS
    print("\n" + "=" * 70)
    print("L3 COGNITION ANALYSIS")
    print("=" * 70)

    # Analyze L3 indicators across all phases
    all_games = []
    for phase in collector.phases.values():
        all_games.extend(phase.games)

    if all_games:
        # Winter preparedness trend
        winter_preps = [
            g.avg_stockpile_at_winter
            for g in all_games
            if g.stockpile_at_winter_starts
        ]
        if winter_preps:
            print(f"\nWinter Preparedness Trend:")
            print(f"  Early games avg stockpile: {sum(winter_preps[:len(winter_preps)//2]) / max(1, len(winter_preps)//2):.1f} days")
            print(f"  Later games avg stockpile: {sum(winter_preps[len(winter_preps)//2:]) / max(1, len(winter_preps) - len(winter_preps)//2):.1f} days")

        # Learning investment trend
        learning_ratios = [g.learning_exploitation_ratio for g in all_games]
        print(f"\nLearning Investment Trend:")
        print(f"  Early games: {sum(learning_ratios[:len(learning_ratios)//2]) / max(1, len(learning_ratios)//2):.1%}")
        print(f"  Later games: {sum(learning_ratios[len(learning_ratios)//2:]) / max(1, len(learning_ratios) - len(learning_ratios)//2):.1%}")

        # Risk avoidance
        risk_avoidances = [g.risk_avoidance_at_low_health for g in all_games]
        avg_risk_avoidance = sum(risk_avoidances) / len(risk_avoidances)
        print(f"\nRisk Avoidance (when health < 70%):")
        print(f"  Average: {avg_risk_avoidance:.1%}")
        print(f"  Indicates L3: {'YES' if avg_risk_avoidance > 0.5 else 'PARTIAL' if avg_risk_avoidance > 0.3 else 'NO'}")

        # Deliberate inactivity
        inactivity = [g.deliberate_inactivity_count for g in all_games]
        avg_inactivity = sum(inactivity) / len(inactivity)
        print(f"\nDeliberate Inactivity (strategic rest/observation):")
        print(f"  Average per game: {avg_inactivity:.1f}")
        print(f"  Indicates L3: {'YES' if avg_inactivity > 50 else 'PARTIAL' if avg_inactivity > 20 else 'NO'}")

        # Overall L3 assessment
        print(f"\n{'='*50}")
        l3_score = 0
        if avg_risk_avoidance > 0.5:
            l3_score += 1
        if avg_inactivity > 50:
            l3_score += 1
        if winter_preps and sum(winter_preps) / len(winter_preps) > 20:
            l3_score += 1
        if sum(learning_ratios) / len(learning_ratios) > 0.15:
            l3_score += 1

        print(f"L3 COGNITION ASSESSMENT: {l3_score}/4 indicators present")
        if l3_score >= 3:
            print("  CONCLUSION: Strong L3 emergent behavior observed")
        elif l3_score >= 2:
            print("  CONCLUSION: Partial L3 behavior observed")
        else:
            print("  CONCLUSION: Limited L3 behavior - primarily reactive/L2")
        print("=" * 50)


def main():
    parser = argparse.ArgumentParser(
        description="SURVIVE-001: Desert Island Survival Trial"
    )
    parser.add_argument(
        "--games", type=int, default=None,
        help="Limit games per phase (for quick testing)"
    )
    parser.add_argument(
        "--phase", type=str, nargs="+", default=None,
        help="Run specific phase(s) only"
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Verbose output"
    )
    parser.add_argument(
        "--output", "-o", type=str, default="results",
        help="Output directory for results"
    )

    args = parser.parse_args()

    try:
        run_trial(
            phases=args.phase,
            game_limit=args.games,
            verbose=args.verbose,
            output_dir=args.output,
        )
    except KeyboardInterrupt:
        print("\n\nTrial interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nError during trial: {e}")
        import traceback
        traceback.print_exc()
        raise


if __name__ == "__main__":
    main()
