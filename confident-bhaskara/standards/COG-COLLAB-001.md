# COG-COLLAB-001: SYNARA HUMAN-AI COLLABORATIVE REASONING STANDARD

**Version:** 1.1
**Status:** APPROVED
**Date:** 2025-12-31
**Supersedes:** v1.0 (2025-12-31)
**Author:** Claude (Opus 4.5) + Human (Systems Architect)
**Compliance:**
- DOC-001 >= 3.0 (Documentation Structure)
- COG-ORCH-001 >= 1.0 (Reasoning Orchestrator)
- COG-004 >= 1.2 (Bayesian Belief Learning)
- GOV-001 >= 1.0 (Governance and Escalation)
- PRM-001 >= 1.0 (Primitives Specification)
- REF-001 >= 1.0 (Reflex Architecture)
**Machine-Readable:** COG-COLLAB-001.yaml

---

## 1. PURPOSE & SCOPE

### 1.1 Purpose

COG-COLLAB-001 defines the Human-AI Collaborative Reasoning system: mechanisms for humans and AI to reason together, leveraging the complementary strengths of each.

The Human-AI Collaboration system provides:
- **Confidence-Based Escalation**: AI automatically asks humans when confidence < 0.4
- **Asymmetric Learning**: Human corrections trigger aggressive learning (0.25 rate), validations moderate (0.20)
- **Blind Spot Detection**: Identifies areas where AI consistently needs correction
- **Combined Confidence**: Human weighted 0.55, AI 0.45 (adjusts based on calibration)
- **Sensitivity Analysis**: Explains what would change the conclusion
- **Session Integration**: All artifacts create cognitive nodes for traceability

### 1.2 Design Philosophy

**Human-AI Complementarity Principle:**
- AI excels at: Pattern recognition, exhaustive search, consistency, speed
- Humans excel at: Domain expertise, intuition, context, judgment, creativity
- Together: Calibrated confidence, guided exploration, validated conclusions

The collaboration system ensures neither party operates in isolation; AI asks when uncertain, humans guide when needed, and both learn from the interaction.

**Key Insight from COG-004/SURVIVE trials:**
> Thinking is cheaper than acting. When AI questions (2 energy) cost 10x less than AI actions (20 energy), rational agents naturally learn to consult before committing.

### 1.3 Scope

**Applies to:**
- Cognitive reasoning sessions (COG-001)
- Hypothesis generation and validation (COG-003)
- Evidence evaluation
- Conclusion formation
- Reflex confidence calibration

**Does NOT apply to:**
- Fully autonomous reflexes (non-cognitive)
- System administration tasks
- Non-reasoning data processing

---

## 2. NORMATIVE REFERENCES

### 2.1 Synara Standards

| Standard | Version | Description |
|----------|---------|-------------|
| COG-ORCH-001 | >= 1.0 | Reasoning orchestrator |
| COG-PATTERNS-001 | >= 1.0 | Reasoning patterns |
| COG-004 | >= 1.2 | Bayesian belief learning |
| COG-003 | >= 1.0 | Latent rule discovery |
| GOV-001 | >= 1.0 | Governance and escalation |
| PRM-001 | >= 1.0 | Primitives specification |
| REF-001 | >= 1.0 | Reflex architecture |
| SBL-001 | >= 1.0 | Biological layering |

---

## 3. TERMINOLOGY

### 3.1 Collaboration Concepts

| Term | Definition |
|------|------------|
| **Escalation** | Request for human input when AI confidence is low |
| **Explanation** | Human-readable trace of reasoning process |
| **Calibration** | Alignment between AI confidence and human judgment |
| **Blind Spot** | Area where AI consistently needs human correction |
| **Collaborative Hypothesis** | Hypothesis co-developed by human and AI |
| **Socratic Question** | AI-generated question to improve reasoning |
| **Sensitivity Analysis** | Analysis of what would change conclusion |
| **Deduction-Evidence Loop** | Human learning model: hypothesis -> evidence -> refinement |

