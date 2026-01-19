# RCONF-001: Reflexes Configuration Standard

**Standard ID:** RCONF-001
**Title:** Reflexes Configuration Standard
**Version:** 2.3.0
**Status:** Draft
**Category:** Configuration Standards
**Author:** Synara Standards Committee
**Created:** 2025-11-29
**Last Updated:** 2025-11-29

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-11-29 | Synara Standards Committee | Initial release |

---

## Table of Contents

1. [Scope and Purpose](#1-scope-and-purpose)
2. [Normative References](#2-normative-references)
3. [Reflex Architecture](#3-reflex-architecture)
4. [Security Reflexes](#4-security-reflexes)
5. [Identity Reflexes](#5-identity-reflexes)
6. [Tenant Reflexes](#6-tenant-reflexes)
7. [Binder Reflexes](#7-binder-reflexes)
8. [Forms Reflexes](#8-forms-reflexes)
9. [Governance Reflexes](#9-governance-reflexes)
10. [ERM Reflexes](#10-erm-reflexes)
11. [Task Reflexes](#11-task-reflexes)
12. [SOP Reflexes](#12-sop-reflexes)
13. [Risk Reflexes](#13-risk-reflexes)
14. [Telemetry Reflexes](#14-telemetry-reflexes)
15. [Scheduler Reflexes](#15-scheduler-reflexes)
16. [Configuration Summary](#16-configuration-summary)
17. [Acceptance Criteria](#17-acceptance-criteria)
18. [Compliance Mapping](#18-compliance-mapping)
19. [Cross-References](#19-cross-references)
20. [Revision History](#20-revision-history)
21. [Appendix A: Reflex Quick Reference](#appendix-a-reflex-quick-reference)

---

## 1. Scope and Purpose

### 1.1 Overview

RCONF-001 establishes the **canonical reflex configuration** for the Synara Cortex QMS platform. This standard consolidates all reflex definitions from implementation standards into a single authoritative source, ensuring consistent autonomous behavior across all system modules.

### 1.2 Objectives

| Objective | Description |
|-----------|-------------|
| **Centralization** | Single source of truth for all reflex definitions |
| **Consistency** | Uniform reflex patterns across implementation standards |
| **Traceability** | Clear mapping from triggers to actions |
| **Compliance** | Regulatory alignment for automated responses |
| **Maintainability** | Simplified updates through centralized configuration |

### 1.3 Scope

This standard defines:

- **Event-Driven Reflexes**: Immediate responses to system events
- **Temporal Reflexes**: Scheduled and time-based automated actions
- **Governance Reflexes**: Bayesian judgment and compliance enforcement
- **Neural Links**: Trigger-response event synapses

### 1.4 Applicability

RCONF-001 applies to all Synara Cortex modules requiring autonomous behavioral responses:

| Module | Implementation Standard | Reflex Count |
|--------|------------------------|--------------|
| Security | SEC-002 | 4 |
| Identity | IDN-002 | 4 |
| Tenant | TEN-002 | 3 |
| Binder | BIND-002 | 3 |
| Forms | FORM-002 | 6 |
| Governance | GOV-002, POL-001 | 8 + 3 patterns |
| Cognition | COG-001, COG-002 | 12 (reflex of reflexes) |
| ERM | ERM-002 | 5 |
| Task | TASK-002 | 10 |
| SOP | SOP-002 | 5 |
| Risk | RISK-002 | 7 |
| Telemetry | TEL-002 | 6 |
| Scheduler | SCH-001, SCH-002, SCH-003 | 12 |

**Total Named Reflexes:** 83+

---

## 2. Normative References

### 2.1 Required Standards

The following standards are required for implementation:

| Standard | Title | Relevance |
|----------|-------|-----------|
| **DOC-001** | Documentation Conventions | Document formatting |
| **XRF-001** | Cross-Reference Framework | Section linking |
| **SCG-001** | Standards Compilation Guide | Compilation rules |
| **SCG-002** | Standards Build Reporting | Build verification |
| **ECONF-001** | Event Configuration Standard | Trigger event definitions |
| **MCONF-001** | Model Configuration Standard | Infrastructure models |
| **PCONF-001** | Primitives Configuration Standard | Type definitions |

### 2.2 Implementation Standards

Reflex definitions are consumed by these implementation standards:

| Standard | Title | Section Reference |
|----------|-------|-------------------|
| **SEC-002** | Security Implementation | §6 Reflexes |
| **IDN-002** | Identity Implementation | §6 Reflexes |
| **TEN-002** | Tenant Implementation | §6 Reflexes |
| **BIND-002** | Binder Implementation | §6 Reflexes |
| **FORM-002** | Forms Implementation | §6 Reflexes |
| **GOV-002** | Governance Implementation | §6 Reflexes |
| **POL-001** | Cognitive Policy Framework | §4 Policy Evaluation |
| **POL-002** | Compliance & Redaction | §3 Classification |
| **COG-001** | Cognition Module Standard | §8 Reflexes |
| **COG-002** | Cognition Engine Standard | §6 Engine Phases |
| **REF-002** | Reflex Implementation | Base patterns |
| **TEL-001** | Telemetry Standard | §8 Alerting |
| **TEL-002** | Telemetry Implementation | §6 Reflexes |
| **SCH-001** | Cognitive Scheduler Standard | §8 Scheduler Reflexes |
| **SCH-002** | Scheduler Advanced Operations | §9 Resilience Reflexes |
| **SCH-003** | Scheduler Intelligence | §10 ML Reflexes |

### 2.3 Regulatory Framework

| Regulation | Applicability |
|------------|---------------|
| **21 CFR Part 11** | Audit trail automation |
| **ISO 9001:2015** | Quality management reflexes |
| **ISO 27001** | Security response automation |
| **GDPR** | Data protection reflexes |

---

## 3. Reflex Architecture

### 3.1 Reflex Categories

```
┌─────────────────────────────────────────────────────────────────┐
│                    SYNARA REFLEX ARCHITECTURE                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │
│  │   EVENT     │  │  TEMPORAL   │  │      GOVERNANCE         │ │
│  │  REFLEXES   │  │  REFLEXES   │  │       REFLEXES          │ │
│  ├─────────────┤  ├─────────────┤  ├─────────────────────────┤ │
│  │ Immediate   │  │ Scheduled   │  │ Bayesian Judgment       │ │
│  │ Trigger →   │  │ Periodic →  │  │ Rule Evaluation →       │ │
│  │ Response    │  │ Action      │  │ ALLOW/BLOCK/ESCALATE    │ │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │                    NEURAL LINKS                              ││
│  │  trigger_event → response_event (weighted priority)         ││
│  └─────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 Reflex Execution Model

All reflexes follow a common execution contract:

```python
class ReflexExecution:
    """Base reflex execution contract per RCONF-001."""

    def execute(self, context: dict) -> ReflexResult:
        """
        Execute reflex with context.

        Args:
            context: Required fields per PCONF-001:
                - correlation_id: UUID trace identifier
                - tenant_id: Tenant scope
                - timestamp: ISO 8601 execution time
                - trigger_event: Event that triggered reflex
                - payload: Event-specific data

        Returns:
            ReflexResult with outcome and audit trail
        """
        pass
```

### 3.3 Infrastructure Models

Per MCONF-001 §5 (Core Domain Models):

| Model | Table | Purpose |
|-------|-------|---------|
| **TemporalReflex** | core_temporalreflex | Scheduled reflex definitions |
| **DelayedExecution** | core_delayedexecution | Pending scheduled actions |
| **GovernanceRule** | core_governancerule | Bayesian judgment rules |
| **NeuralLink** | core_neurallink | Event synapse mappings |
| **ReflexBundle** | core_reflexbundle | Compliance reflex packages |

### 3.4 Temporal Reflex Behaviors

Per REF-002, temporal reflexes support four behavior types:

| Behavior | Description | Example |
|----------|-------------|---------|
| **decay** | Value diminishes over time | Training competency expiration |
| **delay** | Action deferred by interval | Document review reminder |
| **anticipation** | Warning before deadline | Training expiring soon |
| **hybrid** | Multiple timing patterns | Multi-stage approval reminders |

### 3.5 JSONLogic Conditions

Reflex conditions use JSONLogic expressions evaluated against event context:

```json
{
  "and": [
    {"==": [{"var": "event.type"}, "security.auth.failed"]},
    {">=": [{"var": "attempt_count"}, 5]},
    {"<": [{"var": "time_window_minutes"}, 15]}
  ]
}
```

### 3.6 Performance Requirements

| Reflex Type | SLO | Max Latency |
|-------------|-----|-------------|
| Event-Driven | Immediate | < 100ms |
| Temporal Check | Batch | < 5s per batch |
| Governance Eval | Real-time | < 200ms |
| Neural Link | Sync | < 50ms |

### 3.7 Taxonomy Scope and Extensibility

<!-- begin: normative -->

> **Distinction (SYS-100 §8.7):** Reflex configuration taxonomies are **system infrastructure**, not user-facing domain concepts. The polymorphic taxonomy principle applies to domain entities processed by reflexes, not reflex definitions.

**System-Level Constants (Fixed):**

| Taxonomy | Purpose | Customizable? |
|----------|---------|---------------|
| Reflex Categories | Grouping (security, forms, domain) | No - infrastructure |
| Execution Frequencies | Timing patterns | No - infrastructure |
| Performance SLOs | Latency contracts | No - infrastructure |

**User-Defined Extensions:**

Users create custom reflexes via the Reflex Editor (SYS-100 §8.6.4):

```yaml
# config/reflexes/custom/crm.yaml
id: RCONF-CRM-001
name: LeadScoringReflex
trigger_event: crm.interaction.logged
category: domain
condition:
  ">=": [{"var": "interaction_count"}, 3]
actions:
  - primitive: crm.calculate_lead_score
  - event: crm.lead.qualified
```

**Domain Taxonomy Reference:**

For user-customizable taxonomies in reflex conditions/actions (e.g., lead tiers, customer statuses), see:
- **SYS-100 §8.7** - Polymorphic Taxonomy Principle
- **MOD-001 §4** - Registry Pattern

> **Example:** A reflex condition checks `lead_tier == 'strategic'` where `strategic` is defined in `TierRegistry`, allowing users to customize tier definitions without modifying reflex code.

<!-- end: normative -->

### 3.8 Reflex Arc Implementation

<!-- begin: normative -->

Per REF-002 §3.3, reflex arcs are composed sequences of events, reflexes, and primitives. RCONF-001 defines the **implementation contracts** for reflex arc interoperability.

#### 3.8.1 Arc Binding Schema

Each reflex definition MUST specify arc bindings:

```yaml
# Reflex Arc Binding Schema (per RCONF-001 §3.8)
reflex:
  id: RCONF-XXX-NNN
  name: ExampleReflex

  # INPUT BINDING (from ECONF-001)
  trigger_event: namespace.entity.action
  condition: { JSONLogic expression }

  # PROCESS BINDING (reflex logic)
  handler: module.handler_function
  priority: HIGH|NORMAL|LOW|BACKGROUND
  slo_ms: 100

  # OUTPUT BINDING (to PCONF-001 + ECONF-001)
  action:
    primitive: primitive.name        # PCONF-001 reference
    payload_map:                     # JMESPath transformation
      input_field: "payload.source_field"
  emit_event: namespace.entity.action  # Cascade trigger
  cascade_triggers: [event1, event2]   # Downstream arc events
```

#### 3.8.2 Interoperability Requirements

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| **Event Compatibility** | ECONF-001 | `trigger_event` MUST exist in ECONF-001 namespace |
| **Primitive Compatibility** | PCONF-001 | `action.primitive` MUST exist in PCONF-001 catalog |
| **Cascade Compatibility** | RCONF-001 | `emit_event` MUST have matching `trigger_event` in RCONF-001 |
| **Context Propagation** | PCONF-001 §3.3 | `correlation_id`, `tenant_id`, `timestamp` MUST propagate |
| **CTG Recording** | CTG-001 §4 | All arc executions create CTG nodes |

#### 3.8.3 Arc Execution Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    RCONF-001 REFLEX ARC EXECUTION                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  1. EVENT RECEIVED (ECONF-001)                                          │
│     ├── Event: sched.task.failed                                        │
│     ├── Payload: {task_id, retry_count, error_code}                     │
│     └── Context: {correlation_id, tenant_id, timestamp}                 │
│                                                                         │
│  2. REFLEX MATCHING (RCONF-001 §3.2)                                    │
│     ├── Query: ReflexRegistry.get_for_event(trigger_event, tenant_id)   │
│     └── Result: [TaskFailedRetryReflex, TaskDLQReflex]                  │
│                                                                         │
│  3. CONDITION EVALUATION (REF-002 §7.2)                                 │
│     ├── TaskFailedRetryReflex: retry_count < max_retries → TRUE         │
│     └── TaskDLQReflex: retry_count >= max_retries → FALSE (skipped)     │
│                                                                         │
│  4. PRIMITIVE EXECUTION (PCONF-001)                                     │
│     ├── Primitive: sched.task.enqueue                                   │
│     ├── Input: {task_id, delay_ms: backoff}                             │
│     └── Output: {new_task_id, status: QUEUED}                           │
│                                                                         │
│  5. EVENT EMISSION (ECONF-001)                                          │
│     ├── emit_event: sched.task.enqueued                                 │
│     ├── Payload: {task_id, status, retry_count: N+1}                    │
│     └── CASCADE → triggers GovernancePreflightReflex                    │
│                                                                         │
│  6. CTG RECORDING (CTG-001)                                             │
│     └── Node: {type: reflex_execution, parent: trigger_event_node}      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

#### 3.8.4 Example Arc Definitions

**Scheduler Circuit Breaker Arc (SCH-002):**

```yaml
# Arc: Task Failure → Circuit Open → Half-Open Probe → Circuit Close
arc_id: ARC-SCH-CIRCUIT
description: "Circuit breaker state machine via reflex arc"
steps:
  - reflex: RCONF-SCH-003 (CircuitOpenReflex)
    trigger: sched.task.failed
    condition: failure_count >= threshold AND circuit_state == CLOSED
    primitive: sched.circuit.transition
    emit: sched.circuit.opened

  - reflex: RCONF-SCH-004 (CircuitHalfOpenProbeReflex)
    trigger: temporal(reset_timeout)
    primitive: sched.circuit.probe
    emit: sched.circuit.half_opened

  - reflex: RCONF-SCH-005 (CircuitCloseReflex)
    trigger: sched.task.completed
    condition: circuit_state == HALF_OPEN AND probe_success
    primitive: sched.circuit.reset
    emit: sched.circuit.closed
```

**Risk-to-Task Cascade Arc (RISK-002):**

```yaml
# Arc: Risk Change → RPN Recalc → Level Change → Task Auto-Create
arc_id: ARC-RISK-TASK
description: "Automatic task creation for high-risk levels"
steps:
  - reflex: RCONF-RISK-001 (RPNRecalculationReflex)
    trigger: risk.scores.changed
    primitive: risk.calculate_rpn
    emit: risk.rpn.recalculated

  - reflex: RCONF-RISK-002 (LevelChangeReflex)
    trigger: risk.rpn.recalculated
    condition: level_crossed_threshold
    primitive: risk.update_level
    emit: risk.level.changed

  - reflex: RCONF-RISK-003 (TaskAutoCreateReflex)
    trigger: risk.level.changed
    condition: new_level IN [high, critical]
    primitive: task.create
    emit: task.created
```

**Cognition RCA Cascade Arc (COG-001):**

```yaml
# Arc: RCA Request → Session → CTG Import → Root Cause Detection
arc_id: ARC-COG-RCA
description: "Root cause analysis workflow via cognition engine"
meta_orchestrator: true  # "Reflex of reflexes"
steps:
  - reflex: COG-RCA-001 (CreateSessionReflex)
    trigger: analysis.rca.requested
    primitive: cognition.session.create
    emit: cognition.session.started
    cascade_triggers: [cognition.session.started]

  - reflex: COG-RCA-002 (ImportCTGReflex)
    trigger: cognition.session.started
    condition: session_type == RCA
    primitive: cognition.graph.import_ctg
    emit: cognition.graph.initialized

  - reflex: COG-RCA-003 (DetectRootCauseReflex)
    trigger: cognition.node.added
    condition: node_type == cause AND confidence >= 0.85
    primitive: cognition.validate_root_cause
    emit: cognition.root_cause.identified
    governance_check: CGS-1001
```

#### 3.8.5 Arc Validation Rules

| Rule | Validation | Error |
|------|------------|-------|
| **ARC-V001** | `trigger_event` exists in ECONF-001 | `InvalidTriggerEventError` |
| **ARC-V002** | `action.primitive` exists in PCONF-001 | `InvalidPrimitiveError` |
| **ARC-V003** | `emit_event` has downstream reflex | Warning (orphan event) |
| **ARC-V004** | No cycles in cascade chain | `CascadeCycleDetectedError` |
| **ARC-V005** | Cascade depth ≤ 10 | `CascadeDepthExceededError` |
| **ARC-V006** | Context fields propagate | `MissingContextError` |

**Reference:** REF-002 §3.3 for concept, REF-002 §8 for exceptions.

<!-- end: normative -->

---

## 4. Security Reflexes

### 4.1 Overview

Security reflexes provide autonomous threat detection and response per SEC-002. These reflexes execute immediately upon security event detection.

**Namespace:** `security.*`
**Implementation:** SEC-002 §6

### 4.2 Reflex Definitions

#### 4.2.1 BruteForceDetectionReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SEC-001 |
| **Name** | BruteForceDetectionReflex |
| **Trigger Event** | `security.auth.failed` |
| **Frequency** | Immediate |
| **Description** | Detects brute force login attempts |

**Condition (JSONLogic):**
```json
{
  "and": [
    {">=": [{"var": "attempt_count"}, 5]},
    {"<": [{"var": "time_window_minutes"}, 15]}
  ]
}
```

**Actions:**
1. Lock user account temporarily
2. Publish `security.account.locked` event
3. Create security incident record
4. Notify security administrator

#### 4.2.2 ThreatAlertReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SEC-002 |
| **Name** | ThreatAlertReflex |
| **Trigger Event** | `security.threat.detected` |
| **Frequency** | Immediate |
| **Description** | Escalates detected security threats |

**Condition (JSONLogic):**
```json
{
  ">=": [{"var": "threat_score"}, 0.7]
}
```

**Actions:**
1. Publish `security.alert.critical` event
2. Create high-priority incident
3. Send immediate notification to SOC
4. Log detailed threat context

#### 4.2.3 AccessAuditReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SEC-003 |
| **Name** | AccessAuditReflex |
| **Trigger Event** | `security.access.*` |
| **Frequency** | Immediate |
| **Description** | Audits all access control events |

**Actions:**
1. Create immutable audit log entry
2. Update access metrics
3. Check against anomaly baseline
4. Trigger alert if anomaly detected

#### 4.2.4 PrivilegeEscalationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SEC-004 |
| **Name** | PrivilegeEscalationReflex |
| **Trigger Event** | `security.privilege.changed` |
| **Frequency** | Immediate |
| **Description** | Monitors privilege escalations |

**Condition (JSONLogic):**
```json
{
  "or": [
    {"==": [{"var": "new_role"}, "admin"]},
    {"==": [{"var": "new_role"}, "superuser"]},
    {"in": ["write", {"var": "added_permissions"}]}
  ]
}
```

**Actions:**
1. Create audit trail entry
2. Verify change authorization
3. Notify security team if unscheduled
4. Publish `security.privilege.escalated` event

### 4.3 Security Reflex Summary

| Reflex | Trigger | Threshold | Response Time |
|--------|---------|-----------|---------------|
| BruteForceDetection | auth.failed | 5 in 15min | < 100ms |
| ThreatAlert | threat.detected | score ≥ 0.7 | < 100ms |
| AccessAudit | access.* | All events | < 100ms |
| PrivilegeEscalation | privilege.changed | Admin/Superuser | < 100ms |

---

## 5. Identity Reflexes

### 5.1 Overview

Identity reflexes automate user lifecycle and credential management per IDN-002. These reflexes respond to identity-related events.

**Namespace:** `identity.*`
**Implementation:** IDN-002 §6

### 5.2 Reflex Definitions

#### 5.2.1 WelcomeEmailReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-IDN-001 |
| **Name** | WelcomeEmailReflex |
| **Trigger Event** | `identity.user.created` |
| **Frequency** | Immediate |
| **Description** | Sends welcome email to new users |

**Actions:**
1. Generate welcome email template
2. Include initial setup instructions
3. Send via notification service
4. Log delivery confirmation

#### 5.2.2 PasswordResetReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-IDN-002 |
| **Name** | PasswordResetReflex |
| **Trigger Event** | `identity.password.reset_requested` |
| **Frequency** | Immediate |
| **Description** | Processes password reset requests |

**Actions:**
1. Generate secure reset token
2. Create time-limited reset link
3. Send reset email to verified address
4. Log reset request with correlation ID

#### 5.2.3 RoleChangeAuditReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-IDN-003 |
| **Name** | RoleChangeAuditReflex |
| **Trigger Event** | `identity.role.changed` |
| **Frequency** | Immediate |
| **Description** | Audits role assignment changes |

**Actions:**
1. Create immutable audit entry
2. Record before/after states
3. Capture authorization context
4. Publish `identity.audit.role_change` event

#### 5.2.4 UserDeactivationCleanupReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-IDN-004 |
| **Name** | UserDeactivationCleanupReflex |
| **Trigger Event** | `identity.user.deactivated` |
| **Frequency** | Immediate |
| **Description** | Cleans up after user deactivation |

**Actions:**
1. Revoke all active sessions
2. Disable API keys and tokens
3. Transfer document ownership (if configured)
4. Archive user data per retention policy
5. Publish `identity.cleanup.completed` event

### 5.3 Identity Reflex Summary

| Reflex | Trigger | Action | Response Time |
|--------|---------|--------|---------------|
| WelcomeEmail | user.created | Email | < 5s |
| PasswordReset | password.reset_requested | Token + Email | < 100ms |
| RoleChangeAudit | role.changed | Audit log | < 100ms |
| DeactivationCleanup | user.deactivated | Multi-step cleanup | < 30s |

---

## 6. Tenant Reflexes

### 6.1 Overview

Tenant reflexes manage multi-tenant lifecycle events per TEN-002. These reflexes handle tenant suspension, quota enforcement, and termination procedures.

**Namespace:** `tenant.*`
**Implementation:** TEN-002 §6

### 6.2 Reflex Definitions

#### 6.2.1 SuspensionNotificationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TEN-001 |
| **Name** | SuspensionNotificationReflex |
| **Trigger Event** | `tenant.suspended` |
| **Frequency** | Immediate |
| **Description** | Notifies stakeholders of tenant suspension |

**Actions:**
1. Send suspension notice to tenant admins
2. Notify platform operations team
3. Create suspension audit record
4. Publish `tenant.notification.suspension_sent` event

#### 6.2.2 QuotaWarningReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TEN-002 |
| **Name** | QuotaWarningReflex |
| **Trigger Event** | `tenant.quota.threshold_reached` |
| **Frequency** | Immediate |
| **Description** | Warns tenants approaching quota limits |

**Condition (JSONLogic):**
```json
{
  "or": [
    {">=": [{"var": "storage_percent"}, 80]},
    {">=": [{"var": "user_percent"}, 90]},
    {">=": [{"var": "api_calls_percent"}, 75]}
  ]
}
```

**Actions:**
1. Determine quota type exceeded
2. Send appropriate warning email
3. Log quota warning event
4. Schedule follow-up if threshold increases

#### 6.2.3 TerminationBackupReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TEN-003 |
| **Name** | TerminationBackupReflex |
| **Trigger Event** | `tenant.termination.scheduled` |
| **Frequency** | Immediate |
| **Description** | Initiates backup before tenant termination |

**Actions:**
1. Create full tenant data export
2. Generate audit trail archive
3. Store in secure retention bucket
4. Publish `tenant.backup.completed` event
5. Schedule final deletion per retention policy

### 6.3 Tenant Reflex Summary

| Reflex | Trigger | Action | Response Time |
|--------|---------|--------|---------------|
| SuspensionNotification | tenant.suspended | Notifications | < 5s |
| QuotaWarning | quota.threshold_reached | Warning email | < 100ms |
| TerminationBackup | termination.scheduled | Full backup | < 5min |

---

## 7. Binder Reflexes

### 7.1 Overview

Binder reflexes automate document lifecycle management per BIND-002. These are **temporal reflexes** that operate on scheduled intervals to ensure document compliance.

**Namespace:** `binder.*`
**Implementation:** BIND-002 §6

### 7.2 Reflex Definitions

#### 7.2.1 DocumentReviewReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-BIND-001 |
| **Name** | DocumentReviewReflex |
| **Trigger Event** | `binder.document.review_due` |
| **Behavior** | delay |
| **Default Period** | 365 days |
| **Description** | Schedules periodic document review reminders |

**Scheduling:**
```python
# Per REF-002 temporal patterns
schedule_review(
    document_id=doc.id,
    review_date=doc.effective_date + timedelta(days=365),
    event="binder.review.due",
    recurrence="yearly"
)
```

**Actions:**
1. Calculate next review date from effective date
2. Create DelayedExecution record
3. Publish `binder.review.due` when triggered
4. Escalate to `binder.review.overdue` if not actioned

#### 7.2.2 TrainingExpirationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-BIND-002 |
| **Name** | TrainingExpirationReflex |
| **Trigger Event** | `binder.training.expiring_soon` |
| **Behavior** | anticipation |
| **Warning Days** | [30, 14, 7, 1] |
| **Description** | Sends training expiration warnings |

**Scheduling:**
```python
# Multi-stage anticipation warnings
for days in [30, 14, 7, 1]:
    schedule_warning(
        training_id=record.id,
        warn_date=record.expiration_date - timedelta(days=days),
        event="binder.training.expiring_soon",
        context={"days_remaining": days}
    )
```

**Actions:**
1. Schedule warnings at 30, 14, 7, 1 days before expiration
2. Send escalating urgency notifications
3. Update training status to expired when date passes
4. Publish `binder.training.expired` event

#### 7.2.3 DocumentSupersessionReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-BIND-003 |
| **Name** | DocumentSupersessionReflex |
| **Trigger Event** | `binder.document.auto_archive` |
| **Behavior** | delay |
| **Retention Days** | 90 |
| **Description** | Auto-archives superseded documents after retention |

**Scheduling:**
```python
# Archive superseded documents after retention period
when_superseded(
    old_document_id=old_doc.id,
    archive_date=supersession_date + timedelta(days=90),
    event="binder.document.auto_archive"
)
```

**Actions:**
1. Wait 90 days after document supersession
2. Verify no active references to old version
3. Update status to archived
4. Publish `binder.document.archived` event

### 7.3 Binder Reflex Summary

| Reflex | Behavior | Period | Trigger |
|--------|----------|--------|---------|
| DocumentReview | delay | 365 days | review_due |
| TrainingExpiration | anticipation | [30,14,7,1] days | expiring_soon |
| DocumentSupersession | delay | 90 days | auto_archive |

---

## 7A. Training Reflexes (TRAIN-001)

### 7A.1 Overview

Training reflexes implement automated training assignment, notification, recertification scheduling, and compliance escalation per TRAIN-001. These reflexes ensure training certifications are maintained and expired training is properly escalated.

**Namespace:** `training.*`
**Implementation:** TRAIN-001 §9
**Standard Reference:** TRAIN-001

### 7A.2 Reflex Definitions

#### 7A.2.1 TrainingAssignedNotificationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TRAIN-001 |
| **Name** | TrainingAssignedNotificationReflex |
| **Trigger Event** | `workflow.training.assignment.assigned` |
| **Behavior** | event |
| **Description** | Notifies user of new training assignment |

**Actions:**
1. Send email notification to assigned user
2. Create in-app notification
3. Emit CTG edge linking notification to assignment
4. Log assignment in audit trail

#### 7A.2.2 TrainingRecertificationAssignmentReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TRAIN-002 |
| **Name** | TrainingRecertificationAssignmentReflex |
| **Trigger Event** | `workflow.training.recertification.due` |
| **Behavior** | event |
| **Primitive** | AssignTrainingPrimitive |
| **Description** | Auto-assigns training when recertification is due |

**Actions:**
1. Create new TrainingAssignment with source='recertification'
2. Emit `workflow.training.assignment.assigned` event
3. Link to original certification via correlation_id
4. Update certification status

#### 7A.2.3 ScheduleRecertificationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TRAIN-003 |
| **Name** | ScheduleRecertificationReflex |
| **Trigger Event** | `compliance.training.certification.created` |
| **Behavior** | temporal (anticipation) |
| **Warning Days** | [30, 14, 7, 1] |
| **Description** | Schedules recertification check in Tempora |

**Scheduling:**
```python
# Multi-stage anticipation warnings via Tempora
if certification.expires_at:
    for days in [30, 14, 7, 1]:
        schedule_warning(
            certification_id=certification.id,
            warn_date=certification.expires_at - timedelta(days=days),
            event="workflow.training.recertification.warning",
            context={"days_remaining": days}
        )
```

**Actions:**
1. Calculate expiration date from certification
2. Schedule warnings at 30, 14, 7, 1 days before expiry
3. Create Tempora task for recertification check
4. Publish `workflow.training.recertification.scheduled` event

#### 7A.2.4 ExpiredTrainingEscalationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TRAIN-004 |
| **Name** | ExpiredTrainingEscalationReflex |
| **Trigger Event** | `compliance.training.certification.expired` |
| **Behavior** | event |
| **Reference** | QMS-TRN-002 |
| **Description** | Escalates expired training certifications |

**Actions:**
1. Create compliance issue task
2. Notify training manager and supervisor
3. Update user's compliance status
4. Emit escalation event for audit trail

#### 7A.2.5 RecertificationWarningNotificationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TRAIN-005 |
| **Name** | RecertificationWarningNotificationReflex |
| **Trigger Event** | `workflow.training.recertification.warning` |
| **Behavior** | event |
| **Description** | Notifies user of upcoming certification expiry |

**Urgency Mapping:**
| Days Remaining | Urgency |
|----------------|---------|
| 30 | low |
| 14 | normal |
| 7 | high |
| 1 | urgent |

**Actions:**
1. Determine urgency based on days remaining
2. Send notification with appropriate urgency level
3. Include link to training module for recertification
4. Log warning in audit trail

#### 7A.2.6 DocumentRevisionTrainingCheckReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-TRAIN-006 |
| **Name** | DocumentRevisionTrainingCheckReflex |
| **Trigger Event** | `compliance.binder.document.approved` |
| **Behavior** | event |
| **Reference** | QMS-TRN-001 |
| **Description** | Checks if document revision requires retraining |

**Actions:**
1. Query TrainingModules linked to document
2. Assess revision significance
3. If significant, identify affected certifications
4. Optionally auto-assign recertification training

### 7A.3 Training Reflex Summary

| Reflex | Behavior | Trigger | Description |
|--------|----------|---------|-------------|
| TrainingAssignedNotification | event | assignment.assigned | Notify user of assignment |
| TrainingRecertificationAssignment | event | recertification.due | Auto-assign recertification |
| ScheduleRecertification | anticipation | certification.created | Schedule recert warnings |
| ExpiredTrainingEscalation | event | certification.expired | Escalate expired training |
| RecertificationWarningNotification | event | recertification.warning | Warn of expiry |
| DocumentRevisionTrainingCheck | event | document.approved | Check retraining needs |

---

## 8. Forms Reflexes

### 8.1 Overview

Forms reflexes automate form lifecycle management per FORM-002. These temporal reflexes ensure draft cleanup, schema reviews, and approval reminders.

**Namespace:** `forms.*`
**Implementation:** FORM-002 §6

### 8.2 Reflex Definitions

#### 8.2.1 DraftCleanupReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-FORM-001 |
| **Name** | DraftCleanupReflex |
| **Trigger Event** | `forms.draft.stale` |
| **Behavior** | decay |
| **Stale Threshold** | 30 days |
| **Description** | Cleans up abandoned form drafts |

**Scheduling:**
```python
# Daily batch check for stale drafts
@daily_schedule("02:00")
def check_stale_drafts():
    stale_drafts = FormDraft.objects.filter(
        updated_at__lt=now() - timedelta(days=30),
        status="draft"
    )
    for draft in stale_drafts:
        publish("forms.draft.stale", {"draft_id": draft.id})
```

**Actions:**
1. Identify drafts not modified in 30+ days
2. Send warning to draft owner
3. Archive draft after additional 7 days
4. Publish `forms.draft.archived` event

#### 8.2.2 SchemaReviewReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-FORM-002 |
| **Name** | SchemaReviewReflex |
| **Trigger Event** | `forms.schema.review_due` |
| **Behavior** | delay |
| **Review Period** | 365 days |
| **Description** | Schedules annual schema reviews |

**Scheduling:**
```python
# Annual schema review reminder
schedule_review(
    schema_id=schema.id,
    review_date=schema.approved_at + timedelta(days=365),
    event="forms.schema.review_due"
)
```

**Actions:**
1. Calculate next review from approval date
2. Create DelayedExecution record
3. Notify schema owner when due
4. Escalate if not reviewed within 30 days

#### 8.2.3 ApprovalReminderReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-FORM-003 |
| **Name** | ApprovalReminderReflex |
| **Trigger Event** | `forms.approval.reminder` |
| **Behavior** | anticipation |
| **Reminder Days** | [3, 1] |
| **Description** | Reminds approvers of pending forms |

**Scheduling:**
```python
# Reminder before approval deadline
for days in [3, 1]:
    schedule_reminder(
        submission_id=submission.id,
        remind_date=submission.deadline - timedelta(days=days),
        event="forms.approval.reminder"
    )
```

**Actions:**
1. Schedule reminders at 3 and 1 days before deadline
2. Send notification to assigned approvers
3. Include pending item count
4. Escalate to manager if deadline passes

#### 8.2.4 FormScheduleExecutorReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-FORM-004 |
| **Name** | FormScheduleExecutorReflex |
| **Trigger Event** | Temporal (cron) |
| **Behavior** | anticipation |
| **Schedule** | 0 6 * * * (daily at 6 AM) |
| **Description** | Executes due form schedules, creating assignments |

**Scheduling:**
```python
# Daily schedule executor
@cron_schedule("0 6 * * *")
def execute_due_schedules():
    due_schedules = FormSchedule.objects.filter(
        is_active=True,
        next_run_at__lte=now()
    )
    for schedule in due_schedules:
        try:
            assignments = schedule.execute()
            publish("forms.schedule.executed", {
                "schedule_id": schedule.id,
                "assignment_count": len(assignments)
            })
        except Exception as e:
            log_error(f"Schedule {schedule.id} failed: {e}")
```

**Actions:**
1. Query active schedules where next_run_at ≤ now
2. Resolve assignees based on configuration (user, role, rotation, dynamic)
3. Create FormAssignment records with appropriate due dates
4. Update schedule.last_run_at and calculate schedule.next_run_at
5. Publish `forms.schedule.executed` event per schedule

#### 8.2.5 FormOverdueCheckReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-FORM-005 |
| **Name** | FormOverdueCheckReflex |
| **Trigger Event** | Temporal (cron) |
| **Behavior** | decay |
| **Schedule** | 0 * * * * (hourly) |
| **Description** | Marks overdue assignments and triggers escalation |

**Scheduling:**
```python
# Hourly overdue check
@cron_schedule("0 * * * *")
def check_overdue_assignments():
    overdue = FormAssignment.objects.filter(
        status__in=["assigned", "accepted", "in_progress"],
        due_date__lt=now()
    )
    for assignment in overdue:
        assignment.status = "overdue"
        assignment.save()
        publish("forms.assignment.overdue", {
            "assignment_id": assignment.id,
            "assigned_to_id": assignment.assigned_to_id,
            "due_date": assignment.due_date,
            "days_overdue": (now() - assignment.due_date).days
        })
```

**Actions:**
1. Query assignments past due date not yet marked overdue
2. Transition status to "overdue"
3. Publish `forms.assignment.overdue` event
4. Trigger notification to assignee and manager
5. Escalate if overdue by configured threshold

#### 8.2.6 FormAssignmentReminderReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-FORM-006 |
| **Name** | FormAssignmentReminderReflex |
| **Trigger Event** | Temporal (cron) |
| **Behavior** | anticipation |
| **Schedule** | 0 8 * * * (daily at 8 AM) |
| **Reminder Days** | [7, 3, 1] |
| **Description** | Sends due date reminders to assignees |

**Scheduling:**
```python
# Daily reminder check
@cron_schedule("0 8 * * *")
def send_assignment_reminders():
    for days_ahead in [7, 3, 1]:
        target_date = now() + timedelta(days=days_ahead)
        upcoming = FormAssignment.objects.filter(
            status__in=["assigned", "accepted", "in_progress"],
            due_date__date=target_date.date()
        )
        for assignment in upcoming:
            publish("forms.assignment.reminder", {
                "assignment_id": assignment.id,
                "assigned_to_id": assignment.assigned_to_id,
                "due_date": assignment.due_date,
                "days_until_due": days_ahead
            })
```

**Actions:**
1. Query assignments due in 7, 3, or 1 days
2. Publish `forms.assignment.reminder` event
3. Send notification to assignee
4. Include link to form and remaining time

### 8.3 Forms Reflex Summary

| Reflex | Behavior | Period | Trigger |
|--------|----------|--------|---------|
| DraftCleanup | decay | 30 days stale | draft.stale |
| SchemaReview | delay | 365 days | schema.review_due |
| ApprovalReminder | anticipation | [3, 1] days | approval.reminder |
| FormScheduleExecutor | anticipation | Daily 6 AM | cron |
| FormOverdueCheck | decay | Hourly | cron |
| FormAssignmentReminder | anticipation | Daily 8 AM | cron |

---

## 9. Governance Reflexes

### 9.1 Overview

Governance reflexes provide Bayesian judgment and compliance enforcement per GOV-002. These reflexes use confidence-based evaluation to make autonomous decisions.

**Namespace:** `governance.*`
**Implementation:** GOV-002 §6

### 9.2 Governance Patterns

#### 9.2.1 GovernanceRule Pattern

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-GOV-001 |
| **Pattern** | GovernanceRule |
| **Model** | core_governancerule |
| **Description** | Bayesian confidence-based judgment |

**Judgment Outcomes:**
| Outcome | Confidence | Action |
|---------|------------|--------|
| ALLOW | ≥ 0.8 | Permit action automatically |
| BLOCK | < 0.2 | Deny action automatically |
| ESCALATE | 0.2-0.8 | Require human review |

**Rule Structure:**
```python
class GovernanceRule:
    rule_id: str
    name: str
    description: str
    trigger_events: list[str]
    condition: dict  # JSONLogic
    confidence_threshold: float
    outcome_allow: str  # Action if allowed
    outcome_block: str  # Action if blocked
    outcome_escalate: str  # Action if escalated
    escalation_queue: str
    is_active: bool
```

#### 9.2.2 NeuralLink Pattern

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-GOV-002 |
| **Pattern** | NeuralLink |
| **Model** | core_neurallink |
| **Description** | Trigger-response event synapses |

**Link Structure:**
```python
class NeuralLink:
    link_id: str
    name: str
    trigger_event: str
    response_event: str
    weight: float  # Priority 0.0-1.0
    condition: dict  # Optional JSONLogic filter
    transform: dict  # Payload transformation
    is_active: bool
```

**Execution:**
```
trigger_event → [condition check] → [transform payload] → response_event
```

#### 9.2.3 ReflexBundle Pattern

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-GOV-003 |
| **Pattern** | ReflexBundle |
| **Model** | core_reflexbundle |
| **Description** | Plug-and-play compliance packages |

**Available Bundles:**

| Bundle | Description | Reflex Count |
|--------|-------------|--------------|
| ISO-9001 | Quality management reflexes | 12 |
| ISO-27001 | Information security reflexes | 8 |
| GMP | Good manufacturing practice | 15 |
| OSHA | Occupational safety reflexes | 6 |
| HIPAA | Healthcare privacy reflexes | 10 |

**Bundle Activation:**
```python
# Activate compliance bundle for tenant
activate_bundle(
    tenant_id=tenant.id,
    bundle_name="ISO-9001",
    effective_date=now()
)
```

### 9.3 Approval Workflow Reflexes

Per GOV-001 §5.2 and GOV-002 §6, approval workflow reflexes manage multi-level approval chains:

| Reflex | Category | Trigger | Priority | SLO |
|--------|----------|---------|----------|-----|
| governance.approval.route | Event | governance.approval.required | HIGH | 50ms |
| governance.approval.chain_advance | Event | governance.approval.signed | NORMAL | 100ms |
| governance.approval.complete | Event | governance.approval.approved | HIGH | 50ms |
| governance.approval.timeout | Temporal | Hourly check | ELEVATED | 200ms |
| governance.approval.reminder | Temporal | Daily 8 AM | NORMAL | 500ms |

#### 9.3.1 Approval Routing Reflex

```yaml
# standards/reflexes/governance/approval_route.yaml
reflex:
  name: governance.approval.route
  id: RCONF-GOV-101
  category: event_driven
  module: syn.synara.reflexes

  trigger:
    event: governance.approval.required
    condition: null  # Always trigger

  action:
    handler: syn.synara.reflexes.route_approval_request
    params:
      request_id: "{payload.approval_request_id}"
      escalation_config_id: "{payload.escalation_config_id}"

  config:
    enabled: true
    priority: HIGH
    emit_event: governance.approval.pending
    slo_ms: 50
    audit: true
    compliance: ["21 CFR Part 11 §11.10(e)"]
```

#### 9.3.2 Approval Chain Advance Reflex

```yaml
# standards/reflexes/governance/approval_chain_advance.yaml
reflex:
  name: governance.approval.chain_advance
  id: RCONF-GOV-102
  category: event_driven
  module: syn.synara.reflexes

  trigger:
    event: governance.approval.signed
    condition: |
      { "and": [
        {"var": "payload.signature_valid"},
        {"!=": [{"var": "payload.next_step"}, null]}
      ]}

  action:
    handler: syn.synara.reflexes.advance_approval_chain
    params:
      request_id: "{payload.approval_request_id}"
      current_step: "{payload.step_index}"

  config:
    enabled: true
    priority: NORMAL
    emit_event: governance.approval.pending
    emit_event_complete: governance.approval.approved
    slo_ms: 100
    audit: true
```

#### 9.3.3 Approval Timeout Reflex

```yaml
# standards/reflexes/governance/approval_timeout.yaml
reflex:
  name: governance.approval.timeout
  id: RCONF-GOV-103
  category: temporal
  module: syn.synara.reflexes

  schedule:
    cron: "0 * * * *"  # Every hour
    description: "Check for expired approval requests"

  action:
    handler: syn.synara.reflexes.check_approval_timeouts
    params: {}

  config:
    enabled: true
    priority: ELEVATED
    emit_event: governance.approval.expired
    slo_ms: 200
    audit: true
    timeout_actions:
      - BLOCK: "Deny request automatically"
      - ESCALATE_UP: "Escalate to next level"
      - NOTIFY: "Send reminder and extend deadline"
```

### 9.4 Escalation Reflexes

Per GOV-001 §5.3 and GOV-002 §6, escalation reflexes handle ESCALATE judgments:

| Reflex | Category | Trigger | Priority | SLO |
|--------|----------|---------|----------|-----|
| governance.escalation.route | Event | governance.escalation.triggered | HIGH | 50ms |
| governance.escalation.timeout | Temporal | Every 15 min | HIGH | 100ms |
| governance.escalation.resolve | Event | governance.escalation.resolved | NORMAL | 100ms |

#### 9.4.1 Escalation Routing Reflex

```yaml
# standards/reflexes/governance/escalation_route.yaml
reflex:
  name: governance.escalation.route
  id: RCONF-GOV-201
  category: event_driven
  module: syn.synara.reflexes

  trigger:
    event: governance.escalation.triggered
    condition: null  # Always trigger on ESCALATE

  action:
    handler: syn.synara.reflexes.route_escalation
    params:
      rule_id: "{payload.rule_id}"
      context: "{payload.context}"
      escalation_queue: "{payload.escalation_queue}"

  config:
    enabled: true
    priority: HIGH
    emit_event: governance.approval.required
    slo_ms: 50
    audit: true
    compliance: ["21 CFR Part 11 §11.10(d)"]
```

#### 9.4.2 Escalation Timeout Reflex

```yaml
# standards/reflexes/governance/escalation_timeout.yaml
reflex:
  name: governance.escalation.timeout
  id: RCONF-GOV-202
  category: temporal
  module: syn.synara.reflexes

  schedule:
    cron: "*/15 * * * *"  # Every 15 minutes
    description: "Check for stale escalations"

  action:
    handler: syn.synara.reflexes.check_escalation_timeouts
    params:
      timeout_hours: 24

  config:
    enabled: true
    priority: HIGH
    emit_event: governance.escalation.escalated_up
    slo_ms: 100
    audit: true
```

### 9.5 Judgment Logging Reflexes

Per GOV-002 §6.3 and AUD-001 §5, judgment reflexes maintain immutable audit trails:

| Reflex | Category | Trigger | Priority | SLO |
|--------|----------|---------|----------|-----|
| governance.judgment.log | Event | governance.judgment.rendered | NORMAL | 20ms |
| governance.judgment.aggregate | Event | governance.judgment.rendered | LOW | 100ms |

#### 9.5.1 Judgment Logging Reflex

```yaml
# standards/reflexes/governance/judgment_log.yaml
reflex:
  name: governance.judgment.log
  id: RCONF-GOV-301
  category: event_driven
  module: syn.synara.reflexes

  trigger:
    event: governance.judgment.rendered
    condition: null  # Always log

  action:
    handler: syn.synara.reflexes.log_governance_judgment
    params:
      rule_id: "{payload.rule_id}"
      judgment: "{payload.judgment}"
      confidence_score: "{payload.confidence_score}"
      context: "{payload.context}"

  config:
    enabled: true
    priority: NORMAL
    emit_event: governance.judgment.logged
    slo_ms: 20
    audit: true
    immutable: true
    compliance: ["21 CFR Part 11 §11.10(e)", "AUD-001 §5.1"]
```

### 9.6 Policy Decision Reflexes

Per POL-001 §4 and POL-002 §3, policy reflexes evaluate cognitive policies with DAG execution:

| Reflex | Category | Trigger | Priority | SLO |
|--------|----------|---------|----------|-----|
| policy.evaluate | Event | policy.evaluation.requested | HIGH | 100ms |
| policy.aggregate | Event | policy.decision.evaluated | NORMAL | 50ms |
| policy.confidence.propagate | Event | policy.decision.aggregated | LOW | 30ms |

#### 9.6.1 Policy Evaluation Reflex

```yaml
# standards/reflexes/governance/policy_evaluate.yaml
reflex:
  name: policy.evaluate
  id: RCONF-POL-101
  category: event_driven
  module: syn.synara.reflexes

  trigger:
    event: policy.evaluation.requested
    condition: |
      { "and": [
        {"var": "payload.policy_id"},
        {"var": "payload.input_data"}
      ]}

  action:
    handler: syn.synara.reflexes.evaluate_cognitive_policy
    params:
      policy_id: "{payload.policy_id}"
      input_data: "{payload.input_data}"
      correlation_id: "{payload.correlation_id}"

  config:
    enabled: true
    priority: HIGH
    emit_event: policy.decision.evaluated
    slo_ms: 100
    audit: true
    languages: [rego, python, cel]
```

#### 9.6.2 Policy Aggregation Reflex

```yaml
# standards/reflexes/governance/policy_aggregate.yaml
reflex:
  name: policy.aggregate
  id: RCONF-POL-102
  category: event_driven
  module: syn.synara.reflexes

  trigger:
    event: policy.decision.evaluated
    condition: |
      { "!=": [{"var": "payload.parent_policy_id"}, null] }

  action:
    handler: syn.synara.reflexes.aggregate_policy_decisions
    params:
      parent_policy_id: "{payload.parent_policy_id}"
      child_decision_id: "{payload.decision_id}"

  config:
    enabled: true
    priority: NORMAL
    emit_event: policy.decision.aggregated
    slo_ms: 50
    audit: true
    aggregation_rules:
      - deny_wins: "Any DENY result propagates to parent"
      - confidence_min: "Minimum confidence propagates"
```

### 9.7 Governance Reflex Summary

| Reflex ID | Name | Category | Trigger | SLO |
|-----------|------|----------|---------|-----|
| RCONF-GOV-101 | governance.approval.route | Event | governance.approval.required | 50ms |
| RCONF-GOV-102 | governance.approval.chain_advance | Event | governance.approval.signed | 100ms |
| RCONF-GOV-103 | governance.approval.timeout | Temporal | Hourly | 200ms |
| RCONF-GOV-201 | governance.escalation.route | Event | governance.escalation.triggered | 50ms |
| RCONF-GOV-202 | governance.escalation.timeout | Temporal | 15 min | 100ms |
| RCONF-GOV-301 | governance.judgment.log | Event | governance.judgment.rendered | 20ms |
| RCONF-POL-101 | policy.evaluate | Event | policy.evaluation.requested | 100ms |
| RCONF-POL-102 | policy.aggregate | Event | policy.decision.evaluated | 50ms |

**Total Governance Reflexes:** 8 (5 event-driven, 3 temporal patterns)

### 9.8 Governance Pattern Summary

| Pattern | Purpose | Key Feature |
|---------|---------|-------------|
| GovernanceRule | Bayesian judgment | ALLOW/BLOCK/ESCALATE |
| NeuralLink | Event synapses | Weighted trigger→response |
| ReflexBundle | Compliance packages | Plug-and-play activation |

---

## 10. Cognition Reflexes (The "Reflex of Reflexes")

### 10.1 Cognition Reflex Architecture

Per COG-001 §8 and COG-002 §4, the Cognition Engine serves as the **meta-orchestration layer** - the "reflex of reflexes" that coordinates multi-step reasoning workflows. Each cognition reflex triggers downstream reflexes, creating reflex cascades for RCA and FMEA workflows.

**Namespace:** `cognition.*`
**Implementation:** COG-001 §8, COG-002 §6
**Module:** `syn.cognition.reflexes`

| Reflex Package | Purpose | Reflex Count |
|----------------|---------|--------------|
| COG-RCA | Root Cause Analysis workflow | 3 |
| COG-FMEA | Failure Mode Analysis | 2 |
| COG-CONF | Bayesian confidence updates | 2 |
| COG-ENGINE | Engine lifecycle management | 2 |
| **Total** | | **9** |

### 10.2 RCA Workflow Reflexes

Per COG-001 §8.1, RCA reflexes implement the root cause analysis cascade:

```yaml
# standards/reflexes/cognition/rca_workflow.yaml
reflex_package: COG-RCA
module: syn.cognition.reflexes
description: "Root Cause Analysis workflow cascade"

reflexes:
  - id: COG-RCA-001
    name: cognition.rca.create_session
    category: event_driven
    description: "Create RCA session on analysis request"

    trigger:
      event: analysis.rca.requested
      condition: null  # Always trigger

    action:
      handler: syn.cognition.reflexes.create_session
      params:
        session_type: RCA
        initiated_by: "{payload.assigned_to}"
        linked_entity_id: "{payload.ncr_id}"
        linked_entity_type: "ncr"
        tenant_id: "{payload.tenant_id}"

    config:
      enabled: true
      priority: HIGH
      emit_event: cognition.session.started
      slo_ms: 100
      confidence: 0.95
      audit: true
      compliance: ["COG-001 §4", "REF-001 §3"]

  - id: COG-RCA-002
    name: cognition.rca.import_ctg
    category: event_driven
    description: "Auto-import CTG events into session graph"

    trigger:
      event: cognition.session.started
      condition: |
        { "==": [{"var": "payload.session_type"}, "RCA"] }

    action:
      handler: syn.cognition.reflexes.import_ctg_events
      params:
        session_id: "{payload.session_id}"
        correlation_ids: "{payload.related_correlation_ids}"

    config:
      enabled: true
      priority: NORMAL
      emit_event: cognition.graph.initialized
      slo_ms: 500
      confidence: 0.90
      audit: true
      compliance: ["SYS-100 §8.2", "CTG-001"]

  - id: COG-RCA-003
    name: cognition.rca.detect_root_cause
    category: event_driven
    description: "Detect root cause when high-confidence cause node added"

    trigger:
      event: cognition.node.added
      condition: |
        { "and": [
          {"==": [{"var": "payload.node_type"}, "cause"]},
          {">=": [{"var": "payload.confidence"}, 0.85]},
          {">": [{"var": "session.evidence_count"}, 2]}
        ]}

    action:
      handler: syn.cognition.reflexes.validate_root_cause
      params:
        session_id: "{payload.session_id}"
        node_id: "{payload.node_id}"

    config:
      enabled: true
      priority: HIGH
      emit_event: cognition.root_cause.identified
      slo_ms: 200
      confidence: 0.88
      audit: true
      compliance: ["ISO 9001:2015 §8.5.2"]
```

### 10.3 FMEA Workflow Reflexes

Per COG-001 §8.3, FMEA reflexes detect high-severity failure modes:

```yaml
# standards/reflexes/cognition/fmea_workflow.yaml
reflex_package: COG-FMEA
module: syn.cognition.reflexes
description: "Failure Mode and Effects Analysis cascade"

reflexes:
  - id: COG-FMEA-001
    name: cognition.fmea.create_session
    category: event_driven
    description: "Create FMEA session on risk analysis request"

    trigger:
      event: risk.fmea.requested
      condition: null

    action:
      handler: syn.cognition.reflexes.create_session
      params:
        session_type: FMEA
        initiated_by: "{payload.assigned_to}"
        linked_entity_id: "{payload.process_id}"
        linked_entity_type: "process"
        tenant_id: "{payload.tenant_id}"

    config:
      enabled: true
      priority: HIGH
      emit_event: cognition.session.started
      slo_ms: 100
      confidence: 0.93
      audit: true

  - id: COG-FMEA-002
    name: cognition.fmea.escalate_high_severity
    category: event_driven
    description: "Escalate high-severity failure modes"

    trigger:
      event: cognition.node.added
      condition: |
        { "and": [
          {"==": [{"var": "payload.node_type"}, "hypothesis"]},
          {"==": [{"var": "session.session_type"}, "FMEA"]},
          {">=": [{"var": "payload.content.severity"}, 8]},
          {">=": [{"var": "payload.content.likelihood"}, 0.3]}
        ]}

    action:
      handler: syn.cognition.reflexes.escalate_failure_mode
      params:
        session_id: "{payload.session_id}"
        hypothesis_id: "{payload.node_id}"

    config:
      enabled: true
      priority: CRITICAL
      emit_event: cognition.failure_mode.escalated
      slo_ms: 50
      confidence: 0.87
      audit: true
```

### 10.4 Confidence Update Reflexes

Per COG-001 §6 and SBL-001 §6.8, confidence reflexes implement Bayesian learning:

```yaml
# standards/reflexes/cognition/confidence_updates.yaml
reflex_package: COG-CONF
module: syn.cognition.reflexes
description: "Bayesian confidence propagation"

reflexes:
  - id: COG-CONF-001
    name: cognition.confidence.update_on_evidence
    category: event_driven
    description: "Bayesian EMA update when evidence attached"

    trigger:
      event: cognition.evidence.attached
      condition: null  # Always update on evidence

    action:
      handler: syn.cognition.reflexes.update_confidence
      params:
        session_id: "{payload.session_id}"
        node_id: "{payload.attached_to_node}"
        new_evidence:
          reliability: "{payload.reliability_score}"
          direction: "{payload.support_direction}"

    config:
      enabled: true
      priority: NORMAL
      emit_event: cognition.confidence.updated
      slo_ms: 20
      confidence: 0.98
      formula: "new = (1-α)×old + α×evidence_reliability, α=0.1"
      compliance: ["SBL-001 §6.8"]

  - id: COG-CONF-002
    name: cognition.hypothesis.collapse_at_threshold
    category: event_driven
    description: "Collapse hypotheses when confidence exceeds threshold"

    trigger:
      event: cognition.confidence.updated
      condition: |
        { "and": [
          {"==": [{"var": "node.node_type"}, "hypothesis"]},
          {">=": [{"var": "payload.confidence_after"}, 0.85]},
          {"==": [{"var": "node.status"}, "active"]}
        ]}

    action:
      handler: syn.cognition.reflexes.collapse_hypotheses
      params:
        session_id: "{payload.session_id}"
        winning_hypothesis_id: "{payload.node_id}"
        confidence_threshold: 0.85

    config:
      enabled: true
      priority: HIGH
      emit_event: cognition.hypotheses.collapsed
      slo_ms: 100
      confidence: 0.92
      audit: true
```

### 10.5 Engine Lifecycle Reflexes

Per COG-002 §5, engine lifecycle reflexes manage state transitions:

```yaml
# standards/reflexes/cognition/engine_lifecycle.yaml
reflex_package: COG-ENGINE
module: syn.cognition.reflexes
description: "Engine state machine management"

reflexes:
  - id: COG-ENGINE-001
    name: cognition.engine.detect_bias
    category: temporal
    description: "Periodic metacognitive bias detection"

    schedule:
      cron: "*/30 * * * *"  # Every 30 minutes
      description: "Check active sessions for cognitive biases"

    action:
      handler: syn.cognition.reflexes.detect_bias_all_sessions
      params: {}

    config:
      enabled: true
      priority: LOW
      emit_event: cognition.bias.detected
      slo_ms: 1000
      bias_checks:
        - confirmation_bias
        - anchoring_bias
        - availability_bias
        - recency_bias
      compliance: ["COG-001 §6.3 (Metacognitive)"]

  - id: COG-ENGINE-002
    name: cognition.engine.session_timeout
    category: temporal
    description: "Expire stale sessions"

    schedule:
      cron: "0 * * * *"  # Every hour
      description: "Check for sessions exceeding timeout"

    action:
      handler: syn.cognition.reflexes.check_session_timeouts
      params:
        timeout_hours: 168  # 7 days default

    config:
      enabled: true
      priority: NORMAL
      emit_event: cognition.session.status_changed
      slo_ms: 500
      timeout_action: UNDER_REVIEW
```

### 10.6 Cognition Reflex Summary

| Reflex ID | Name | Category | Trigger | SLO | Confidence |
|-----------|------|----------|---------|-----|------------|
| COG-RCA-001 | cognition.rca.create_session | Event | analysis.rca.requested | 100ms | 0.95 |
| COG-RCA-002 | cognition.rca.import_ctg | Event | cognition.session.started | 500ms | 0.90 |
| COG-RCA-003 | cognition.rca.detect_root_cause | Event | cognition.node.added | 200ms | 0.88 |
| COG-FMEA-001 | cognition.fmea.create_session | Event | risk.fmea.requested | 100ms | 0.93 |
| COG-FMEA-002 | cognition.fmea.escalate_high_severity | Event | cognition.node.added | 50ms | 0.87 |
| COG-CONF-001 | cognition.confidence.update_on_evidence | Event | cognition.evidence.attached | 20ms | 0.98 |
| COG-CONF-002 | cognition.hypothesis.collapse_at_threshold | Event | cognition.confidence.updated | 100ms | 0.92 |
| COG-ENGINE-001 | cognition.engine.detect_bias | Temporal | Every 30 min | 1000ms | - |
| COG-ENGINE-002 | cognition.engine.session_timeout | Temporal | Hourly | 500ms | - |

**Total Cognition Reflexes:** 9 (7 event-driven, 2 temporal)

---

## 11. ERM Reflexes

### 11.1 ERM Reflex Overview

Per ERM-002 §5, ERM reflexes automate relationship health monitoring and lifecycle management:

| Reflex | Category | Trigger | Priority | SLO |
|--------|----------|---------|----------|-----|
| erm.health.recalculate | Event | erm.interaction.logged | NORMAL | 100ms |
| erm.health.threshold_alert | Event | erm.health.threshold_crossed | HIGH | 50ms |
| erm.no_contact.check | Temporal | Daily 8 AM | ELEVATED | 500ms |
| erm.review.reminder | Temporal | Daily 8 AM | ELEVATED | 200ms |
| erm.follow_up.task_create | Event | erm.interaction.follow_up_required | NORMAL | 100ms |

### 10.2 Health Recalculation Reflex

```yaml
# standards/reflexes/erm/health_recalculate.yaml
reflex:
  name: erm.health.recalculate
  category: event_driven
  module: syn.erm.reflexes

  trigger:
    event: erm.interaction.logged
    condition: |
      { "!==": [{"var": "payload.sentiment_code"}, null] }

  action:
    handler: syn.erm.reflexes.recalculate_health_score
    params:
      party_id: "{payload.party_id}"

  config:
    enabled: true
    priority: NORMAL
    emit_event: erm.health.recalculated
    slo_ms: 100
```

### 10.3 Health Threshold Alert Reflex

```yaml
# standards/reflexes/erm/health_threshold_alert.yaml
reflex:
  name: erm.health.threshold_alert
  category: event_driven
  module: syn.erm.reflexes

  trigger:
    event: erm.health.threshold_crossed
    condition: |
      {
        "and": [
          {"==": [{"var": "payload.direction"}, "declining"]},
          {"in": [{"var": "payload.threshold_name"}, ["critical", "at_risk"]]}
        ]
      }

  action:
    handler: syn.erm.reflexes.send_health_alert
    params:
      party_id: "{payload.party_id}"
      threshold_name: "{payload.threshold_name}"

  config:
    enabled: true
    priority: HIGH
    notification:
      channels: [email, in_app]
      recipients: [owner_domain_managers]
```

### 10.4 No Contact Check (Temporal Reflex)

```yaml
# standards/reflexes/erm/no_contact_check.yaml
reflex:
  name: erm.no_contact.check
  category: temporal
  behavior: anticipation

  schedule:
    cron: "0 8 * * *"
    timezone: "{tenant.timezone}"

  action:
    handler: syn.erm.reflexes.check_stale_relationships
    params:
      thresholds:
        strategic: 30
        key: 60
        standard: 90
        transactional: 180

  config:
    enabled: true
    priority: ELEVATED
    emit_event: erm.no_contact.warning
```

### 10.5 Follow-up Task Creation Reflex

```yaml
# standards/reflexes/erm/follow_up_task_create.yaml
reflex:
  name: erm.follow_up.task_create
  category: event_driven
  module: syn.erm.reflexes

  trigger:
    event: erm.interaction.follow_up_required
    condition: |
      { "!==": [{"var": "payload.next_action"}, ""] }

  action:
    handler: syn.erm.reflexes.create_follow_up_task
    params:
      interaction_id: "{payload.interaction_id}"
      party_id: "{payload.party_id}"
      description: "{payload.next_action}"
      due_date: "{payload.next_action_due}"

  config:
    enabled: true
    priority: NORMAL
    emit_event: task.created
```

**Reference:** ERM-002 §5 for complete reflex specifications

---

## 11. Task Reflexes

### 11.1 Task Lifecycle Reflexes

```yaml
# standards/reflexes/task/lifecycle.yaml
reflexes:
  - name: task.create
    module: syn.task
    type: event
    trigger: task.created
    description: "Create task with audit trail per TASK-001 §5"
    atomic: true
    idempotent: true

    actions:
      - create_task_log:
          action: "created"
          snapshot: "{after_state}"

    events_emitted:
      - task.created

  - name: task.update_status
    module: syn.task
    type: event
    trigger: task.status_changed
    description: "Update task status with blocking link validation per TASK-002 §18.3"
    atomic: true

    preconditions:
      - blocking_links_resolved: "No incomplete blocking dependencies"

    actions:
      - validate_blocking_links:
          query: "TaskLink.filter(source_task=task, link_type__is_blocking=True)"
          reject_if: "any(not link.target_task.status.is_terminal for link in links)"
      - update_status:
          task_id: "{payload.task_id}"
          new_status: "{payload.new_status}"
      - set_timestamps:
          started_at: "{if new_status == 'in_progress'}"
          completed_at: "{if status.is_terminal}"
      - create_task_log:
          action: "status_changed"
          before_snapshot: "{before_state}"
          after_snapshot: "{after_state}"

    events_emitted:
      - task.status_changed
      - task.completed  # if terminal
      - task.blocked  # if blocked

  - name: task.assign
    module: syn.task
    type: event
    trigger: task.assigned
    description: "Assign task to user per TASK-001 §5.2"
    atomic: true

    actions:
      - update_assignee:
          task_id: "{payload.task_id}"
          assignee_id: "{payload.assignee_id}"
      - create_task_log:
          action: "assigned"

    events_emitted:
      - task.assigned
```

### 11.2 Project Reflexes

```yaml
# standards/reflexes/task/project.yaml
reflexes:
  - name: project.create
    module: syn.task
    type: event
    trigger: project.created
    description: "Create project per TASK-001 §17"
    atomic: true
    idempotent: true

    actions:
      - create_project_log:
          action: "created"
          snapshot: "{after_state}"

    events_emitted:
      - project.created

  - name: project.update_status
    module: syn.task
    type: event
    trigger: project.status_changed
    description: "Update project status"
    atomic: true

    actions:
      - update_status:
          project_id: "{payload.project_id}"
          new_status: "{payload.new_status}"
      - set_completed_at:
          condition: "status.is_terminal"
      - create_project_log:
          action: "status_changed"

    events_emitted:
      - project.status_changed
      - project.completed  # if terminal
```

### 11.3 Task Linking Reflexes

```yaml
# standards/reflexes/task/linking.yaml
reflexes:
  - name: task.link_create
    module: syn.task
    type: event
    trigger: task.linked
    description: "Create task link per TASK-001 §18"
    atomic: true

    actions:
      - create_task_link:
          source_task: "{payload.source_task_id}"
          target_task: "{payload.target_task_id}"
          link_type: "{payload.link_type}"
      - propagate_correlation:
          condition: "link_type.is_hierarchical"
          action: "set target.parent_correlation_id = source.correlation_id"
      - create_task_log:
          action: "linked"
          for_tasks: [source_task, target_task]

    events_emitted:
      - task.linked

  - name: task.link_remove
    module: syn.task
    type: event
    trigger: task.unlinked
    description: "Remove task link"
    atomic: true

    actions:
      - delete_task_link:
          source_task: "{payload.source_task_id}"
          target_task: "{payload.target_task_id}"
          link_type: "{payload.link_type}"
      - create_task_log:
          action: "unlinked"

    events_emitted:
      - task.unlinked
```

### 11.4 Task Type Event Binding Reflexes

```yaml
# standards/reflexes/task/type_binding.yaml
reflexes:
  - name: task.emit_type_bound_events
    module: syn.task
    type: event
    trigger: [task.created, task.status_changed]
    description: "Emit bound events per TASK-001 §19"

    actions:
      - query_bindings:
          filter: "task_type={task.task_type}, trigger_phase={phase}, is_active=True"
      - for_each_binding:
          emit_event:
            event_type: "{binding.event_type}"
            payload:
              task_id: "{task.id}"
              correlation_id: "{task.correlation_id}"
              task_type: "{task.task_type.code}"
              event_source: "task_type_binding"
              additional: "{binding.payload_template}"

    config:
      enabled: true
      priority: LOW  # After primary events
```

### 11.5 Task Temporal Reflexes

```yaml
# standards/reflexes/task/temporal.yaml
reflexes:
  - name: task.overdue_check
    module: syn.task
    type: temporal
    schedule: "0 * * * *"  # Hourly
    description: "Check for overdue tasks per TASK-001 §6.3"
    behavior: anticipation

    query: |
      Task.objects.filter(
        due_date__lt=timezone.now(),
        status__is_terminal=False
      ).select_related('priority')

    actions:
      - for_each_task:
          emit_event:
            type: task.overdue.high_priority
            condition: "task.priority.weight >= 75"
            payload:
              task_id: "{task.id}"
              days_overdue: "{(now - task.due_date).days}"

  - name: project.completion_check
    module: syn.task
    type: temporal
    schedule: "0 0 * * *"  # Daily
    description: "Check for projects with all tasks complete"
    behavior: delay

    query: |
      Project.objects.filter(
        status__is_terminal=False
      ).annotate(
        incomplete_count=Count('tasks', filter=Q(tasks__status__is_terminal=False))
      ).filter(incomplete_count=0)

    actions:
      - for_each_project:
          emit_event:
            type: project.all_tasks_complete
            payload:
              project_id: "{project.id}"
              task_count: "{project.tasks.count()}"
```

**Reference:** TASK-001 §5-7 for reflex specifications, TASK-002 §6 for implementation details

---

## 12. SOP Reflexes

### 12.1 Overview

SOP Reflexes automate the hierarchical standards engine workflow, managing document approvals, status transitions, and binder integration.

| Reflex ID | Name | Type | Trigger |
|-----------|------|------|---------|
| RCONF-SOP-001 | ApprovalWorkflowReflex | Event | sop.document.submitted |
| RCONF-SOP-002 | DocumentStatusReflex | Event | sop.approval.approved, sop.approval.rejected |
| RCONF-SOP-003 | BinderIntegrationReflex | Event | sop.document.approved |
| RCONF-SOP-004 | ApprovalReminderReflex | Temporal | cron (daily) |

### 12.2 Event-Driven Reflexes

```yaml
reflexes:
  - name: approval_workflow
    id: RCONF-SOP-001
    module: syn.sop
    type: event
    trigger: sop.document.submitted
    description: "Create approval assignments for submitted document"
    behavior: delay

    actions:
      - fetch_document:
          model: sop.Document
          filter: "id={event.payload.document_id}"
          alias: document

      - fetch_approvers:
          service: sop.services.get_approvers_for_document
          args: ["{document}"]
          alias: approvers

      - for_each_approver:
          variable: stage
          enumerate: "{approvers}"
          actions:
            - create_approval:
                model: sop.DocumentApproval
                fields:
                  tenant_id: "{document.tenant_id}"
                  document: "{document}"
                  version_snapshot: "{document.current_version}"
                  stage: "{stage + 1}"
                  approver: "{approver}"
                  correlation_id: "{event.correlation_id}"

  - name: document_status_approved
    id: RCONF-SOP-002a
    module: syn.sop
    type: event
    trigger: sop.approval.approved
    description: "Check if all approvals complete, transition to approved"
    behavior: delay

    actions:
      - fetch_document:
          model: sop.Document
          filter: "id={event.payload.document_id}"
          alias: document

      - check_pending:
          query: |
            document.approvals.filter(
              version_snapshot=document.current_version,
              status='pending'
            ).exists()
          alias: has_pending

      - conditional:
          if: "not {has_pending}"
          then:
            - update_status:
                model: sop.Document
                filter: "id={document.id}"
                fields:
                  status: approved
            - emit_event:
                type: sop.document.approved
                payload:
                  document_id: "{document.id}"
                  version_id: "{document.current_version_id}"
                  approved_by: "{event.payload.approver_id}"

  - name: document_status_rejected
    id: RCONF-SOP-002b
    module: syn.sop
    type: event
    trigger: sop.approval.rejected
    description: "Transition document to rejected status"
    behavior: delay

    actions:
      - update_status:
          model: sop.Document
          filter: "id={event.payload.document_id}"
          fields:
            status: rejected
      - emit_event:
          type: sop.document.rejected
          payload:
            document_id: "{event.payload.document_id}"
            rejector_id: "{event.payload.approver_id}"
            reason: "{event.payload.reason}"

  - name: binder_integration
    id: RCONF-SOP-003
    module: syn.sop
    type: event
    trigger: sop.document.approved
    description: "Create binder entry for approved document"
    behavior: delay

    actions:
      - fetch_document:
          model: sop.Document
          filter: "id={event.payload.document_id}"
          select_related: [current_version, classification, owner]
          alias: document

      - create_binder_entry:
          model: binder.BinderDocument
          fields:
            tenant_id: "{document.tenant_id}"
            correlation_id: "{document.correlation_id}"
            parent_correlation_id: "{document.current_version.correlation_id}"
            title: "{document.title}"
            document_type: "sop"
            content_hash: "{document.current_version.content_hash}"
            effective_date: "{document.current_version.effective_from}"
            source_document_id: "{document.id}"
            source_version_id: "{document.current_version.id}"
            classification: "{document.classification}"
            owner: "{document.owner}"
```

### 12.3 Temporal Reflexes

```yaml
temporal_reflexes:
  - name: approval_reminder
    id: RCONF-SOP-004
    module: syn.sop
    type: temporal
    schedule: "0 8 * * *"  # Daily at 8 AM
    description: "Send reminders for pending approvals"
    behavior: delay

    query: |
      DocumentApproval.objects.filter(
        status='pending',
        created_at__lt=now() - timedelta(days=3)
      ).select_related('document', 'approver')

    actions:
      - for_each_approval:
          emit_event:
            type: sop.approval.reminder
            payload:
              document_id: "{approval.document_id}"
              approver_id: "{approval.approver_id}"
              days_pending: "{(now() - approval.created_at).days}"
```

**Reference:** SOP-001 §10 for workflow specifications, SOP-002 §6 for implementation details

---

## 13. Risk Reflexes

### 13.1 Overview

Risk Reflexes automate the FMEA (Failure Mode and Effects Analysis) workflow per RISK-001/002, including RPN calculations, level transitions, and task interoperability.

| Reflex ID | Name | Type | Trigger |
|-----------|------|------|---------|
| RCONF-RISK-001 | RPNRecalculationReflex | Event | risk.updated, risk.scores.changed |
| RCONF-RISK-002 | LevelChangeReflex | Event | risk.rpn.recalculated |
| RCONF-RISK-003 | TaskAutoCreateReflex | Event | risk.level.changed |
| RCONF-RISK-004 | SafetyCriticalAlertReflex | Event | risk.safety.critical |
| RCONF-RISK-005 | ReviewDueCheckReflex | Temporal | cron (daily) |
| RCONF-RISK-006 | MitigationEffectivenessReflex | Event | risk.mitigation.completed |

### 13.2 Event-Driven Reflexes

```yaml
reflexes:
  - name: rpn_recalculation
    id: RCONF-RISK-001
    module: syn.risk
    type: event
    trigger: [risk.updated, risk.scores.changed]
    description: "Recalculate RPN when F/S/D scores change per RISK-001 §6.1"
    atomic: true

    actions:
      - fetch_risk:
          model: risk.Risk
          filter: "id={event.payload.risk_id}"
          alias: risk

      - clamp_scores:
          frequency: "max(1, min(10, {risk.frequency}))"
          severity: "max(1, min(10, {risk.severity}))"
          detection: "max(1, min(10, {risk.detection}))"

      - calculate_rpn:
          formula: "{frequency} * {severity} * {detection}"
          alias: new_rpn

      - conditional:
          if: "{risk.rpn} != {new_rpn}"
          then:
            - update_risk:
                model: risk.Risk
                filter: "id={risk.id}"
                fields:
                  rpn: "{new_rpn}"
            - emit_event:
                type: risk.rpn.recalculated
                payload:
                  risk_id: "{risk.id}"
                  old_rpn: "{risk.rpn}"
                  new_rpn: "{new_rpn}"
                  frequency: "{frequency}"
                  severity: "{severity}"
                  detection: "{detection}"

  - name: level_change
    id: RCONF-RISK-002
    module: syn.risk
    type: event
    trigger: risk.rpn.recalculated
    description: "Update risk level when RPN crosses thresholds per RISK-001 §4.4"
    atomic: true

    config:
      thresholds:
        critical: 200
        high: 100
        medium: 50
        low: 0

    actions:
      - determine_level:
          rpn: "{event.payload.new_rpn}"
          thresholds: "{config.thresholds}"
          alias: new_level

      - fetch_risk:
          model: risk.Risk
          filter: "id={event.payload.risk_id}"
          select_related: [level]
          alias: risk

      - conditional:
          if: "{risk.level.code} != {new_level}"
          then:
            - lookup_level:
                model: risk.RiskLevel
                filter: "code={new_level}"
                alias: level_obj
            - update_risk:
                model: risk.Risk
                filter: "id={risk.id}"
                fields:
                  level: "{level_obj}"
            - emit_event:
                type: risk.level.changed
                payload:
                  risk_id: "{risk.id}"
                  old_level: "{risk.level.code}"
                  new_level: "{new_level}"
                  rpn: "{event.payload.new_rpn}"
                  escalation_required: "{new_level in ['high', 'critical']}"

  - name: task_auto_create
    id: RCONF-RISK-003
    module: syn.risk
    type: event
    trigger: risk.level.changed
    description: "Auto-create task for high/critical risks per RISK-002 §4.5"
    atomic: true

    condition: |
      {
        "and": [
          {"in": [{"var": "payload.new_level"}, ["high", "critical"]]},
          {"!": [{"var": "payload.old_level"}, ["high", "critical"]]}
        ]
      }

    actions:
      - fetch_risk:
          model: risk.Risk
          filter: "id={event.payload.risk_id}"
          select_related: [category, owner, tenant]
          alias: risk

      - check_binding:
          model: risk.RiskTaskBinding
          filter: "tenant_id={risk.tenant_id}, trigger_level__code={event.payload.new_level}, is_active=True"
          alias: binding
          allow_missing: true

      - conditional:
          if: "{binding} and not {risk.linked_task}"
          then:
            - emit_event:
                type: risk.task.create_requested
                payload:
                  risk_id: "{risk.id}"
                  rpn: "{risk.rpn}"
                  level: "{event.payload.new_level}"
                  binding_id: "{binding.id}"
                  suggested_title: "{binding.task_title_template.format(risk_title=risk.title)}"
                  suggested_priority: "{binding.task_priority.code}"
                  suggested_due_days: "{binding.due_days_offset}"

      - conditional:
          if: "{binding} and {binding.auto_create_task}"
          then:
            - create_task:
                model: task.Task
                fields:
                  tenant_id: "{risk.tenant_id}"
                  title: "{binding.task_title_template.format(risk_title=risk.title)}"
                  description: "Auto-created from risk: {risk.description}"
                  task_type: "{binding.task_type}"
                  priority: "{binding.task_priority}"
                  assigned_to: "{risk.owner if binding.assign_to_owner else None}"
                  due_date: "{now() + timedelta(days=binding.due_days_offset)}"
                  correlation_id: "{uuid4()}"
                  parent_correlation_id: "{risk.correlation_id}"
                alias: task
            - update_risk:
                model: risk.Risk
                filter: "id={risk.id}"
                fields:
                  linked_task: "{task}"
            - emit_event:
                type: risk.task.created
                payload:
                  risk_id: "{risk.id}"
                  task_id: "{task.id}"
                  binding_id: "{binding.id}"
                  task_title: "{task.title}"
                  task_type: "{task.task_type.code}"
                  assigned_to: "{task.assigned_to_id}"
                  due_date: "{task.due_date}"

  - name: safety_critical_alert
    id: RCONF-RISK-004
    module: syn.risk
    type: event
    trigger: risk.safety.critical
    description: "Immediate escalation for safety-critical risks per RISK-001 §9"
    priority: CRITICAL
    atomic: true

    actions:
      - fetch_risk:
          model: risk.Risk
          filter: "id={event.payload.risk_id}"
          select_related: [owner, category, assessment]
          alias: risk

      - create_incident:
          model: core.Incident
          fields:
            tenant_id: "{risk.tenant_id}"
            title: "Safety-Critical Risk: {risk.title}"
            severity: "critical"
            source_type: "risk"
            source_id: "{risk.id}"
            correlation_id: "{event.correlation_id}"

      - notify_stakeholders:
          channels: [email, sms, in_app]
          recipients: "{event.payload.notification_list}"
          urgency: immediate
          template: safety_critical_risk

      - emit_event:
          type: governance.risk_alerted
          payload:
            risk_id: "{risk.id}"
            severity: "critical"
            safety_classification: "{event.payload.safety_classification}"
            recommended_action: "{event.payload.immediate_action_required ? 'STOP_WORK' : 'REVIEW'}"

  - name: mitigation_effectiveness
    id: RCONF-RISK-006
    module: syn.risk
    type: event
    trigger: risk.mitigation.completed
    description: "Recalculate risk scores after mitigation per RISK-001 §7.3"
    atomic: true

    actions:
      - fetch_mitigation:
          model: risk.Mitigation
          filter: "id={event.payload.mitigation_id}"
          select_related: [risk]
          alias: mitigation

      - conditional:
          if: "{event.payload.effectiveness} >= 7"
          then:
            - update_detection:
                model: risk.Risk
                filter: "id={mitigation.risk_id}"
                fields:
                  detection: "max(1, {mitigation.risk.detection} - {event.payload.detection_adjustment})"
            - emit_event:
                type: risk.rpn.recalculate_requested
                payload:
                  risk_id: "{mitigation.risk_id}"
                  frequency: "{mitigation.risk.frequency}"
                  severity: "{mitigation.risk.severity}"
                  detection: "{new_detection}"
                  trigger_field: "mitigation_effectiveness"
```

### 13.3 Temporal Reflexes

```yaml
temporal_reflexes:
  - name: review_due_check
    id: RCONF-RISK-005
    module: syn.risk
    type: temporal
    schedule: "0 8 * * *"  # Daily at 8 AM
    description: "Check for risks due for review per RISK-001 §8"
    behavior: anticipation

    query: |
      Risk.objects.filter(
        is_deleted=False,
        next_review_date__lte=now() + timedelta(days=7)
      ).select_related('owner', 'level')

    actions:
      - for_each_risk:
          days_until_due: "(risk.next_review_date - now()).days"
          actions:
            - conditional:
                if: "{days_until_due} <= 0"
                then:
                  - emit_event:
                      type: risk.review.due
                      payload:
                        risk_id: "{risk.id}"
                        next_review_date: "{risk.next_review_date}"
                        owner_id: "{risk.owner_id}"
                        current_level: "{risk.level.code}"
                        days_overdue: "{-days_until_due}"
                else:
                  - conditional:
                      if: "{days_until_due} in [7, 3, 1]"
                      then:
                        - emit_event:
                            type: risk.review.reminder
                            payload:
                              risk_id: "{risk.id}"
                              next_review_date: "{risk.next_review_date}"
                              days_until_due: "{days_until_due}"

  - name: high_rpn_monitor
    id: RCONF-RISK-007
    module: syn.risk
    type: temporal
    schedule: "0 9 * * *"  # Daily at 9 AM
    description: "Monitor high-RPN risks without mitigation plans"
    behavior: anticipation

    query: |
      Risk.objects.filter(
        is_deleted=False,
        level__code__in=['high', 'critical'],
        mitigations__isnull=True
      ).select_related('owner', 'level')

    actions:
      - for_each_risk:
          emit_event:
            type: risk.high_rpn_detected
            payload:
              risk_id: "{risk.id}"
              rpn: "{risk.rpn}"
              probability: "{risk.frequency}"
              impact: "{risk.severity}"
              threshold_exceeded: "{200 if risk.level.code == 'critical' else 100}"
              recommended_action: "Create mitigation plan"
```

### 13.4 Risk Reflex Summary

| Reflex | Type | Trigger | Action | SLO |
|--------|------|---------|--------|-----|
| RPNRecalculation | Event | risk.updated | Recalc F×S×D | < 100ms |
| LevelChange | Event | rpn.recalculated | Update level | < 100ms |
| TaskAutoCreate | Event | level.changed | Create task | < 500ms |
| SafetyCriticalAlert | Event | safety.critical | Incident + notify | < 200ms |
| ReviewDueCheck | Temporal | Daily 8 AM | Review reminders | < 1s |
| MitigationEffectiveness | Event | mitigation.completed | Adjust detection | < 100ms |
| HighRPNMonitor | Temporal | Daily 9 AM | Alert unmitigated | < 1s |

**Reference:** RISK-001 §6-9 for FMEA workflow, RISK-002 §5 for implementation details

---

## 14. Telemetry Reflexes

### 14.1 Overview

Telemetry reflexes provide autonomous monitoring and alerting based on MELT (Metrics, Events, Logs, Traces) data per TEL-001. These reflexes enable real-time system health monitoring and energy budget enforcement without external tooling.

### 14.2 Alert Reflexes

#### RCONF-TEL-001: HighPipelineLatencyReflex

```yaml
reflex_id: RCONF-TEL-001
name: HighPipelineLatencyReflex
type: event_driven
module: syn.telemetry
trigger_event: telemetry.metric.pipeline.duration
category: observability

condition:
  all:
    - field: payload.percentile_95
      operator: gte
      value: 150
    - field: context.duration_minutes
      operator: gte
      value: 10

actions:
  - type: emit_event
    event: telemetry.alert.fired
    payload:
      alert_name: "high_pipeline_latency"
      severity: "warning"
      source_metric: "pipeline.duration.p95"
  - type: create_alert
    severity: warning
    source_metric: "pipeline.duration.p95"

slo:
  response_time: "< 200ms"
  availability: 99.9%
```

#### RCONF-TEL-002: ErrorRateReflex

```yaml
reflex_id: RCONF-TEL-002
name: ErrorRateReflex
type: event_driven
module: syn.telemetry
trigger_event: telemetry.metric.recorded
category: observability

condition:
  all:
    - field: payload.metric_name
      operator: eq
      value: "error_rate"
    - field: payload.value
      operator: gt
      value: 0.05

actions:
  - type: emit_event
    event: telemetry.alert.fired
    payload:
      alert_name: "high_error_rate"
      severity: "error"
      source_metric: "error_rate"
  - type: create_alert
    severity: error
    source_metric: "error_rate"

slo:
  response_time: "< 100ms"
  availability: 99.9%
```

### 14.3 Energy Budget Reflexes

#### RCONF-TEL-003: EnergyBudgetWarningReflex

```yaml
reflex_id: RCONF-TEL-003
name: EnergyBudgetWarningReflex
type: event_driven
module: syn.telemetry
trigger_event: telemetry.energy.consumed
category: resource_management

condition:
  field: calculated.budget_percentage
  operator: gte
  value: 80

actions:
  - type: emit_event
    event: telemetry.energy.budget_warning
    payload:
      unit_type: "{payload.unit_type}"
      percentage_used: "{calculated.budget_percentage}"
  - type: notify
    channel: ops_team
    template: energy_warning

slo:
  response_time: "< 500ms"
  availability: 99.5%
```

#### RCONF-TEL-004: EnergyBudgetExceededReflex

```yaml
reflex_id: RCONF-TEL-004
name: EnergyBudgetExceededReflex
type: event_driven
module: syn.telemetry
trigger_event: telemetry.energy.consumed
category: resource_management

condition:
  field: calculated.budget_percentage
  operator: gte
  value: 100

actions:
  - type: emit_event
    event: telemetry.energy.budget_exceeded
    payload:
      unit_type: "{payload.unit_type}"
      overage: "{calculated.overage}"
  - type: create_alert
    severity: critical
    source_metric: "energy_budget"
  - type: notify
    channel: ops_team
    template: energy_exceeded
    priority: high

slo:
  response_time: "< 100ms"
  availability: 99.9%
```

### 14.4 Log Integrity Reflexes

#### RCONF-TEL-005: LogIntegrityReflex

```yaml
reflex_id: RCONF-TEL-005
name: LogIntegrityReflex
type: event_driven
module: syn.telemetry
trigger_event: telemetry.log.created
category: security

condition:
  field: integrity.hash_valid
  operator: eq
  value: false

actions:
  - type: emit_event
    event: telemetry.log.integrity_violation
    payload:
      entry_id: "{log_entry.id}"
      expected_hash: "{integrity.expected}"
      actual_hash: "{integrity.actual}"
  - type: create_alert
    severity: critical
    source_metric: "log_integrity"
  - type: notify
    channel: security_team
    priority: critical

slo:
  response_time: "< 50ms"
  availability: 99.99%
```

### 14.5 Trace SLA Reflexes

#### RCONF-TEL-006: TraceDurationSLAReflex

```yaml
reflex_id: RCONF-TEL-006
name: TraceDurationSLAReflex
type: event_driven
module: syn.telemetry
trigger_event: telemetry.trace.completed
category: observability

condition:
  all:
    - field: payload.duration_ms
      operator: gt
      value: 5000
    - field: payload.status
      operator: eq
      value: "OK"

actions:
  - type: emit_event
    event: telemetry.metric.threshold_exceeded
    payload:
      metric_name: "trace.duration"
      current_value: "{payload.duration_ms}"
      threshold: 5000
  - type: log
    level: warning
    message: "Trace duration SLA breach: {span_id}"

slo:
  response_time: "< 100ms"
  availability: 99.5%
```

### 14.6 Telemetry Reflex Summary

| Reflex | Type | Trigger | Action | SLO |
|--------|------|---------|--------|-----|
| HighPipelineLatency | Event | metric.pipeline.duration | Alert + notify | < 200ms |
| ErrorRate | Event | metric.recorded | Alert | < 100ms |
| EnergyBudgetWarning | Event | energy.consumed | Warning + notify | < 500ms |
| EnergyBudgetExceeded | Event | energy.consumed | Critical alert | < 100ms |
| LogIntegrity | Event | log.created | Security alert | < 50ms |
| TraceDurationSLA | Event | trace.completed | Threshold alert | < 100ms |

**Reference:** TEL-001 §8 for alerting architecture, TEL-002 §6 for reflex implementations

---

## 15. Scheduler Reflexes

### 15.1 Overview

Scheduler reflexes provide autonomous task orchestration, resilience management, and ML-driven optimization per SCH-001/002/003. These reflexes ensure task execution reliability, fault tolerance, and intelligent priority management.

**Namespace:** `sched.*`
**Implementation:** SCH-001 §8, SCH-002 §9, SCH-003 §10

### 15.2 Task Lifecycle Reflexes

#### 15.2.1 TaskFailedRetryReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-001 |
| **Name** | TaskFailedRetryReflex |
| **Trigger Event** | `sched.task.failed` |
| **Frequency** | Immediate |
| **Description** | Automatically retries failed tasks with exponential backoff |

**Condition (JSONLogic):**
```json
{
  "and": [
    {"<": [{"var": "retry_count"}, {"var": "max_retries"}]},
    {"==": [{"var": "will_retry"}, true]}
  ]
}
```

**Actions:**
1. Calculate exponential backoff delay
2. Emit `sched.task.enqueued` with incremented retry_count
3. Log retry attempt

**Reference:** SCH-001 §5.4, SCH-002 §10

#### 15.2.2 TaskDLQReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-002 |
| **Name** | TaskDLQReflex |
| **Trigger Event** | `sched.task.failed` |
| **Frequency** | Immediate |
| **Description** | Moves exhausted tasks to dead letter queue |

**Condition (JSONLogic):**
```json
{
  ">=": [{"var": "retry_count"}, {"var": "max_retries"}]
}
```

**Actions:**
1. Create DLQ entry with failure context
2. Emit `sched.dlq.entry_added`
3. Notify operations team for critical tasks

**Reference:** SCH-002 §10.1

### 15.3 Circuit Breaker Reflexes

#### 15.3.1 CircuitOpenReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-003 |
| **Name** | CircuitOpenReflex |
| **Trigger Event** | `sched.task.failed` |
| **Frequency** | Immediate |
| **Description** | Opens circuit breaker on failure threshold |

**Condition (JSONLogic):**
```json
{
  "and": [
    {">=": [{"var": "failure_count"}, {"var": "failure_threshold"}]},
    {"==": [{"var": "circuit_state"}, "CLOSED"]}
  ]
}
```

**Actions:**
1. Transition circuit to OPEN state
2. Emit `sched.circuit.opened`
3. Schedule half-open probe
4. Alert on-call engineers

**Reference:** SCH-002 §4.1

#### 15.3.2 CircuitHalfOpenProbeReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-004 |
| **Name** | CircuitHalfOpenProbeReflex |
| **Trigger Event** | Temporal (reset_timeout) |
| **Frequency** | After reset_timeout_seconds |
| **Description** | Probes circuit for recovery |

**Actions:**
1. Transition circuit to HALF_OPEN
2. Emit `sched.circuit.half_opened`
3. Execute single probe task
4. Evaluate probe result

**Reference:** SCH-002 §4.2

#### 15.3.3 CircuitCloseReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-005 |
| **Name** | CircuitCloseReflex |
| **Trigger Event** | `sched.task.completed` (probe) |
| **Frequency** | Immediate |
| **Description** | Closes circuit on successful probe |

**Condition (JSONLogic):**
```json
{
  "and": [
    {"==": [{"var": "circuit_state"}, "HALF_OPEN"]},
    {">=": [{"var": "successful_probes"}, {"var": "success_threshold"}]}
  ]
}
```

**Actions:**
1. Transition circuit to CLOSED
2. Reset failure counter
3. Emit `sched.circuit.closed`

**Reference:** SCH-002 §4.3

### 15.4 Quota and Rate Limiting Reflexes

#### 15.4.1 QuotaExceededReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-006 |
| **Name** | QuotaExceededReflex |
| **Trigger Event** | `sched.quota.exceeded` |
| **Frequency** | Immediate |
| **Description** | Handles tenant quota violations |

**Actions:**
1. Block task execution
2. Notify tenant administrator
3. Queue for next quota period (if applicable)
4. Log quota breach for billing

**Reference:** SCH-002 §7.1

#### 15.4.2 CascadeDepthReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-007 |
| **Name** | CascadeDepthReflex |
| **Trigger Event** | `sched.cascade.depth_exceeded` |
| **Frequency** | Immediate |
| **Description** | Prevents reflex storm cascade |

**Condition (JSONLogic):**
```json
{">=": [{"var": "cascade_depth"}, 5]}
```

**Actions:**
1. Reject task with depth exceeded reason
2. Emit `sched.task.rejected`
3. Log cascade chain for debugging
4. Alert if recurring pattern detected

**Reference:** SCH-002 §6.1

### 15.5 Governance and Priority Reflexes

#### 15.5.1 GovernancePreflightReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-008 |
| **Name** | GovernancePreflightReflex |
| **Trigger Event** | `sched.task.enqueued` |
| **Frequency** | Immediate |
| **Description** | Validates task against governance rules before execution |

**Actions:**
1. Evaluate governance rules
2. If ALLOW: emit `sched.governance.approved`
3. If BLOCK: emit `sched.governance.denied`, reject task
4. If ESCALATE: emit `sched.governance.escalated`, await approval

**Reference:** SCH-003 §5

#### 15.5.2 PriorityRecalculationReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-009 |
| **Name** | PriorityRecalculationReflex |
| **Trigger Event** | Temporal (every 60s) |
| **Frequency** | Periodic |
| **Description** | Recalculates priority scores using cognitive formula |

**Actions:**
1. Apply priority formula: P = (U×0.4)+(C×0.3)+((1-G)×0.2)+((1-R)×0.1)
2. Reorder queue by priority
3. Emit `sched.priority.recalculated` for changed tasks

**Reference:** SCH-003 §4

### 15.6 DAG Execution Reflexes

#### 15.6.1 DAGNodeCompletionReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-010 |
| **Name** | DAGNodeCompletionReflex |
| **Trigger Event** | `sched.dag.node_completed` |
| **Frequency** | Immediate |
| **Description** | Triggers downstream DAG nodes on completion |

**Actions:**
1. Check all upstream dependencies satisfied
2. Enqueue downstream nodes with inherited context
3. If terminal node: check DAG completion

**Reference:** SCH-003 §8.2

#### 15.6.2 DAGNodeFailureReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-011 |
| **Name** | DAGNodeFailureReflex |
| **Trigger Event** | `sched.dag.node_failed` |
| **Frequency** | Immediate |
| **Description** | Handles DAG node failures and propagation |

**Actions:**
1. Mark downstream nodes as BLOCKED
2. Evaluate retry policy
3. If no retry: emit `sched.dag.completed` with partial failure
4. Notify workflow owner

**Reference:** SCH-003 §8.3

### 15.7 ML and Anomaly Reflexes

#### 15.7.1 AnomalyResponseReflex

| Attribute | Value |
|-----------|-------|
| **ID** | RCONF-SCH-012 |
| **Name** | AnomalyResponseReflex |
| **Trigger Event** | `sched.anomaly.detected` |
| **Frequency** | Immediate |
| **Description** | Responds to scheduler anomaly detection |

**Condition (JSONLogic):**
```json
{">=": [{"var": "anomaly_score"}, 0.8]}
```

**Actions:**
1. Evaluate recommended_action
2. If queue anomaly: scale workers or throttle
3. If worker anomaly: restart or reassign
4. Alert operations with anomaly context

**Reference:** SCH-003 §11.2

### 15.8 Scheduler Reflex Summary

| Reflex | Type | Trigger | Action | SLO |
|--------|------|---------|--------|-----|
| TaskFailedRetry | Event | task.failed | Retry with backoff | < 100ms |
| TaskDLQ | Event | task.failed | Move to DLQ | < 100ms |
| CircuitOpen | Event | task.failed | Open circuit | < 50ms |
| CircuitHalfOpenProbe | Temporal | reset_timeout | Probe service | < 100ms |
| CircuitClose | Event | task.completed | Close circuit | < 50ms |
| QuotaExceeded | Event | quota.exceeded | Block + notify | < 100ms |
| CascadeDepth | Event | cascade.depth_exceeded | Reject + log | < 50ms |
| GovernancePreflight | Event | task.enqueued | Evaluate rules | < 200ms |
| PriorityRecalculation | Temporal | every 60s | Reorder queue | < 500ms |
| DAGNodeCompletion | Event | dag.node_completed | Trigger downstream | < 100ms |
| DAGNodeFailure | Event | dag.node_failed | Handle failure | < 100ms |
| AnomalyResponse | Event | anomaly.detected | Auto-remediate | < 200ms |

**Reference:** SCH-001 §8 for core reflexes, SCH-002 §9 for resilience, SCH-003 §10 for ML integration

---

## 16. Configuration Summary

### 16.1 Complete Reflex Inventory

| ID | Name | Module | Type | Trigger |
|----|------|--------|------|---------|
| RCONF-SEC-001 | BruteForceDetectionReflex | Security | Event | security.auth.failed |
| RCONF-SEC-002 | ThreatAlertReflex | Security | Event | security.threat.detected |
| RCONF-SEC-003 | AccessAuditReflex | Security | Event | security.access.* |
| RCONF-SEC-004 | PrivilegeEscalationReflex | Security | Event | security.privilege.changed |
| RCONF-IDN-001 | WelcomeEmailReflex | Identity | Event | identity.user.created |
| RCONF-IDN-002 | PasswordResetReflex | Identity | Event | identity.password.reset_requested |
| RCONF-IDN-003 | RoleChangeAuditReflex | Identity | Event | identity.role.changed |
| RCONF-IDN-004 | UserDeactivationCleanupReflex | Identity | Event | identity.user.deactivated |
| RCONF-TEN-001 | SuspensionNotificationReflex | Tenant | Event | tenant.suspended |
| RCONF-TEN-002 | QuotaWarningReflex | Tenant | Event | tenant.quota.threshold_reached |
| RCONF-TEN-003 | TerminationBackupReflex | Tenant | Event | tenant.termination.scheduled |
| RCONF-BIND-001 | DocumentReviewReflex | Binder | Temporal | binder.document.review_due |
| RCONF-BIND-002 | TrainingExpirationReflex | Binder | Temporal | binder.training.expiring_soon |
| RCONF-BIND-003 | DocumentSupersessionReflex | Binder | Temporal | binder.document.auto_archive |
| RCONF-TRAIN-001 | TrainingAssignedNotificationReflex | Training | Event | workflow.training.assignment.assigned |
| RCONF-TRAIN-002 | TrainingRecertificationAssignmentReflex | Training | Event | workflow.training.recertification.due |
| RCONF-TRAIN-003 | ScheduleRecertificationReflex | Training | Temporal | compliance.training.certification.created |
| RCONF-TRAIN-004 | ExpiredTrainingEscalationReflex | Training | Event | compliance.training.certification.expired |
| RCONF-TRAIN-005 | RecertificationWarningNotificationReflex | Training | Event | workflow.training.recertification.warning |
| RCONF-TRAIN-006 | DocumentRevisionTrainingCheckReflex | Training | Event | compliance.binder.document.approved |
| RCONF-FORM-001 | DraftCleanupReflex | Forms | Temporal | forms.draft.stale |
| RCONF-FORM-002 | SchemaReviewReflex | Forms | Temporal | forms.schema.review_due |
| RCONF-FORM-003 | ApprovalReminderReflex | Forms | Temporal | forms.approval.reminder |
| RCONF-FORM-004 | FormScheduleExecutorReflex | Forms | Temporal | cron (daily 6 AM) |
| RCONF-FORM-005 | FormOverdueCheckReflex | Forms | Temporal | cron (hourly) |
| RCONF-FORM-006 | FormAssignmentReminderReflex | Forms | Temporal | cron (daily 8 AM) |
| RCONF-GOV-001 | GovernanceRule | Governance | Pattern | configurable |
| RCONF-GOV-002 | NeuralLink | Governance | Pattern | configurable |
| RCONF-GOV-003 | ReflexBundle | Governance | Pattern | bundle-defined |
| RCONF-TASK-001 | TaskCreateReflex | Task | Event | task.created |
| RCONF-TASK-002 | TaskUpdateStatusReflex | Task | Event | task.status_changed |
| RCONF-TASK-003 | TaskAssignReflex | Task | Event | task.assigned |
| RCONF-TASK-004 | ProjectCreateReflex | Task | Event | project.created |
| RCONF-TASK-005 | ProjectUpdateStatusReflex | Task | Event | project.status_changed |
| RCONF-TASK-006 | TaskLinkCreateReflex | Task | Event | task.linked |
| RCONF-TASK-007 | TaskLinkRemoveReflex | Task | Event | task.unlinked |
| RCONF-TASK-008 | TaskTypeBoundEventsReflex | Task | Event | task.created, task.status_changed |
| RCONF-TASK-009 | TaskOverdueCheckReflex | Task | Temporal | cron (hourly) |
| RCONF-TASK-010 | ProjectCompletionCheckReflex | Task | Temporal | cron (daily) |
| RCONF-SOP-001 | ApprovalWorkflowReflex | SOP | Event | sop.document.submitted |
| RCONF-SOP-002a | DocumentStatusApprovedReflex | SOP | Event | sop.approval.approved |
| RCONF-SOP-002b | DocumentStatusRejectedReflex | SOP | Event | sop.approval.rejected |
| RCONF-SOP-003 | BinderIntegrationReflex | SOP | Event | sop.document.approved |
| RCONF-SOP-004 | ApprovalReminderReflex | SOP | Temporal | cron (daily) |
| RCONF-RISK-001 | RPNRecalculationReflex | Risk | Event | risk.updated, risk.scores.changed |
| RCONF-RISK-002 | LevelChangeReflex | Risk | Event | risk.rpn.recalculated |
| RCONF-RISK-003 | TaskAutoCreateReflex | Risk | Event | risk.level.changed |
| RCONF-RISK-004 | SafetyCriticalAlertReflex | Risk | Event | risk.safety.critical |
| RCONF-RISK-005 | ReviewDueCheckReflex | Risk | Temporal | cron (daily) |
| RCONF-RISK-006 | MitigationEffectivenessReflex | Risk | Event | risk.mitigation.completed |
| RCONF-RISK-007 | HighRPNMonitorReflex | Risk | Temporal | cron (daily) |
| RCONF-TEL-001 | HighPipelineLatencyReflex | Telemetry | Event | telemetry.metric.pipeline.duration |
| RCONF-TEL-002 | ErrorRateReflex | Telemetry | Event | telemetry.metric.recorded |
| RCONF-TEL-003 | EnergyBudgetWarningReflex | Telemetry | Event | telemetry.energy.consumed |
| RCONF-TEL-004 | EnergyBudgetExceededReflex | Telemetry | Event | telemetry.energy.consumed |
| RCONF-TEL-005 | LogIntegrityReflex | Telemetry | Event | telemetry.log.created |
| RCONF-TEL-006 | TraceDurationSLAReflex | Telemetry | Event | telemetry.trace.completed |
| RCONF-SCH-001 | TaskFailedRetryReflex | Scheduler | Event | sched.task.failed |
| RCONF-SCH-002 | TaskDLQReflex | Scheduler | Event | sched.task.failed |
| RCONF-SCH-003 | CircuitOpenReflex | Scheduler | Event | sched.task.failed |
| RCONF-SCH-004 | CircuitHalfOpenProbeReflex | Scheduler | Temporal | reset_timeout |
| RCONF-SCH-005 | CircuitCloseReflex | Scheduler | Event | sched.task.completed |
| RCONF-SCH-006 | QuotaExceededReflex | Scheduler | Event | sched.quota.exceeded |
| RCONF-SCH-007 | CascadeDepthReflex | Scheduler | Event | sched.cascade.depth_exceeded |
| RCONF-SCH-008 | GovernancePreflightReflex | Scheduler | Event | sched.task.enqueued |
| RCONF-SCH-009 | PriorityRecalculationReflex | Scheduler | Temporal | every 60s |
| RCONF-SCH-010 | DAGNodeCompletionReflex | Scheduler | Event | sched.dag.node_completed |
| RCONF-SCH-011 | DAGNodeFailureReflex | Scheduler | Event | sched.dag.node_failed |
| RCONF-SCH-012 | AnomalyResponseReflex | Scheduler | Event | sched.anomaly.detected |

### 16.2 Reflex Count by Category

| Category | Event-Driven | Temporal | Patterns | Total |
|----------|--------------|----------|----------|-------|
| Security | 4 | 0 | 0 | 4 |
| Identity | 4 | 0 | 0 | 4 |
| Tenant | 3 | 0 | 0 | 3 |
| Binder | 0 | 3 | 0 | 3 |
| Training | 5 | 1 | 0 | 6 |
| Forms | 0 | 6 | 0 | 6 |
| Governance | 0 | 0 | 3 | 3 |
| ERM | 4 | 1 | 0 | 5 |
| Task | 8 | 2 | 0 | 10 |
| SOP | 4 | 1 | 0 | 5 |
| Risk | 5 | 2 | 0 | 7 |
| Telemetry | 6 | 0 | 0 | 6 |
| Scheduler | 10 | 2 | 0 | 12 |
| **Total** | **49** | **17** | **3** | **69** |

### 16.3 Temporal Behavior Distribution

| Behavior | Count | Use Case |
|----------|-------|----------|
| decay | 1 | Value diminishment (DraftCleanup) |
| delay | 4 | Deferred actions (Reviews, Supersession) |
| anticipation | 3 | Pre-deadline warnings (Training, Approval, Recertification) |
| periodic | 2 | Scheduled recalculation (PriorityRecalculation, CircuitProbe) |
| hybrid | 0 | Reserved for complex patterns |

### 16.4 Implementation Standard Mapping

| Implementation | Reflexes | Reference Section |
|----------------|----------|-------------------|
| SEC-002 | RCONF-SEC-001 to 004 | §6 Reflexes |
| IDN-002 | RCONF-IDN-001 to 004 | §6 Reflexes |
| TEN-002 | RCONF-TEN-001 to 003 | §6 Reflexes |
| BIND-002 | RCONF-BIND-001 to 003 | §6 Reflexes |
| TRAIN-001 | RCONF-TRAIN-001 to 006 | §7A Training Reflexes |
| FORM-002 | RCONF-FORM-001 to 006 | §6 Reflexes |
| GOV-002 | RCONF-GOV-001 to 003 | §6 Reflexes |
| ERM-002 | RCONF-ERM-001 to 005 | §5 Reflexes |
| TASK-002 | RCONF-TASK-001 to 010 | §6 Reflexes |
| SOP-002 | RCONF-SOP-001 to 004 | §6 Reflexes |
| RISK-002 | RCONF-RISK-001 to 007 | §5 Reflexes |
| TEL-002 | RCONF-TEL-001 to 006 | §6 Reflexes |
| SCH-001 | RCONF-SCH-001, 002 | §8 Core Reflexes |
| SCH-002 | RCONF-SCH-003 to 007 | §9 Resilience Reflexes |
| SCH-003 | RCONF-SCH-008 to 012 | §10 Intelligence Reflexes |

---

## 17. Acceptance Criteria

### 17.1 Reflex Definition Tests

| Test ID | Description | Expected Result |
|---------|-------------|-----------------|
| RCONF-T01 | Security reflex triggers on auth failure | BruteForceDetection executes |
| RCONF-T02 | Identity reflex sends welcome email | Email delivered within 5s |
| RCONF-T03 | Tenant quota warning fires at 80% | Notification sent |
| RCONF-T04 | Binder review scheduled correctly | DelayedExecution created |
| RCONF-T05 | Forms draft cleanup identifies stale | Drafts marked for archive |
| RCONF-T06 | Governance rule evaluates confidence | Correct outcome returned |

### 16.2 Temporal Scheduling Tests

| Test ID | Description | Expected Result |
|---------|-------------|-----------------|
| RCONF-T07 | Delay behavior creates execution | Record at future date |
| RCONF-T08 | Anticipation creates multiple warnings | N warnings scheduled |
| RCONF-T09 | Decay identifies expired items | Items marked stale |
| RCONF-T10 | Recurrence re-schedules after fire | Next execution created |

### 16.3 Performance Tests

| Test ID | Description | Expected Result |
|---------|-------------|-----------------|
| RCONF-T11 | Event-driven reflex latency | < 100ms p99 |
| RCONF-T12 | Temporal batch processing | < 5s per 1000 records |
| RCONF-T13 | Governance evaluation | < 200ms p99 |
| RCONF-T14 | NeuralLink propagation | < 50ms p99 |

### 16.4 Integration Tests

| Test ID | Description | Expected Result |
|---------|-------------|-----------------|
| RCONF-T15 | Reflex publishes follow-up event | Event in EventTrace |
| RCONF-T16 | Reflex creates audit entry | Immutable log created |
| RCONF-T17 | Bundle activation enables reflexes | All bundle reflexes active |
| RCONF-T18 | Reflex respects tenant isolation | No cross-tenant leakage |

---

## 18. Compliance Mapping

### 18.1 Regulatory Alignment

| Regulation | Reflex | Requirement | Compliance |
|------------|--------|-------------|------------|
| 21 CFR Part 11 | AccessAuditReflex | Audit trail | Full |
| 21 CFR Part 11 | RoleChangeAuditReflex | Authorization audit | Full |
| 21 CFR Part 11 | DocumentReviewReflex | Periodic review | Full |
| ISO 9001:2015 | SchemaReviewReflex | Document control | Full |
| ISO 9001:2015 | TrainingExpirationReflex | Competence records | Full |
| ISO 27001 | BruteForceDetectionReflex | Access control | Full |
| ISO 27001 | ThreatAlertReflex | Incident response | Full |
| ISO 27001 | PrivilegeEscalationReflex | Privilege management | Full |
| GDPR | UserDeactivationCleanupReflex | Data erasure | Full |
| GDPR | TerminationBackupReflex | Data portability | Full |

### 17.2 Bundle Compliance Coverage

| Bundle | Regulations Addressed | Key Reflexes |
|--------|----------------------|--------------|
| ISO-9001 | ISO 9001:2015 | Document, Training, Audit |
| ISO-27001 | ISO 27001:2022 | Security, Access, Incident |
| GMP | 21 CFR Part 211 | Production, QC, Validation |
| OSHA | 29 CFR 1910 | Safety, Training, Incident |
| HIPAA | 45 CFR Part 164 | Privacy, Security, Breach |

---

## 19. Cross-References

### 19.1 Standard Dependencies

| Section | References | Integration |
|---------|------------|-------------|
| §3 | MCONF-001, REF-002 | Infrastructure models |
| §4-6 | ECONF-001 | Trigger event definitions |
| §3.5 | PCONF-001 | Context type definitions |
| §7-8 | REF-002 | Temporal behavior patterns |
| §9 | GOV-002 | Governance patterns |

### 18.2 Implementation Consumption

| Standard | Consumes | Section |
|----------|----------|---------|
| SEC-002 | §4 Security Reflexes | §6 |
| IDN-002 | §5 Identity Reflexes | §6 |
| TEN-002 | §6 Tenant Reflexes | §6 |
| BIND-002 | §7 Binder Reflexes | §6 |
| FORM-002 | §8 Forms Reflexes | §6 |
| GOV-002 | §9 Governance Reflexes | §6 |
| ERM-002 | §10 ERM Reflexes | §5 |
| TASK-002 | §11 Task Reflexes | §6 |
| SOP-002 | §12 SOP Reflexes | §6 |
| RISK-002 | §13 Risk Reflexes | §5 |

### 17.3 XRF-001 Link Format

```
RCONF-001 §{section}.{subsection} → {standard} §{section}
```

Examples:
- `RCONF-001 §4.2.1 → SEC-002 §6.1`
- `RCONF-001 §7.2.1 → BIND-002 §6.1`
- `RCONF-001 §9.2.1 → GOV-002 §6.1`

---

## 20. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-11-29 | Synara Standards Committee | Initial release |
| 2.0.0 | 2025-11-29 | Claude (Systems Architect) | Add form schedule, overdue, reminder reflexes per FORM-001 v2.0 |
| 2.1.0 | 2025-11-29 | Claude (Systems Architect) | Add Task Reflexes (§11): task lifecycle, project, linking, type bindings per TASK-001 v1.2 |
| 2.2.0 | 2025-11-29 | Claude (Systems Architect) | Add SOP Reflexes (§12): approval workflow, status, binder integration per SOP-001 v1.0 |
| 2.3.0 | 2025-11-29 | Claude (Systems Architect) | Add Risk Reflexes (§13): RPN calculation, level change, task auto-create, safety alerts per RISK-001/002 |

---

## Appendix A: Reflex Quick Reference

### A.1 Event-Driven Reflexes

```yaml
# Security
RCONF-SEC-001: BruteForceDetectionReflex
  trigger: security.auth.failed
  threshold: 5 failures in 15 minutes
  action: Lock account, alert SOC

RCONF-SEC-002: ThreatAlertReflex
  trigger: security.threat.detected
  threshold: threat_score >= 0.7
  action: Critical alert, create incident

RCONF-SEC-003: AccessAuditReflex
  trigger: security.access.*
  threshold: All events
  action: Immutable audit log

RCONF-SEC-004: PrivilegeEscalationReflex
  trigger: security.privilege.changed
  threshold: Admin/Superuser roles
  action: Audit, notify security

# Identity
RCONF-IDN-001: WelcomeEmailReflex
  trigger: identity.user.created
  action: Send welcome email

RCONF-IDN-002: PasswordResetReflex
  trigger: identity.password.reset_requested
  action: Generate token, send email

RCONF-IDN-003: RoleChangeAuditReflex
  trigger: identity.role.changed
  action: Create audit entry

RCONF-IDN-004: UserDeactivationCleanupReflex
  trigger: identity.user.deactivated
  action: Revoke sessions, archive data

# Tenant
RCONF-TEN-001: SuspensionNotificationReflex
  trigger: tenant.suspended
  action: Notify admins and ops

RCONF-TEN-002: QuotaWarningReflex
  trigger: tenant.quota.threshold_reached
  threshold: storage>=80%, users>=90%, api>=75%
  action: Send quota warning

RCONF-TEN-003: TerminationBackupReflex
  trigger: tenant.termination.scheduled
  action: Full backup, schedule deletion
```

### A.2 Temporal Reflexes

```yaml
# Binder
RCONF-BIND-001: DocumentReviewReflex
  behavior: delay
  period: 365 days from effective_date
  trigger: binder.document.review_due

RCONF-BIND-002: TrainingExpirationReflex
  behavior: anticipation
  warnings: [30, 14, 7, 1] days
  trigger: binder.training.expiring_soon

RCONF-BIND-003: DocumentSupersessionReflex
  behavior: delay
  period: 90 days retention
  trigger: binder.document.auto_archive

# Forms
RCONF-FORM-001: DraftCleanupReflex
  behavior: decay
  threshold: 30 days inactive
  trigger: forms.draft.stale

RCONF-FORM-002: SchemaReviewReflex
  behavior: delay
  period: 365 days from approval
  trigger: forms.schema.review_due

RCONF-FORM-003: ApprovalReminderReflex
  behavior: anticipation
  warnings: [3, 1] days
  trigger: forms.approval.reminder

RCONF-FORM-004: FormScheduleExecutorReflex
  behavior: anticipation
  schedule: 0 6 * * * (daily 6 AM)
  trigger: cron - execute due schedules

RCONF-FORM-005: FormOverdueCheckReflex
  behavior: decay
  schedule: 0 * * * * (hourly)
  trigger: cron - mark overdue assignments

RCONF-FORM-006: FormAssignmentReminderReflex
  behavior: anticipation
  schedule: 0 8 * * * (daily 8 AM)
  warnings: [7, 3, 1] days until due
```

### A.3 Governance Patterns

```yaml
RCONF-GOV-001: GovernanceRule
  model: core_governancerule
  outcomes: [ALLOW, BLOCK, ESCALATE]
  confidence: 0.0-1.0 scale

RCONF-GOV-002: NeuralLink
  model: core_neurallink
  structure: trigger → response
  weight: 0.0-1.0 priority

RCONF-GOV-003: ReflexBundle
  model: core_reflexbundle
  bundles: [ISO-9001, ISO-27001, GMP, OSHA, HIPAA]
  activation: Per-tenant
```

---

*End of RCONF-001: Reflexes Configuration Standard*