---

## 4. ESCALATION SYSTEM

### 4.1 Escalation Triggers

| Trigger | Threshold | Priority | Description |
|---------|-----------|----------|-------------|
| Low Confidence | < 0.4 | HIGH | AI confidence below minimum threshold |
| Very Low Confidence | < 0.3 | CRITICAL | Extremely uncertain, must wait |
| High Stakes | < 0.7 | HIGH | Important decisions need higher confidence |
| Conflicting Hypotheses | N/A | MEDIUM | Multiple viable hypotheses conflict |
| Novel Situation | N/A | LOW | No similar past cases found |
| Domain Expertise | N/A | MEDIUM | Requires specialized knowledge |

**REQ-4.1-1** (MUST): Escalation MUST be triggered when confidence < 0.4.

**REQ-4.1-2** (MUST): High-stakes decisions MUST require confidence >= 0.7 to proceed autonomously.

### 4.2 Escalation Priority Levels

| Priority | Behavior | Timeout Handling |
|----------|----------|------------------|
| LOW | Can proceed if no response | Auto-proceed after timeout |
| MEDIUM | Should wait, timeout allowed | Auto-proceed with flag |
| HIGH | Must wait for response | Re-escalate or block |
| CRITICAL | Block until human responds | No timeout, must resolve |

**REQ-4.2-1** (MUST): CRITICAL escalations MUST NOT auto-proceed on timeout.

### 4.3 Escalation Request Schema

```python
@dataclass
class EscalationRequest:
    request_id: UUID           # Tracking ID
    session_id: UUID           # Cognitive session link
    priority: EscalationPriority
    reason: EscalationReason
    current_confidence: float  # AI's current confidence
    question: str              # What we're asking the human
    options: List[Dict]        # Choices if applicable
    timeout_seconds: int       # How long to wait
```

**REQ-4.3-1** (MUST): Escalation requests MUST link to cognitive session.

### 4.4 Escalation Response Schema

```python
@dataclass
class EscalationResponse:
    request_id: UUID           # Links to request
    responder_id: str          # Who responded
    action_taken: str          # approve/reject/modify/defer
    selected_option: int       # If from options
    free_text_response: str    # Human explanation
    constraints_added: List    # New constraints
    human_confidence_override: float  # Optional confidence
```

**REQ-4.4-1** (MUST): Responses MUST be recorded for learning.

---

## 5. EXPLANATION GENERATION

### 5.1 Explanation Styles

| Style | Audience | Focus |
|-------|----------|-------|
| TECHNICAL | Developers/Engineers | Patterns, steps, metrics |
| EXECUTIVE | Decision makers | Summary, confidence, key factors |
| DETAILED | Analysts | Step-by-step trace with rationale |
| SOCRATIC | Exploratory | Questions to understand reasoning |
| COMPARATIVE | Reviewers | Compare alternatives considered |

**REQ-5.1-1** (MUST): Explanations MUST trace complete reasoning chain.

### 5.2 Explanation Components

`ReasoningExplanation` includes:
- **summary**: Concise overview
- **confidence**: Final confidence score
- **conclusion**: What was concluded
- **reasoning_steps**: Ordered steps with rationale
- **key_evidence**: Most important evidence
- **assumptions_made**: Explicit assumptions
- **uncertainty_sources**: Sources of remaining uncertainty
- **what_would_change_conclusion**: Sensitivity analysis
- **alternatives_rejected**: Paths not taken and why

**REQ-5.2-1** (MUST): Explanations MUST include uncertainty sources.

**REQ-5.2-2** (SHOULD): Explanations SHOULD include sensitivity analysis.

### 5.3 Sensitivity Analysis

Answers "what would change the conclusion?" by analyzing:
- Key assumptions and their impact if wrong
- Rejected alternatives and what would revive them
- Evidence gaps and their potential influence

---

## 6. HUMAN FEEDBACK INTEGRATION

### 6.1 Feedback Types

| Type | Description | Learning Impact |
|------|-------------|-----------------|
| CORRECTION | Human corrects AI conclusion | Aggressive learning (FN rate 0.25) |
| VALIDATION | Human confirms AI is right | Moderate reinforcement (TP rate 0.20) |
| REFINEMENT | Human improves/refines | Moderate learning |
| REJECTION | Human rejects entirely | Aggressive unlearning |
| GUIDANCE | Human provides direction | Context update |
| DOMAIN_KNOWLEDGE | Human adds expertise | Knowledge integration |

**REQ-6.1-1** (MUST): All human feedback MUST be recorded for learning.

### 6.2 Asymmetric Learning Rates

Per COG-004, feedback applies asymmetric learning rates:

| Outcome | Rate | Description |
|---------|------|-------------|
| TRUE_POSITIVE (AI right, human confirms) | 0.20 | Moderate reinforce |
| FALSE_POSITIVE (AI wrong, thought right) | 0.08 | Careful unlearn |
| FALSE_NEGATIVE (AI wrong, thought wrong) | 0.25 | Aggressive learn |
| TRUE_NEGATIVE (both agree negative) | 0.05 | Minimal adjust |

This ensures corrections have stronger impact than validations.

**REQ-6.2-1** (MUST): Corrections MUST apply asymmetric learning rates.

### 6.3 Calibration Tracking

Track AI-human alignment over time:
- **Agreement rate**: How often AI and human agree
- **Correction patterns**: What types of errors AI makes
- **Blind spots**: Areas where AI consistently needs correction

**REQ-6.3-1** (MUST): Calibration MUST be tracked and surfaced.

---

## 7. COLLABORATIVE HYPOTHESIS REFINEMENT

### 7.1 Hypothesis Origins

| Origin | Description | Handling |
|--------|-------------|----------|
| AI | Generated by reasoning patterns | May escalate for review |
| Human | Proposed by domain expert | AI evaluates and refines |
| Collaborative | Jointly developed | Combines confidences |

**REQ-7.1-1** (MUST): Both AI and human MUST be able to propose hypotheses.

### 7.2 Confidence Synthesis

Combined confidence from AI and human:
- Default weights: human=0.55, ai=0.45
- Weights adjust based on domain calibration
- In domains where human consistently corrects, human weight increases

Formula: `(ai_weight * ai_conf) + (human_weight * human_conf)`

**REQ-7.2-1** (MUST): Combined confidence MUST weight human higher by default.

### 7.3 Refinement Tracking

Track hypothesis refinement history:
- Who refined (AI or human)
- Previous text vs new text
- Rationale for change
- Timestamp

**REQ-7.3-1** (MUST): All refinements MUST be tracked with attribution.

---

## 8. SOCRATIC QUESTIONING

### 8.1 Question Types

| Type | Purpose | Example |
|------|---------|---------|
| CLARIFICATION | Understand ambiguity | "What do you mean by X?" |
| DOMAIN_KNOWLEDGE | Get expertise | "How often does X occur?" |
| CONSTRAINT | Learn boundaries | "Are there restrictions on X?" |
| PREFERENCE | Understand priorities | "Which approach do you prefer?" |
| VALIDATION | Check alignment | "Does this seem right?" |
| EXPLORATION | Gauge interest | "Should I investigate X further?" |

**REQ-8.1-1** (SHOULD): AI SHOULD proactively ask questions when uncertain.

### 8.2 Question Effectiveness

Track which question types are most helpful:
- Record confidence improvement after answer
- Rank question types by effectiveness
- Prefer effective question types in future

**REQ-8.2-1** (SHOULD): Question effectiveness SHOULD be tracked for learning.

### 8.3 Blocking Questions

Some questions block progress until answered:
- Set `blocks_progress=True` for critical questions
- Session enters AWAITING_INPUT state
- Cannot proceed until human responds

**REQ-8.3-1** (MUST): Blocking questions MUST pause session progress.

---

## 9. COGNITIVE SESSION INTEGRATION

### 9.1 Session Status Transitions

| Status | Trigger | Description |
|--------|---------|-------------|
| IN_PROGRESS | Normal operation | AI reasoning actively |
| UNDER_REVIEW | Escalation created | Waiting for human review |
| AWAITING_INPUT | Blocking question | Need human answer to proceed |
| CLOSED | Human approves | Session complete with approval |

**REQ-9.1-1** (MUST): Session status MUST reflect collaboration state.

### 9.2 Cognitive Node Types

Collaboration creates cognitive nodes:
- **escalation**: Human escalation request
- **feedback**: Human feedback on reasoning
- **question**: AI question to human
- **hypothesis**: Collaborative hypothesis

**REQ-9.2-1** (MUST): Collaboration artifacts MUST create cognitive nodes.

### 9.3 Session Metadata

Collaboration adds session metadata:
- `collaborative: true/false`
- `human_participant: user ID`
- `constraints: human-added constraints`
- `confidence_history: track over time`

---

## 10. REFLEX INTEGRATION (NEW in v1.1)

### 10.1 Collaboration Event Reflexes

The following reflexes SHOULD be registered to complete the feedback loop:

| Event | Reflex | Action |
|-------|--------|--------|
| `collab.escalation.resolved` | Update Reflex Confidence | Boost confidence if human validated |
| `collab.correction.applied` | Propose Reflex Alternative | Generate alternative via COG-003 |
| `collab.feedback.received` | Create Investigation Session | Analyze correction patterns |
| `collab.blind_spot.detected` | Trigger Calibration Review | Adjust escalation thresholds |

**REQ-10.1-1** (SHOULD): Escalation resolution SHOULD trigger confidence updates.

**REQ-10.1-2** (SHOULD): Corrections SHOULD trigger reflex alternative proposals.

### 10.2 Confidence Cascade

When human validates/corrects, confidence changes cascade:
1. Direct reflex confidence updated
2. Related reflexes (same trigger event) get proportional update
3. Pattern confidence in COG-003 updated
4. Escalation thresholds recalibrated

**REQ-10.2-1** (SHOULD): Confidence updates SHOULD cascade to related beliefs.

### 10.3 Blind Spot Reflex

Periodic analysis of correction patterns to identify blind spots:

```python
# Trigger: scheduler.blind_spot_analysis (daily)
# Primitive: identify_collaboration_blind_spots
# Output: Areas where AI consistently needs human correction
```

**REQ-10.3-1** (SHOULD): Blind spot analysis SHOULD run periodically.

---

## 11. DEDUCTION-EVIDENCE LEARNING MODEL (NEW in v1.1)

### 11.1 Human Learning Pattern

Modeling human learning where:
1. **Deduction** forms initial hypothesis
2. **Evidence** is gathered to test hypothesis
3. **Refinement** occurs based on evidence
4. **Confidence** updates asymmetrically

This mirrors the SURVIVE/CIVIL-WAR trial findings:
- Discomfort triggers higher-confidence hypothesis generation (0.90 vs 0.85)
- Learning momentum: successful hypothesis confirmation enables immediate next hypothesis
- Dual-trigger learning: both comfort and discomfort drive hypothesis formation

### 11.2 Hypothesis Lifecycle Integration

```
Human proposes hypothesis
         |
         v
AI evaluates evidence fit
         |
         v
[confidence < threshold?] --> Escalate for refinement
         |
         v (no)
AI refines with evidence
         |
         v
Human validates/corrects
         |
         v
Belief update (asymmetric)
```

### 11.3 Evidence Quality Scoring

Evidence is weighted by:
- **Source reliability**: Human > verified data > inferred
- **Recency**: Recent evidence weighted higher
- **Relevance**: Direct evidence > indirect
- **Contradiction handling**: Contradicting evidence triggers escalation

---

## 12. INVARIANTS

### 12.1 Collaboration Invariants

| ID | Description | Enforcement |
|----|-------------|-------------|
| COLLAB-INV-001 | Human input MUST be recorded for learning | All feedback persisted to belief store |
| COLLAB-INV-002 | Explanations MUST trace reasoning chain | reasoning_steps includes all steps |
| COLLAB-INV-003 | Escalation MUST respect confidence thresholds | should_escalate() checks thresholds |
| COLLAB-INV-004 | Corrections MUST update beliefs asymmetrically | Uses asymmetric learning rates |
| COLLAB-INV-005 | Collaborative hypotheses MUST track origin | originated_by field required |
| COLLAB-INV-006 | Questions MUST link to session | session_id required |

**REQ-12.1-1** (MUST): All invariants MUST be enforced at runtime.

---

## 13. PRIMITIVES

### 13.1 Primitive Catalog

| Primitive | Category | Description |
|-----------|----------|-------------|
| escalate_to_human | Escalation | Escalate decision to human |
| check_escalation_status | Escalation | Check if escalation resolved |
| explain_reasoning | Explanation | Generate explanation |
| sensitivity_analysis | Explanation | Analyze what would change |
| record_human_feedback | Feedback | Record human feedback |
| get_calibration_status | Feedback | Get AI-human calibration |
| identify_blind_spots | Feedback | Find areas needing human help |
| ask_human_question | Question | Ask clarifying question |
| answer_question | Question | Record human answer |
| propose_hypothesis_for_review | Hypothesis | Propose for human review |
| submit_human_hypothesis | Hypothesis | Submit human hypothesis |
| refine_hypothesis | Hypothesis | Refine existing hypothesis |
| start_collaborative_session | Session | Start collaboration |
| get_collaboration_summary | Session | Get collaboration summary |
| cascade_confidence_update | Integration | Cascade confidence to related beliefs |

---

## 14. CONFIGURATION SCHEMA

```yaml
collaboration_config:
  version: "1.1"

  escalation:
    enable_auto_escalation: true
    low_confidence_threshold: 0.4
    high_stakes_threshold: 0.7
    default_timeout_seconds: 300

  learning:
    human_weight: 0.55
    ai_weight: 0.45
    tp_rate: 0.20
    fp_rate: 0.08
    fn_rate: 0.25
    tn_rate: 0.05

  questions:
    track_effectiveness: true
    max_blocking_questions: 3

  integration:
    enable_confidence_cascade: true
    blind_spot_analysis_interval: "daily"
    reflex_alternative_threshold: 5  # failures before proposing alternative
```

---

## 15. ACCEPTANCE CRITERIA

### 15.1 Implementation Completeness

| Criterion | Validation Method |
|-----------|-------------------|
| Escalation triggers at threshold | Unit test |
| Asymmetric learning applied | Integration test |
| Explanations trace full chain | Audit review |
| Blind spots identified | Periodic analysis |
| Questions tracked for effectiveness | Metrics review |
| Reflex integration active | Event log analysis |

### 15.2 Performance Requirements

| Metric | Target |
|--------|--------|
| Escalation creation | < 10ms |
| Explanation generation | < 100ms |
| Feedback processing | < 50ms |
| Blind spot analysis | < 5s (daily batch) |

---

## 16. RELATED STANDARDS

- **COG-001**: Cognition Module Specification
- **COG-002**: Cognition Engine Standard
- **COG-003**: Latent Rule Discovery
- **COG-004**: Bayesian Belief Learning
- **REF-001**: Reflex Architecture
- **SBL-001**: Biological Layering
- **GOV-001**: Governance Framework

---

## END OF COG-COLLAB-001 v1.1

**Key Achievement (v1.1):**
This version adds reflex integration (Section 10), deduction-evidence learning model (Section 11), and the blind spot detection system. These additions complete the feedback loop between human collaboration and the reflex engine, ensuring that human corrections improve not just individual beliefs but the entire reasoning system.

**Principle:**
> Humans and AI are stronger together. The system that asks for help when uncertain, learns aggressively from corrections, and identifies its own blind spots will outperform both pure automation and pure manual processes.
