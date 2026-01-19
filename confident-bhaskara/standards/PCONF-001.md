# PCONF-001: Primitives Configuration Standard

| Metadata          | Value                                              |
|-------------------|----------------------------------------------------|
| **Standard ID**   | PCONF-001                                          |
| **Title**         | Primitives Configuration Standard                  |
| **Version**       | 2.3.0                                              |
| **Status**        | Draft                                              |
| **Category**      | Configuration                                      |
| **Author**        | Synara Standards Committee                         |
| **Created**       | 2025-11-29                                         |
| **Last Updated**  | 2025-11-29                                         |
| **Depends On**    | PRM-001, PRM-002, DAT-001, EVT-001, SEC-001        |

---

## Table of Contents

1. [Scope](#section-1-scope)
2. [Normative References](#section-2-normative-references)
3. [Primitive Architecture](#section-3-primitive-architecture)
4. [Standard Library Primitives](#section-4-standard-library-primitives)
5. [Event Primitives](#section-5-event-primitives)
6. [Forms Primitives](#section-6-forms-primitives)
7. [Binder Primitives](#section-7-binder-primitives)
8. [Federation Primitives](#section-8-federation-primitives)
9. [ERM Primitives](#section-9-erm-primitives)
10. [Task Primitives](#section-10-task-primitives)
11. [SOP Primitives](#section-11-sop-primitives)
12. [Risk Primitives](#section-12-risk-primitives)
13. [Telemetry Primitives](#section-13-telemetry-primitives)
14. [Governance Primitives](#section-14-governance-primitives)
15. [Cognition Primitives](#section-15-cognition-primitives)
16. [Scheduler Primitives](#section-16-scheduler-primitives)
17. [Primitive Summary](#section-17-primitive-summary)
18. [Acceptance Criteria](#section-18-acceptance-criteria)
19. [Compliance Mapping](#section-19-compliance-mapping)
20. [Cross-References](#section-20-cross-references)
21. [Revision History](#section-21-revision-history)

---

## Section 1: Scope

### 1.1 Purpose

This standard consolidates all **primitive function definitions** across the Synara Cortex platform into a single configuration specification. It serves as the authoritative source for:

- Primitive function signatures and contracts
- Input/output schema definitions
- Performance SLO requirements
- Context field specifications
- Module organization and namespacing

### 1.2 Relationship to Other Standards

| Standard | Relationship | Description |
|----------|--------------|-------------|
| PRM-001 | Parent | Layer 7 executor architecture and patterns |
| PRM-002 | Parent | Performance baselines and SLO requirements |
| FORM-002 | Implementation | Forms module primitive implementations |
| BIND-002 | Implementation | Binder module primitive implementations |
| FED-002 | Implementation | Federation primitive implementations |
| EVT-002 | Implementation | Event primitive implementations |
| TEL-001 | Parent | Telemetry conceptual standard (MELT framework) |
| TEL-002 | Implementation | Telemetry primitive implementations |

### 1.3 Supersession

This standard supersedes the following sections in implementation standards:

| Standard | Superseded Section | Content |
|----------|-------------------|---------|
| FORM-002 | Section 5 (Primitives) | Forms validation, submission, approval |
| BIND-002 | Section 5 (Primitives) | Document lifecycle, versioning |
| FED-002 | Section 6 (Primitives) | Federation consent, patterns, trust |
| EVT-002 | Section 10 (Primitives) | Event emit, register |
| TEL-002 | Section 7 (Primitives) | Telemetry recording, querying, budgeting |

---

## Section 2: Normative References

### 2.1 Internal Standards

| Standard | Title | Relevance |
|----------|-------|-----------|
| PRM-001 | Primitive Architecture Standard | Base execution contract |
| PRM-002 | Primitive Performance Standard | SLO baselines |
| SBL-001 | System Blueprint | Layer 7 executor specification |
| DAT-001 | Data Types Standard | Field type definitions |
| EVT-001 | Event Taxonomy | Event correlation patterns |
| SEC-001 | Security Architecture | Tenant isolation |
| VAL-001 | Validation Standard | Input validation rules |
| TEL-001 | Telemetry Standard | MELT framework, energy units |
| TEL-002 | Telemetry Implementation | Primitive implementations |
| GOV-001 | Governance Patterns | Bayesian judgment, approval workflows |
| GOV-002 | Governance Implementation | Rule evaluation, escalation |
| POL-001 | Cognitive Policy Framework | Policy evaluation, DAG aggregation |
| POL-002 | Compliance & Redaction | Field classification |
| COG-001 | Cognition Module Standard | Session types, graph model, evidence |
| COG-002 | Cognition Engine Standard | Engine lifecycle, reasoning phases |
| SCH-001 | Cognitive Scheduler Standard | Task lifecycle, worker execution |
| SCH-002 | Scheduler Advanced Operations | Circuit breaker, DLQ, quotas |
| SCH-003 | Scheduler Intelligence | Priority scoring, DAG, ML primitives |

### 2.2 External References

| Reference | Description |
|-----------|-------------|
| JSON Schema | Input/output validation |
| Pydantic v2 | Schema definition |
| OpenTelemetry | Telemetry field requirements |

---

## Section 3: Primitive Architecture

### 3.1 Base Execution Contract

All primitives MUST implement the standard execution signature:

```python
# PRM-001 §4.1 Base Contract
def execute(
    self,
    input_data: Dict[str, Any],
    context: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Execute primitive operation.

    Args:
        input_data: Validated input parameters (params dict)
        context: Execution context (auto-injected by Layer 7)

    Returns:
        Output dictionary matching output schema

    Raises:
        ValidationError: Invalid input data
        ExecutionError: Runtime execution failure
    """
    pass
```

### 3.2 Alternative Signature (Keyword-Only)

Forms and domain primitives may use keyword-only syntax:

```python
# Alternative signature per FORM-002 §5
def primitive_name(*, params: dict, context: dict) -> Dict[str, Any]:
    """Execute primitive with keyword-only arguments."""
    pass
```

### 3.3 Context Dictionary Specification

The context dictionary is auto-injected by Layer 7 executor:

```yaml
# PCONF-001 Context Fields
context:
  required_fields:
    correlation_id:
      type: UUID
      source: EVT-001 §5
      description: Event correlation chain identifier
    tenant_id:
      type: UUID
      source: SEC-001 §5.2
      description: Tenant isolation identifier
    timestamp:
      type: datetime
      description: Execution start timestamp

  optional_fields:
    user_id:
      type: UUID | int
      description: Current authenticated user
    event_name:
      type: str
      description: Triggering event name
    permissions:
      type: list[str]
      description: User permission set
    org_domain_id:
      type: UUID | int
      source: ORG-001 §4.1
      description: Organization domain identifier
    org_domain_path:
      type: str
      source: ORG-001 §4.2
      description: Hierarchical domain path
    source:
      type: str
      description: Source application/system
```

### 3.4 Primitive Categories

| Category | Namespace | SLO (p95) | Examples |
|----------|-----------|-----------|----------|
| stdlib | stdlib/* | ≤10ms | Utilities, string ops |
| event | stdlib/event | ≤15ms | Event emit, register |
| governance | catalog/governance | ≤25ms | Policy evaluation |
| forms | catalog/forms | ≤30ms | Form validation, submission |
| binder | catalog/binder | ≤30ms | Document lifecycle |
| federation | stdlib/federation | ≤50ms | Cross-instance ops |
| cognition | catalog/cognition | ≤40ms | Reasoning primitives |
| diagnostics | catalog/diagnostics | ≤50ms | Telemetry primitives |
| marketplace | marketplace/* | ≤60ms | Third-party primitives |

### 3.5 SCG Primitive Folder Structure

```
standards/primitives/
├── _base/
│   ├── contract.yaml         # Base execution contract
│   ├── context.yaml          # Context field definitions
│   └── performance.yaml      # SLO baselines
├── stdlib/
│   ├── event.yaml            # Event primitives
│   ├── strings.yaml          # String utilities
│   ├── collections.yaml      # Collection utilities
│   └── dates.yaml            # Date/time utilities
├── catalog/
│   ├── forms/
│   │   ├── validation.yaml   # Form validation primitives
│   │   ├── submission.yaml   # Form submission primitives
│   │   ├── approval.yaml     # Form approval primitives
│   │   └── export.yaml       # Form export primitives
│   ├── binder/
│   │   ├── lifecycle.yaml    # Document lifecycle primitives
│   │   ├── versioning.yaml   # Version control primitives
│   │   └── signature.yaml    # Signature primitives
│   └── federation/
│       ├── consent.yaml      # Consent verification
│       ├── pattern.yaml      # Pattern operations
│       └── trust.yaml        # Trust queries
└── marketplace/
    └── (third-party primitives)
```

### 3.6 Taxonomy Scope and Extensibility

<!-- begin: normative -->

> **Distinction (SYS-100 §8.7):** Primitive configuration taxonomies are **system infrastructure**, not user-facing domain concepts. The polymorphic taxonomy principle applies to domain entities processed by primitives, not primitive definitions.

**System-Level Constants (Fixed):**

| Taxonomy | Purpose | Customizable? |
|----------|---------|---------------|
| Primitive Namespaces | Module organization | No - infrastructure |
| Primitive Categories | Grouping and routing | No - infrastructure |
| SLO Targets | Performance contracts | No - infrastructure |

**User-Defined Extensions:**

Users extend the primitive catalog by registering **custom primitives** via the marketplace or catalog:

```yaml
# config/primitives/custom/crm.yaml
namespace: crm
category: domain
slo_p95_ms: 50
primitives:
  - name: crm.calculate_lead_score
    description: "Compute lead qualification score"
    input_schema:
      lead_id: {type: UUID, required: true}
    output_schema:
      score: {type: int}
      tier: {type: str}  # References TierRegistry
```

**Domain Taxonomy Reference:**

For user-customizable taxonomies in primitive inputs/outputs (e.g., customer tiers, status codes), see:
- **SYS-100 §8.7** - Polymorphic Taxonomy Principle
- **MOD-001 §4** - Registry Pattern

> **Example:** A `crm.calculate_lead_score` primitive outputs a `tier` field that references `TierRegistry`, allowing users to define their own tier classifications.

<!-- end: normative -->

### 3.7 Reflex Arc Integration

<!-- begin: normative -->

Per REF-002 §3.3, primitives serve as the **motor output** of reflex arcs—the action execution layer. PCONF-001 primitives participate in reflex arcs as:

#### 3.7.1 Primitive Role in Reflex Arcs

| Role | Description | Binding |
|------|-------------|---------|
| **Action Executor** | Executes domain logic when reflex fires | `reflex.action.primitive` |
| **Event Emitter** | Signals completion via `events_emitted` | Cascade trigger for downstream arcs |
| **Context Consumer** | Receives arc context for tracing | `correlation_id`, `tenant_id`, `timestamp` |

#### 3.7.2 Arc Binding Requirements

Primitives defined in PCONF-001 MUST:

1. **Be Reflex-Bindable**: Primitives referenced by `reflex.action.primitive` in RCONF-001 are arc executors
2. **Declare Event Outputs**: `events_emitted` field lists ECONF-001 events for cascade propagation
3. **Accept Mapped Payloads**: Inputs accept JMESPath-transformed payloads from reflex `payload_map`
4. **Propagate Context**: Execution context flows to emitted events

#### 3.7.3 Interoperability Matrix

```yaml
# PCONF-001 primitives referenced by reflex arcs
arc_action_primitives:
  scheduler:
    - sched.task.enqueue       # RCONF-SCH-001 → TaskFailedRetryReflex
    - sched.circuit.reset      # RCONF-SCH-005 → CircuitCloseReflex
    - sched.dlq.retry          # DLQ management arc
  cognition:
    - cognition.session.create # COG-RCA-001 → CreateSessionReflex
    - cognition.graph.add_node # Graph building arc
    - cognition.validate_root_cause # COG-RCA-003 → DetectRootCauseReflex
  risk:
    - risk.calculate_rpn       # RCONF-RISK-001 → RPNRecalculationReflex
    - risk.update_level        # RCONF-RISK-002 → LevelChangeReflex
    - task.create              # RCONF-RISK-003 → TaskAutoCreateReflex

arc_emitting_primitives:
  # Primitives with events_emitted that trigger cascade arcs
  - primitive: sched.task.enqueue
    events_emitted: [sched.task.enqueued]
    cascade_reflex: GovernancePreflightReflex
  - primitive: cognition.session.create
    events_emitted: [cognition.session.started]
    cascade_reflex: [COG-RCA-002, AuditLogReflex]
```

#### 3.7.4 Pure vs Impure Primitives in Arcs

| Primitive Type | Arc Role | SLO Impact |
|----------------|----------|------------|
| **Pure** (`pure: true`) | Read-only arc steps (queries, calculations) | Faster, no side effects |
| **Impure** (`pure: false`) | State-changing arc steps (creates, updates) | Transactional, requires audit |

**Reference:** REF-002 §3.3 for concept, RCONF-001 §3.8 for implementation.

<!-- end: normative -->

---

## Section 4: Standard Library Primitives (stdlib.*)

### 4.1 String Utilities

```yaml
# standards/primitives/stdlib/strings.yaml
namespace: stdlib
category: stdlib
slo_p95_ms: 10

primitives:
  - name: stdlib.strings.format
    description: "Format string with template variables"
    version: "1.0.0"
    input_schema:
      template:
        type: str
        required: true
        description: "Template string with {variable} placeholders"
      variables:
        type: dict
        required: true
        description: "Variable key-value pairs"
    output_schema:
      result:
        type: str
        description: "Formatted string"
      variables_used:
        type: list[str]
        description: "Variables that were substituted"

  - name: stdlib.strings.validate_pattern
    description: "Validate string against regex pattern"
    version: "1.0.0"
    input_schema:
      value:
        type: str
        required: true
      pattern:
        type: str
        required: true
        description: "Regex pattern"
      flags:
        type: list[str]
        default: []
        description: "Regex flags (IGNORECASE, MULTILINE, etc.)"
    output_schema:
      is_valid:
        type: bool
      match_groups:
        type: list[str]
        nullable: true
```

### 4.2 Collection Utilities

```yaml
# standards/primitives/stdlib/collections.yaml
namespace: stdlib
category: stdlib
slo_p95_ms: 10

primitives:
  - name: stdlib.collections.filter_rows
    description: "Filter list of dicts by predicate"
    version: "1.0.0"
    input_schema:
      rows:
        type: list[dict]
        required: true
      predicate:
        type: str
        required: true
        description: "Python expression evaluated per row"
    output_schema:
      filtered:
        type: list[dict]
      count:
        type: int

  - name: stdlib.collections.transform
    description: "Transform list items using expression"
    version: "1.0.0"
    input_schema:
      items:
        type: list
        required: true
      expression:
        type: str
        required: true
        description: "Python expression with 'item' variable"
    output_schema:
      transformed:
        type: list
      count:
        type: int

  - name: stdlib.collections.aggregate
    description: "Aggregate list values"
    version: "1.0.0"
    input_schema:
      values:
        type: list[float | int]
        required: true
      operation:
        type: str
        required: true
        choices: [sum, avg, min, max, count, median]
    output_schema:
      result:
        type: float
      operation:
        type: str
```

### 4.3 Date/Time Utilities

```yaml
# standards/primitives/stdlib/dates.yaml
namespace: stdlib
category: stdlib
slo_p95_ms: 10

primitives:
  - name: stdlib.dates.parse
    description: "Parse date string to ISO format"
    version: "1.0.0"
    input_schema:
      value:
        type: str
        required: true
      format:
        type: str
        default: "auto"
        description: "strptime format or 'auto' for detection"
      timezone:
        type: str
        default: "UTC"
    output_schema:
      iso_string:
        type: str
        format: datetime
      timestamp:
        type: float
      timezone:
        type: str

  - name: stdlib.dates.add_duration
    description: "Add duration to datetime"
    version: "1.0.0"
    input_schema:
      datetime:
        type: str
        required: true
        format: datetime
      days:
        type: int
        default: 0
      hours:
        type: int
        default: 0
      minutes:
        type: int
        default: 0
      seconds:
        type: int
        default: 0
    output_schema:
      result:
        type: str
        format: datetime
      original:
        type: str
        format: datetime

  - name: stdlib.dates.difference
    description: "Calculate difference between datetimes"
    version: "1.0.0"
    input_schema:
      start:
        type: str
        required: true
        format: datetime
      end:
        type: str
        required: true
        format: datetime
      unit:
        type: str
        default: "seconds"
        choices: [seconds, minutes, hours, days]
    output_schema:
      difference:
        type: float
      unit:
        type: str
```

---

## Section 5: Event Primitives (stdlib/event.*)

### 5.1 Event Emit Primitive

```yaml
# standards/primitives/stdlib/event.yaml
namespace: stdlib.event
category: stdlib
slo_p95_ms: 15

primitives:
  - name: event.emit
    description: "Emit event to Cortex bus"
    version: "1.0.0"
    class: EmitEventPrimitive
    module: syn.events.primitives
    compliance:
      - EVT-002 §10.2
      - EVT-001 §5
      - PRM-001 §5

    input_schema:
      event_name:
        type: str
        required: true
        pattern: "^[a-z][a-z0-9_]*(\\.[a-z][a-z0-9_]*){2,4}$"
        description: "Event name (namespace.entity.action)"
      payload:
        type: dict
        required: true
        description: "Event payload matching event schema"
      correlation_id:
        type: UUID
        nullable: true
        description: "Correlation ID (auto-generated if null)"
      parent_id:
        type: UUID
        nullable: true
        description: "Parent correlation ID for causality"
      runtime_params:
        type: dict
        nullable: true
        description: "Runtime parameter overrides"

    output_schema:
      event_id:
        type: UUID
        description: "Unique event identifier"
      correlation_id:
        type: UUID
        description: "Correlation chain ID"
      event_name:
        type: str
      timestamp:
        type: str
        format: datetime
      schema_version:
        type: str
      queued:
        type: bool
        description: "Whether event was queued for async processing"

    context_fields_used:
      - correlation_id
      - tenant_id
      - user_id
      - source
```

### 5.2 Event Register Primitive

```yaml
  - name: event.register
    description: "Register new event type in registry"
    version: "1.0.0"
    class: RegisterEventPrimitive
    module: syn.events.primitives
    slo_p95_ms: 25
    compliance:
      - EVT-002 §10.3
      - PRM-001 §5

    input_schema:
      event_name:
        type: str
        required: true
        pattern: "^[a-z][a-z0-9_]*(\\.[a-z][a-z0-9_]*){2,4}$"
      category:
        type: str
        required: true
        choices: [security, identity, tenant, system, domain, custom]
      description:
        type: str
        required: true
      payload_schema:
        type: dict
        required: true
        description: "JSON Schema for event payload"
      schema_version:
        type: str
        default: "1.0.0"
        pattern: "^\\d+\\.\\d+\\.\\d+$"
      requires_audit:
        type: bool
        default: false
      default_priority:
        type: int
        default: 5
        min: 1
        max: 10
      default_ttl_seconds:
        type: int
        default: 86400
        min: 60
        max: 2592000

    output_schema:
      registration_id:
        type: UUID
      event_name:
        type: str
      schema_version:
        type: str
      status:
        type: str
        choices: [created, updated, unchanged]
      created:
        type: bool

    context_fields_used:
      - tenant_id
      - user_id
```

---

## Section 6: Forms Primitives (catalog/forms.*)

### 6.1 Form Validation Primitives

```yaml
# standards/primitives/catalog/forms/validation.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.validation
slo_p95_ms: 30

primitives:
  - name: forms.validate_data
    description: "Validate form data against JSON Schema"
    version: "1.0.0"
    compliance:
      - FORM-001 §6
      - PRM-001 §5

    input_schema:
      schema_id:
        type: int
        required: true
        description: "FormSchemaVersion ID"
      data:
        type: dict
        required: true
        description: "Form data to validate"

    output_schema:
      is_valid:
        type: bool
        description: "Validation result"
      errors:
        type: list[str]
        description: "Validation error messages"
      schema_id:
        type: str
      schema_slug:
        type: str
      schema_version:
        type: int
      field_states:
        type: dict
        description: "Conditional logic evaluation results"
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id

    raises:
      - ValidationError: "schema_id parameter is required"
      - ValidationError: "FormSchemaVersion {schema_id} not found"

  - name: forms.validate_choice
    description: "Validate user selection against allowed choices"
    version: "1.0.0"
    compliance:
      - FORM-001 §5.4
      - PRM-001 §5

    input_schema:
      value:
        type: str | list
        required: true
        description: "Selected value(s)"
      options:
        type: list[dict]
        required: true
        description: "Allowed options [{value, label}, ...]"
      multiple:
        type: bool
        default: false
        description: "Multi-select mode"
      min_selections:
        type: int
        nullable: true
      max_selections:
        type: int
        nullable: true

    output_schema:
      is_valid:
        type: bool
      errors:
        type: list[str]
```

### 6.2 Form Submission Primitives

```yaml
# standards/primitives/catalog/forms/submission.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.submission
slo_p95_ms: 50

primitives:
  - name: forms.submit_instance
    description: "Submit form instance with validation"
    version: "1.0.0"
    compliance:
      - FORM-001 §8
      - PRM-001 §5

    input_schema:
      schema_id:
        type: int
        required: true
        description: "FormSchemaVersion ID"
      data:
        type: dict
        required: true
        description: "Form submission data"
      user_id:
        type: int
        nullable: true
        description: "Submitting user ID"
      draft_key:
        type: str
        nullable: true
        description: "Draft key if converting from draft"

    output_schema:
      instance_id:
        type: int
        description: "Created FormInstance ID"
      status:
        type: str
        choices: [draft, submitted, approved, rejected]
      is_valid:
        type: bool
      validation_errors:
        type: list[str]
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id

    side_effects:
      - "Creates FormInstance record"
      - "Deletes FormDraft if draft_key provided"
      - "Emits forms.instance.created event"

  - name: forms.save_draft
    description: "Save form draft for autosave"
    version: "1.0.0"
    compliance:
      - FORM-001 §8.3
      - PRM-001 §5

    input_schema:
      schema_id:
        type: int
        required: true
      data:
        type: dict
        required: true
      user_id:
        type: int
        required: true
      draft_key:
        type: str
        required: true
        description: "User-defined draft identifier"

    output_schema:
      draft_id:
        type: int
      updated:
        type: bool
        description: "True if existing draft was updated"
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id

    side_effects:
      - "Creates or updates FormDraft record"
      - "Emits forms.draft.saved event"
```

### 6.3 Form Approval Primitives

```yaml
# standards/primitives/catalog/forms/approval.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.approval
slo_p95_ms: 100

primitives:
  - name: forms.approve_instance
    description: "Approve form instance and create Binder document"
    version: "1.0.0"
    compliance:
      - FORM-001 §8.4
      - BIND-001 §5
      - PRM-001 §5

    input_schema:
      instance_id:
        type: int
        required: true
      approver_id:
        type: int
        nullable: true
        description: "Approving user ID"
      comments:
        type: str
        nullable: true
        description: "Approval comments"

    output_schema:
      instance_id:
        type: int
      status:
        type: str
        value: "approved"
      binder_document_id:
        type: str
        description: "Created Binder document ID"
      signature_id:
        type: int
        nullable: true
        description: "Created signature ID"
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id

    side_effects:
      - "Updates FormInstance status to 'approved'"
      - "Creates BinderDocument record"
      - "Creates BinderSignature record"
      - "Emits forms.instance.approved event"

    raises:
      - ValueError: "Cannot approve invalid form instance"

  - name: forms.reject_instance
    description: "Reject form instance with reason"
    version: "1.0.0"
    compliance:
      - FORM-001 §8.4
      - PRM-001 §5

    input_schema:
      instance_id:
        type: int
        required: true
      reviewer_id:
        type: int
        nullable: true
      reason:
        type: str
        required: true
        min_length: 1
        description: "Rejection reason"

    output_schema:
      instance_id:
        type: int
      status:
        type: str
        value: "rejected"
      reason:
        type: str
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id

    side_effects:
      - "Updates FormInstance status to 'rejected'"
      - "Creates ChangeControlLog entry"
      - "Emits forms.instance.rejected event"
```

### 6.4 Form Export Primitives

```yaml
# standards/primitives/catalog/forms/export.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.export
slo_p95_ms: 200

primitives:
  - name: forms.export_instance
    description: "Export form instance to specified format"
    version: "1.0.0"
    compliance:
      - FORM-001 §11
      - PRM-001 §5

    input_schema:
      instance_id:
        type: int
        required: true
      format:
        type: str
        required: true
        choices: [pdf, json, excel, csv]
        description: "Export format"
      options:
        type: dict
        default: {}
        description: "Format-specific options"

    output_schema:
      content:
        type: bytes
        description: "Exported file content"
      content_type:
        type: str
        description: "MIME type"
      filename:
        type: str
        description: "Suggested filename"
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id

    raises:
      - ValueError: "Unsupported export format: {format}"
```

### 6.5 Form Template Primitives

```yaml
# standards/primitives/catalog/forms/template.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.template
slo_p95_ms: 50

primitives:
  - name: forms.template.create
    description: "Create form template from schema"
    version: "1.0.0"
    compliance:
      - FORM-001 §10
      - PRM-001 §5

    input_schema:
      name:
        type: str
        required: true
        description: "Template display name"
      code:
        type: str
        required: true
        description: "Unique code per tenant"
      form_type_id:
        type: int
        required: true
        description: "FormTypeRegistry ID"
      schema_id:
        type: int
        required: true
        description: "FormSchemaVersion ID"
      description:
        type: str
        nullable: true
      default_assignee_role:
        type: str
        nullable: true
      notification_config:
        type: dict
        default: {}

    output_schema:
      template_id:
        type: int
        description: "Created FormTemplate ID"
      template_code:
        type: str
      is_published:
        type: bool
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id
      - user

    side_effects:
      - "Creates FormTemplate record"
      - "Emits forms.template.created event"

  - name: forms.template.publish
    description: "Publish template for use"
    version: "1.0.0"
    compliance:
      - FORM-001 §10
      - PRM-001 §5

    input_schema:
      template_id:
        type: int
        required: true

    output_schema:
      template_id:
        type: int
      is_published:
        type: bool
        value: true
      published_at:
        type: datetime
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - user

    side_effects:
      - "Updates FormTemplate is_published=true"
      - "Sets published_at timestamp"
      - "Emits forms.template.published event"

  - name: forms.template.upgrade_schema
    description: "Upgrade template to new schema version"
    version: "1.0.0"
    compliance:
      - FORM-001 §10.3
      - PRM-001 §5

    input_schema:
      template_id:
        type: int
        required: true
      new_schema_id:
        type: int
        required: true
      migration_strategy:
        type: str
        default: "preserve"
        choices: [preserve, migrate, reject]

    output_schema:
      template_id:
        type: int
      old_schema_version:
        type: int
      new_schema_version:
        type: int
      migration_applied:
        type: bool
      correlation_id:
        type: str

    side_effects:
      - "Updates FormTemplate.current_schema"
      - "Optionally migrates existing instances"
      - "Emits forms.template.schema_upgraded event"
```

### 6.6 Form Assignment Primitives

```yaml
# standards/primitives/catalog/forms/assignment.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.assignment
slo_p95_ms: 50

primitives:
  - name: forms.assignment.create
    description: "Create form assignment for user"
    version: "1.0.0"
    compliance:
      - FORM-001 §11
      - PRM-001 §5

    input_schema:
      template_id:
        type: int
        required: true
        description: "FormTemplate ID"
      assigned_to_id:
        type: int
        required: true
        description: "User ID to assign to"
      due_date:
        type: datetime
        nullable: true
        description: "Due date (uses type default if null)"
      priority:
        type: str
        default: "normal"
        choices: [low, normal, high, urgent]
      context:
        type: dict
        default: {}
        description: "Assignment context metadata"

    output_schema:
      assignment_id:
        type: int
      status:
        type: str
        value: "assigned"
      due_date:
        type: datetime
      form_instance_id:
        type: int
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id
      - user

    side_effects:
      - "Creates FormAssignment record"
      - "Creates FormInstance in draft status"
      - "Emits forms.assignment.created event"

  - name: forms.assignment.accept
    description: "Accept assignment"
    version: "1.0.0"
    compliance:
      - FORM-001 §11.2
      - PRM-001 §5

    input_schema:
      assignment_id:
        type: int
        required: true

    output_schema:
      assignment_id:
        type: int
      status:
        type: str
        value: "accepted"
      accepted_at:
        type: datetime
      correlation_id:
        type: str

    side_effects:
      - "Updates FormAssignment status to 'accepted'"
      - "Emits forms.assignment.accepted event"

  - name: forms.assignment.start
    description: "Start working on assignment"
    version: "1.0.0"
    compliance:
      - FORM-001 §11.2
      - PRM-001 §5

    input_schema:
      assignment_id:
        type: int
        required: true

    output_schema:
      assignment_id:
        type: int
      status:
        type: str
        value: "in_progress"
      started_at:
        type: datetime
      form_instance_id:
        type: int
      correlation_id:
        type: str

    side_effects:
      - "Updates FormAssignment status to 'in_progress'"
      - "Sets started_at timestamp"
      - "Emits forms.assignment.started event"

  - name: forms.assignment.complete
    description: "Complete assignment after form submission"
    version: "1.0.0"
    compliance:
      - FORM-001 §11.4
      - PRM-001 §5

    input_schema:
      assignment_id:
        type: int
        required: true
      completion_notes:
        type: str
        nullable: true

    output_schema:
      assignment_id:
        type: int
      status:
        type: str
        value: "completed"
      completed_at:
        type: datetime
      was_overdue:
        type: bool
      correlation_id:
        type: str

    raises:
      - ValueError: "Form must be submitted before completing assignment"

    side_effects:
      - "Updates FormAssignment status to 'completed'"
      - "Sets completed_at timestamp"
      - "Emits forms.assignment.completed event"
```

### 6.7 Form Schedule Primitives

```yaml
# standards/primitives/catalog/forms/schedule.yaml
namespace: catalog.forms
category: catalog
module: syn.forms.primitives.schedule
slo_p95_ms: 50

primitives:
  - name: forms.schedule.create
    description: "Create recurring form schedule"
    version: "1.0.0"
    compliance:
      - FORM-001 §12
      - PRM-001 §5

    input_schema:
      name:
        type: str
        required: true
      code:
        type: str
        required: true
      template_id:
        type: int
        required: true
      schedule_type:
        type: str
        required: true
        choices: [daily, weekly, monthly, quarterly, annual, cron]
      cron_expression:
        type: str
        nullable: true
        description: "Required if schedule_type is 'cron'"
      timezone:
        type: str
        default: "UTC"
      assignee_type:
        type: str
        required: true
        choices: [user, role, rotation, dynamic]
      assignee_config:
        type: dict
        required: true
      start_date:
        type: date
        required: true
      end_date:
        type: date
        nullable: true

    output_schema:
      schedule_id:
        type: int
      schedule_code:
        type: str
      next_run_at:
        type: datetime
      is_active:
        type: bool
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id
      - user

    side_effects:
      - "Creates FormSchedule record"
      - "Calculates initial next_run_at"
      - "Emits forms.schedule.created event"

  - name: forms.schedule.pause
    description: "Pause active schedule"
    version: "1.0.0"
    compliance:
      - FORM-001 §12
      - PRM-001 §5

    input_schema:
      schedule_id:
        type: int
        required: true
      reason:
        type: str
        nullable: true

    output_schema:
      schedule_id:
        type: int
      is_active:
        type: bool
        value: false
      correlation_id:
        type: str

    side_effects:
      - "Sets FormSchedule is_active=false"
      - "Emits forms.schedule.paused event"

  - name: forms.schedule.resume
    description: "Resume paused schedule"
    version: "1.0.0"
    compliance:
      - FORM-001 §12
      - PRM-001 §5

    input_schema:
      schedule_id:
        type: int
        required: true

    output_schema:
      schedule_id:
        type: int
      is_active:
        type: bool
        value: true
      next_run_at:
        type: datetime
      correlation_id:
        type: str

    side_effects:
      - "Sets FormSchedule is_active=true"
      - "Recalculates next_run_at"
      - "Emits forms.schedule.resumed event"

  - name: forms.schedule.execute
    description: "Execute schedule and create assignments"
    version: "1.0.0"
    compliance:
      - FORM-001 §12.4
      - PRM-001 §5

    input_schema:
      schedule_id:
        type: int
        required: true

    output_schema:
      schedule_id:
        type: int
      assignment_count:
        type: int
      assignment_ids:
        type: list[int]
      next_run_at:
        type: datetime
      correlation_id:
        type: str

    side_effects:
      - "Resolves assignees based on configuration"
      - "Creates FormAssignment records"
      - "Updates schedule.last_run_at and next_run_at"
      - "Emits forms.schedule.executed event"

    raises:
      - ValueError: "Schedule is not active"
      - ValueError: "No assignees resolved for schedule"
```

---

## Section 7: Binder Primitives (catalog/binder.*)

### 7.1 Document Lifecycle Enums

```yaml
# standards/primitives/catalog/binder/lifecycle.yaml
namespace: catalog.binder
category: catalog
module: syn.binder.primitives

enums:
  - name: DocumentLifecycle
    description: "Document lifecycle states"
    compliance:
      - BIND-001 §3.1
    values:
      DRAFT:
        value: "draft"
        description: "Initial authoring state"
      REVIEW:
        value: "review"
        description: "Under review"
      APPROVED:
        value: "approved"
        description: "Approved and effective"
      SUPERSEDED:
        value: "superseded"
        description: "Replaced by newer version"
      OBSOLETE:
        value: "obsolete"
        description: "No longer valid"
      ARCHIVED:
        value: "archived"
        description: "Retained for records"
      REJECTED:
        value: "rejected"
        description: "Review rejected"
    methods:
      - name: editable_states
        returns: "[DRAFT, REVIEW, REJECTED]"
        description: "States allowing content edits"
      - name: active_states
        returns: "[DRAFT, REVIEW, APPROVED]"
        description: "States considered active"
      - name: terminal_states
        returns: "[SUPERSEDED, OBSOLETE, ARCHIVED]"
        description: "Final lifecycle states"

  - name: SignatureMeaning
    description: "Electronic signature meanings per 21 CFR Part 11"
    compliance:
      - BIND-001 §6
      - 21 CFR Part 11 §11.50
    values:
      AUTHORSHIP:
        value: "authorship"
        description: "I authored this document"
      REVIEW:
        value: "review"
        description: "I have reviewed this document"
      APPROVAL:
        value: "approval"
        description: "I approve this document"
      ACKNOWLEDGMENT:
        value: "acknowledgment"
        description: "I acknowledge receipt/understanding"
      WITNESS:
        value: "witness"
        description: "I witnessed this signature"
      VERIFICATION:
        value: "verification"
        description: "I verified the contents"

  - name: DocumentType
    description: "Controlled document types"
    compliance:
      - BIND-001 §3.4
    values:
      - POLICY
      - SOP
      - WORK_INSTRUCTION
      - FORM
      - SPECIFICATION
      - PROTOCOL
      - REPORT
      - TRAINING_MATERIAL
      - COMPETENCY_RECORD
      - SUBMISSION
      - CERTIFICATE
      - DIAGRAM
      - SCHEMA

  - name: SignerRole
    description: "Document signer roles"
    values:
      - AUTHOR
      - REVIEWER
      - APPROVER
      - OWNER
      - WITNESS
      - TRAINEE
      - TRAINER
```

### 7.2 Version Primitive

```yaml
# standards/primitives/catalog/binder/versioning.yaml
namespace: catalog.binder
category: catalog
module: syn.binder.primitives

dataclasses:
  - name: DocumentVersion
    description: "Semantic version primitive for documents"
    compliance:
      - BIND-001 §4.1
      - PRM-001 §5
    pattern: "^(\\d+)\\.(\\d+)(?:\\.(\\d+))?(?:-(.+))?$"
    format: "MAJOR.MINOR[.PATCH][-SUFFIX]"
    examples:
      - "1.0"
      - "2.1.3"
      - "3.0.0-beta"

    fields:
      major:
        type: int
        description: "Major version (breaking changes)"
      minor:
        type: int
        description: "Minor version (new features)"
      patch:
        type: int
        default: 0
        description: "Patch version (bug fixes)"
      suffix:
        type: str
        nullable: true
        description: "Pre-release suffix (e.g., 'beta', 'rc1')"

    methods:
      - name: parse
        signature: "(cls, version_str: str) -> DocumentVersion"
        description: "Parse version string to DocumentVersion"
      - name: increment_major
        signature: "(self) -> DocumentVersion"
        description: "Return new version with incremented major"
      - name: increment_minor
        signature: "(self) -> DocumentVersion"
        description: "Return new version with incremented minor"
      - name: increment_patch
        signature: "(self) -> DocumentVersion"
        description: "Return new version with incremented patch"
      - name: __str__
        returns: "MAJOR.MINOR[.PATCH][-SUFFIX]"
      - name: __lt__
        description: "Compare versions for sorting"

  - name: LifecycleTransition
    description: "Valid state transition specification"
    compliance:
      - BIND-001 §3.3

    fields:
      from_state:
        type: DocumentLifecycle
        required: true
      to_state:
        type: DocumentLifecycle
        required: true
      required_signatures:
        type: list[SignerRole]
        default: []
        description: "Signatures required for transition"
      required_permissions:
        type: list[str]
        default: []
        description: "Permissions required for transition"
      audit_event:
        type: str
        required: true
        description: "Event emitted on transition"
```

### 7.3 Document Integrity Primitives

```yaml
# standards/primitives/catalog/binder/integrity.yaml
namespace: catalog.binder
category: catalog
module: syn.binder.primitives.integrity
slo_p95_ms: 50

primitives:
  - name: binder.compute_hash
    description: "Compute SHA-256 hash of document content"
    version: "1.0.0"
    compliance:
      - BIND-001 §5.2
      - PRM-001 §5

    input_schema:
      content:
        type: str | bytes
        required: true
        description: "Document content"
      include_metadata:
        type: bool
        default: false
        description: "Include metadata in hash"
      metadata:
        type: dict
        nullable: true
        description: "Metadata to include if include_metadata=true"

    output_schema:
      hash:
        type: str
        description: "SHA-256 hex digest"
      algorithm:
        type: str
        value: "sha256"
      content_length:
        type: int

  - name: binder.verify_chain
    description: "Verify document hash chain integrity"
    version: "1.0.0"
    compliance:
      - BIND-001 §5.3
      - PRM-001 §5

    input_schema:
      document_id:
        type: str
        required: true
        description: "Document identifier"

    output_schema:
      is_valid:
        type: bool
        description: "Chain integrity status"
      versions_checked:
        type: int
        description: "Number of versions verified"
      failures:
        type: list[dict]
        description: "List of integrity failures"
      correlation_id:
        type: str

    context_fields_used:
      - correlation_id
      - tenant_id

    side_effects:
      - "Emits binder.integrity.verified or binder.integrity.violation event"
```

---

## Section 8: Federation Primitives (stdlib/federation.*)

### 8.1 Consent Verification Primitive

```yaml
# standards/primitives/stdlib/federation/consent.yaml
namespace: stdlib.federation
category: stdlib
module: syn.federation.primitives
slo_p95_ms: 5

primitives:
  - name: federation.consent.verify
    description: "Verify consent for cross-instance operation"
    version: "1.0.0"
    class: ConsentVerifyPrimitive
    compliance:
      - FED-002 §6.2
      - FED-001 §4.4
      - PRM-001 §5

    input_schema:
      tenant_id:
        type: UUID
        required: true
        description: "Tenant requesting operation"
      operation:
        type: str
        required: true
        pattern: "^(emit|receive)$"
        description: "Operation type"

    output_schema:
      authorized:
        type: bool
        description: "Whether operation is authorized"
      consent_scope:
        type: str
        nullable: true
        description: "Scope of consent if authorized"
      reason:
        type: str
        nullable: true
        description: "Reason if not authorized"

    context_fields_used:
      - correlation_id
      - tenant_id
```

### 8.2 Pattern Operations Primitives

```yaml
# standards/primitives/stdlib/federation/pattern.yaml
namespace: stdlib.federation
category: stdlib
module: syn.federation.primitives
slo_p95_ms: 50

primitives:
  - name: federation.pattern.emit
    description: "Emit reflex pattern to federation network"
    version: "1.0.0"
    class: PatternEmitPrimitive
    slo_p95_ms: 20
    compliance:
      - FED-002 §6.3
      - FED-001 §7
      - PRM-001 §5

    input_schema:
      reflex_id:
        type: UUID
        required: true
        description: "Local reflex to emit as pattern"
      tenant_id:
        type: UUID
        required: true
        description: "Emitting tenant"

    output_schema:
      emitted:
        type: bool
        description: "Whether pattern was emitted"
      pattern_id:
        type: UUID
        nullable: true
        description: "Generated pattern ID if emitted"
      reason:
        type: str
        nullable: true
        description: "Reason if not emitted"

    context_fields_used:
      - correlation_id
      - tenant_id
      - source

    side_effects:
      - "Creates FederatedPattern record"
      - "Broadcasts pattern to trusted instances"

  - name: federation.pattern.deploy
    description: "Deploy received pattern as local reflex"
    version: "1.0.0"
    class: PatternDeployPrimitive
    slo_p95_ms: 50
    compliance:
      - FED-002 §6.5
      - FED-001 §8.4
      - PRM-001 §5

    input_schema:
      pattern_id:
        type: UUID
        required: true
        description: "Pattern to deploy"

    output_schema:
      deployed:
        type: bool
        description: "Whether pattern was deployed"
      reflex_id:
        type: UUID
        nullable: true
        description: "Created reflex ID if deployed"
      reason:
        type: str
        nullable: true
        description: "Reason if not deployed"

    context_fields_used:
      - correlation_id
      - tenant_id

    side_effects:
      - "Creates GovernanceRule from pattern"
      - "Creates NeuralLink connections"
      - "Emits governance.rule.created event"
```

### 8.3 Trust Query Primitive

```yaml
# standards/primitives/stdlib/federation/trust.yaml
namespace: stdlib.federation
category: stdlib
module: syn.federation.primitives
slo_p95_ms: 5

primitives:
  - name: federation.trust.query
    description: "Query trust status for remote instance"
    version: "1.0.0"
    class: TrustQueryPrimitive
    compliance:
      - FED-002 §6.4
      - FED-001 §6
      - PRM-001 §5

    input_schema:
      remote_instance_id:
        type: str
        required: true
        description: "Remote instance identifier"

    output_schema:
      found:
        type: bool
        description: "Whether instance is known"
      trust_score:
        type: float
        nullable: true
        min: 0.0
        max: 1.0
        description: "Trust score (0-1)"
      trust_status:
        type: str
        nullable: true
        choices: [trusted, untrusted, pending, revoked]
      patterns_received:
        type: int
        nullable: true
        description: "Total patterns received from instance"
      patterns_successful:
        type: int
        nullable: true
        description: "Patterns successfully applied"
      patterns_failed:
        type: int
        nullable: true
        description: "Patterns that failed application"

    context_fields_used:
      - tenant_id
```

---

## Section 9: ERM Primitives

### 9.1 ERM Primitive Overview

Per ERM-002 §6, ERM primitives provide atomic operations for external relationship management:

| Primitive | Namespace | SLO (p95) | Events Emitted |
|-----------|-----------|-----------|----------------|
| erm.party.register | catalog/erm | ≤30ms | erm.party.created |
| erm.party.update | catalog/erm | ≤25ms | erm.party.updated |
| erm.contact.add | catalog/erm | ≤25ms | erm.contact.created |
| erm.interaction.log | catalog/erm | ≤30ms | erm.interaction.logged |
| erm.health.compute | catalog/erm | ≤50ms | erm.health.recalculated |
| erm.party.search | catalog/erm | ≤40ms | - |

### 9.2 Party Registration Primitive

```yaml
# standards/primitives/erm/party_register.yaml
primitive:
  name: erm.party.register
  namespace: catalog/erm
  module: syn.erm.primitives.party
  slo_ms: 30

  input_schema:
    type: object
    required: [name, party_type_code]
    properties:
      name: {type: string, maxLength: 255}
      party_type_code: {type: string, maxLength: 50}
      tier_code: {type: string, default: "standard"}
      status_code: {type: string, default: "prospect"}
      external_id: {type: string, nullable: true}
      owner_domain_id: {type: string, format: uuid, nullable: true}

  output_schema:
    type: object
    properties:
      party_id: {type: string, format: uuid}
      correlation_id: {type: string, format: uuid}

  events_emitted: [erm.party.created]
```

### 9.3 Interaction Logging Primitive

```yaml
# standards/primitives/erm/interaction_log.yaml
primitive:
  name: erm.interaction.log
  namespace: catalog/erm
  module: syn.erm.primitives.interaction
  slo_ms: 30

  input_schema:
    type: object
    required: [party_id, interaction_type_code, occurred_at, summary]
    properties:
      party_id: {type: string, format: uuid}
      contact_id: {type: string, format: uuid, nullable: true}
      interaction_type_code: {type: string, maxLength: 50}
      channel: {type: string, enum: [in_person, phone, video, email, portal]}
      direction: {type: string, enum: [inbound, outbound]}
      occurred_at: {type: string, format: date-time}
      summary: {type: string}
      outcome_code: {type: string, default: "neutral"}
      sentiment_code: {type: string, nullable: true}
      next_action: {type: string, nullable: true}
      next_action_due: {type: string, format: date-time, nullable: true}

  output_schema:
    type: object
    properties:
      interaction_id: {type: string, format: uuid}
      party_id: {type: string, format: uuid}
      health_score_updated: {type: boolean}

  events_emitted:
    - erm.interaction.logged
    - erm.interaction.follow_up_required  # if next_action provided
```

**Reference:** ERM-002 §6 for complete primitive specifications

---

## Section 10: Task Primitives (catalog/task.*)

### 10.1 Task Lifecycle Primitives

```yaml
# standards/primitives/catalog/task/lifecycle.yaml
primitives:
  - name: task.validate_status_transition
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Validate task status transitions per TASK-001 §7"
    doc: |
      Validates that a task status transition is allowed based on:
      - Current status → New status transition rules
      - Terminal state restrictions
      Does NOT perform database operations (pure function).

    input:
      current_status: {type: str, required: true}
      new_status: {type: str, required: true}
      task_type: {type: str, required: false}

    output:
      valid: {type: bool}
      reason: {type: str, nullable: true}

    performance:
      slo_p95: 5ms
      complexity: O(1)

  - name: task.validate_due_date
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Validate task due date per TASK-001 §7.2"
    doc: |
      Validates due date constraints:
      - Due date must be in future (for new tasks)
      - Due date must be after start date (if set)
      Pure function, no database access.

    input:
      due_date: {type: datetime, required: true}
      start_date: {type: datetime, nullable: true}
      allow_past: {type: bool, default: false}

    output:
      valid: {type: bool}
      reason: {type: str, nullable: true}

    performance:
      slo_p95: 2ms
      complexity: O(1)
```

### 10.2 Task Blocking Primitives

```yaml
# standards/primitives/catalog/task/blocking.yaml
primitives:
  - name: task.check_blocking_dependencies
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Check if task has incomplete blocking dependencies per TASK-001 §18.4.1"
    doc: |
      Given a list of linked tasks with their statuses, determines
      if any blocking links prevent task completion.
      Pure function that takes pre-fetched link data.

    input:
      blocking_links:
        type: list
        items:
          target_task_id: {type: uuid}
          link_type: {type: str}
          target_status_is_terminal: {type: bool}

    output:
      blocked: {type: bool}
      blocking_task_ids: {type: list[uuid]}
      reason: {type: str, nullable: true}

    performance:
      slo_p95: 5ms
      complexity: O(n)  # n = number of links

  - name: task.calculate_blocking_path
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Calculate critical path of blocking dependencies"
    doc: |
      Given a task dependency graph, calculates the critical path
      of blocking dependencies. Pure function.

    input:
      task_graph:
        type: dict
        description: "Map of task_id → list of blocking task_ids"
      root_task_id: {type: uuid}

    output:
      critical_path: {type: list[uuid]}
      max_depth: {type: int}
      has_cycle: {type: bool}

    performance:
      slo_p95: 20ms
      complexity: O(V+E)  # V = vertices, E = edges
```

### 10.3 Project Primitives

```yaml
# standards/primitives/catalog/task/project.yaml
primitives:
  - name: project.calculate_progress
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Calculate project progress percentage per TASK-001 §17"
    doc: |
      Calculates project completion percentage based on task statuses.
      Pure function that takes task counts as input.

    input:
      total_tasks: {type: int, required: true}
      completed_tasks: {type: int, required: true}
      weighted: {type: bool, default: false}
      task_weights: {type: dict, nullable: true}

    output:
      percentage: {type: float}
      status: {type: str}  # on_track, at_risk, behind, complete

    performance:
      slo_p95: 3ms
      complexity: O(n) if weighted, O(1) otherwise

  - name: project.validate_dates
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Validate project date constraints"

    input:
      start_date: {type: date, nullable: true}
      target_date: {type: date, nullable: true}
      task_due_dates: {type: list[date], required: false}

    output:
      valid: {type: bool}
      warnings: {type: list[str]}  # Tasks with due dates after target

    performance:
      slo_p95: 5ms
      complexity: O(n)
```

### 10.4 Task Type Event Binding Primitives

```yaml
# standards/primitives/catalog/task/type_binding.yaml
primitives:
  - name: task.build_type_bound_payload
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Build event payload for type-bound events per TASK-001 §19.4"
    doc: |
      Merges base task payload with type-binding payload template.
      Pure function for payload construction.

    input:
      base_payload:
        type: dict
        required: true
        properties:
          task_id: {type: uuid}
          correlation_id: {type: uuid}
          task_type: {type: str}
      payload_template: {type: dict, nullable: true}
      trigger_phase: {type: str, required: true}

    output:
      merged_payload: {type: dict}
      event_source: {type: str, value: "task_type_binding"}

    performance:
      slo_p95: 2ms
      complexity: O(n)  # n = template fields
```

### 10.5 Task Snapshot Primitives

```yaml
# standards/primitives/catalog/task/snapshot.yaml
primitives:
  - name: task.create_snapshot
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Create JSON snapshot of task state per TASK-002 §6.2"
    doc: |
      Creates a serializable snapshot of task state for audit logging.
      Pure function that transforms task dict to snapshot format.

    input:
      task_dict:
        type: dict
        required: true
        description: "Task model as dictionary"
      include_relations: {type: bool, default: false}

    output:
      snapshot: {type: dict}
      timestamp: {type: datetime}
      hash: {type: str}  # SHA-256 of snapshot

    performance:
      slo_p95: 5ms
      complexity: O(n)

  - name: task.diff_snapshots
    version: "1.0.0"
    category: catalog
    layer: 7
    pure: true
    description: "Calculate diff between two task snapshots"

    input:
      before_snapshot: {type: dict, required: true}
      after_snapshot: {type: dict, required: true}

    output:
      changes:
        type: dict
        description: "Map of field → {old, new}"
      changed_fields: {type: list[str]}
      has_changes: {type: bool}

    performance:
      slo_p95: 3ms
      complexity: O(n)
```

**Reference:** TASK-001 §7 for primitive specifications, TASK-002 §7 for implementation details

---

## Section 11: SOP Primitives (catalog/sop.*)

### 11.1 Overview

SOP primitives provide pure functions for the hierarchical standards engine, handling content hashing, versioning, section numbering, notification formatting, and export filename generation.

| Primitive | Input | Output | SLO (p95) |
|-----------|-------|--------|-----------|
| `sop.compute_content_hash` | sections[] | sha256_hash | ≤5ms |
| `sop.increment_version` | current, change_type | new_version | ≤1ms |
| `sop.generate_section_numbers` | sections[] | sections_with_numbers | ≤10ms |
| `sop.format_approval_notification` | document_title, approver, stage | notification | ≤1ms |
| `sop.generate_export_filename` | document_id, version, format | filename | ≤1ms |

### 11.2 Content Hash Primitive

```yaml
primitive:
  name: sop.compute_content_hash
  namespace: catalog.sop
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Compute SHA-256 hash of document content per SOP-001 §8.3"

  input:
    sections:
      type: list[dict]
      required: true
      items:
        code: {type: str, required: true}
        content: {type: str, required: true}
        version: {type: int, required: true}

  output:
    hash: {type: str, description: "64-character hexadecimal SHA-256 hash"}

  performance:
    slo_p95: 5ms
    complexity: O(n * m)  # n sections, m average content length
```

### 11.3 Version Increment Primitive

```yaml
primitive:
  name: sop.increment_version
  namespace: catalog.sop
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Increment semantic version number per SOP-001 §8.3"

  input:
    current: {type: str, required: true, description: "Current version (e.g., '1.0')"}
    change_type: {type: str, required: false, default: "minor", enum: [major, minor]}

  output:
    version: {type: str, description: "Incremented version string"}

  performance:
    slo_p95: 1ms
    complexity: O(1)
```

### 11.4 Section Numbering Primitive

```yaml
primitive:
  name: sop.generate_section_numbers
  namespace: catalog.sop
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Generate hierarchical section numbers per SOP-001 §6.2"

  input:
    sections:
      type: list[dict]
      required: true
      items:
        id: {type: str, required: true}
        parent_id: {type: str, required: false}
        weight: {type: int, required: false, default: 0}

  output:
    sections:
      type: list[dict]
      description: "Sections with section_number populated"

  performance:
    slo_p95: 10ms
    complexity: O(n log n)  # Sort + tree traversal
```

### 11.5 Approval Notification Primitive

```yaml
primitive:
  name: sop.format_approval_notification
  namespace: catalog.sop
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Format approval request notification per SOP-001 §10.3"

  input:
    document_title: {type: str, required: true}
    approver_name: {type: str, required: true}
    stage: {type: int, required: true}
    due_date: {type: str, required: false}

  output:
    subject: {type: str, description: "Email subject line"}
    body: {type: str, description: "Email body text"}

  performance:
    slo_p95: 1ms
    complexity: O(1)
```

### 11.6 Export Filename Primitive

```yaml
primitive:
  name: sop.generate_export_filename
  namespace: catalog.sop
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Generate export filename per SOP-001 §9.2"

  input:
    document_id: {type: str, required: true, description: "Document identifier (e.g., 'SOP-001')"}
    version: {type: str, required: true, description: "Version string"}
    format: {type: str, required: true, enum: [markdown, pdf, docx, html]}
    timestamp: {type: str, required: false, description: "ISO timestamp (defaults to current date)"}

  output:
    filename: {type: str, description: "Generated filename"}

  performance:
    slo_p95: 1ms
    complexity: O(1)
```

**Reference:** SOP-001 §7 for primitive specifications, SOP-002 §7 for implementation details

---

## Section 12: Risk Primitives (catalog/risk.*)

### 12.1 Overview

Risk primitives provide pure functions for FMEA (Failure Mode and Effects Analysis) calculations per RISK-001/002. These primitives support generic risk management for system, manufacturing, and safety applications.

| Primitive | Category | SLO (p95) | Description |
|-----------|----------|-----------|-------------|
| risk.calculate_rpn | catalog | ≤5ms | Calculate RPN from F×S×D scores |
| risk.clamp_score | catalog | ≤1ms | Clamp FMEA score to [1,10] |
| risk.determine_level | catalog | ≤2ms | Map RPN to risk level |
| risk.validate_fmea_scores | catalog | ≤3ms | Validate FMEA input scores |
| risk.calculate_residual_rpn | catalog | ≤5ms | Calculate post-mitigation RPN |
| risk.format_failure_mode | catalog | ≤2ms | Format failure mode description |
| risk.evaluate_safety_classification | catalog | ≤3ms | Evaluate safety classification |

### 12.2 RPN Calculation Primitive

```yaml
primitive:
  name: risk.calculate_rpn
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Calculate Risk Priority Number (RPN) per RISK-001 §4.3"

  input:
    frequency: {type: int, required: true, min: 1, max: 10, description: "Frequency/Occurrence (1-10)"}
    severity: {type: int, required: true, min: 1, max: 10, description: "Severity/Impact (1-10)"}
    detection: {type: int, required: true, min: 1, max: 10, description: "Detection difficulty (1-10)"}

  output:
    rpn: {type: int, min: 1, max: 1000, description: "Risk Priority Number (F×S×D)"}
    level: {type: str, enum: [low, medium, high, critical], description: "Risk level"}
    formula: {type: str, description: "Calculation formula string"}

  performance:
    slo_p95: 5ms
    complexity: O(1)

  invariants:
    - "RPN = frequency × severity × detection"
    - "1 ≤ RPN ≤ 1000"
    - "All inputs clamped to [1,10]"
```

### 12.3 Score Clamping Primitive

```yaml
primitive:
  name: risk.clamp_score
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Clamp FMEA score to valid range [1,10] per RISK-001 §4.3"

  input:
    value: {type: int, required: true, description: "Score to clamp"}
    field_name: {type: str, required: false, default: "score", description: "Field name for audit"}

  output:
    clamped: {type: int, min: 1, max: 10, description: "Clamped score"}
    was_clamped: {type: bool, description: "True if value was adjusted"}
    original: {type: int, description: "Original value"}

  performance:
    slo_p95: 1ms
    complexity: O(1)
```

### 12.4 Risk Level Determination Primitive

```yaml
primitive:
  name: risk.determine_level
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Determine risk level from RPN per RISK-001 §4.4"

  input:
    rpn: {type: int, required: true, min: 1, max: 1000, description: "Risk Priority Number"}
    thresholds:
      type: object
      required: false
      default: {critical: 200, high: 100, medium: 50, low: 0}
      description: "Custom RPN thresholds (tenant-configurable)"

  output:
    level: {type: str, enum: [low, medium, high, critical], description: "Risk level"}
    threshold_crossed: {type: int, description: "Threshold value that was crossed"}
    escalation_required: {type: bool, description: "True if level is high/critical"}

  performance:
    slo_p95: 2ms
    complexity: O(1)

  rules:
    - condition: "rpn >= thresholds.critical"
      result: critical
    - condition: "rpn >= thresholds.high"
      result: high
    - condition: "rpn >= thresholds.medium"
      result: medium
    - condition: "rpn >= thresholds.low"
      result: low
```

### 12.5 FMEA Validation Primitive

```yaml
primitive:
  name: risk.validate_fmea_scores
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Validate FMEA score inputs per RISK-001 §6.1"

  input:
    frequency: {type: int, required: true, description: "Frequency score"}
    severity: {type: int, required: true, description: "Severity score"}
    detection: {type: int, required: true, description: "Detection score"}
    strict: {type: bool, required: false, default: true, description: "Fail on out-of-range vs clamp"}

  output:
    valid: {type: bool, description: "All scores within [1,10]"}
    errors: {type: list[str], description: "Validation error messages"}
    clamped_values:
      type: object
      properties:
        frequency: {type: int}
        severity: {type: int}
        detection: {type: int}
      description: "Clamped values (if strict=false)"

  performance:
    slo_p95: 3ms
    complexity: O(1)
```

### 12.6 Residual RPN Calculation Primitive

```yaml
primitive:
  name: risk.calculate_residual_rpn
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Calculate post-mitigation RPN per RISK-001 §7.3"

  input:
    original_frequency: {type: int, required: true, min: 1, max: 10}
    original_severity: {type: int, required: true, min: 1, max: 10}
    original_detection: {type: int, required: true, min: 1, max: 10}
    mitigation_effectiveness: {type: int, required: true, min: 1, max: 10, description: "1=ineffective, 10=highly effective"}
    affects: {type: str, required: false, default: "detection", enum: [frequency, severity, detection], description: "Which score mitigation affects"}

  output:
    original_rpn: {type: int, description: "Original RPN"}
    residual_rpn: {type: int, description: "Post-mitigation RPN"}
    reduction_percent: {type: float, description: "RPN reduction percentage"}
    new_scores:
      type: object
      properties:
        frequency: {type: int}
        severity: {type: int}
        detection: {type: int}

  performance:
    slo_p95: 5ms
    complexity: O(1)

  calculation:
    description: |
      Mitigation effectiveness (1-10) reduces the affected score:
      - new_score = max(1, original_score - floor(effectiveness/2))
      - residual_rpn = frequency × severity × detection
```

### 12.7 Failure Mode Formatting Primitive

```yaml
primitive:
  name: risk.format_failure_mode
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Format failure mode description for manufacturing/safety FMEA per RISK-001 §4.2"

  input:
    failure_mode: {type: str, required: true, description: "What can fail"}
    failure_cause: {type: str, required: false, description: "Why it fails"}
    failure_effect: {type: str, required: false, description: "Impact of failure"}
    process_step: {type: str, required: false, description: "Manufacturing process step"}
    component: {type: str, required: false, description: "Component/subsystem"}

  output:
    formatted: {type: str, description: "Formatted failure mode description"}
    fields_present: {type: list[str], description: "Which fields were provided"}
    is_complete: {type: bool, description: "True if mode, cause, and effect all present"}

  performance:
    slo_p95: 2ms
    complexity: O(1)

  template: |
    [Process: {process_step}] [Component: {component}]
    Failure Mode: {failure_mode}
    Cause: {failure_cause}
    Effect: {failure_effect}
```

### 12.8 Safety Classification Primitive

```yaml
primitive:
  name: risk.evaluate_safety_classification
  namespace: catalog.risk
  version: "1.0.0"
  category: catalog
  layer: 7
  pure: true
  description: "Evaluate safety classification for manufacturing/safety risks per RISK-001 §9"

  input:
    severity: {type: int, required: true, min: 1, max: 10, description: "Severity score"}
    frequency: {type: int, required: true, min: 1, max: 10, description: "Frequency score"}
    personnel_exposure: {type: bool, required: false, default: false, description: "Personnel exposed to hazard"}
    environmental_impact: {type: bool, required: false, default: false, description: "Environmental impact possible"}
    regulatory_critical: {type: bool, required: false, default: false, description: "Regulatory requirement affected"}

  output:
    classification: {type: str, enum: [negligible, marginal, critical, catastrophic], description: "Safety classification per MIL-STD-882"}
    immediate_action_required: {type: bool, description: "True if critical/catastrophic with exposure"}
    recommended_action: {type: str, description: "Suggested response action"}
    risk_factors: {type: list[str], description: "Contributing risk factors"}

  performance:
    slo_p95: 3ms
    complexity: O(1)

  classification_rules:
    catastrophic:
      condition: "(severity >= 9) OR (severity >= 7 AND personnel_exposure)"
    critical:
      condition: "(severity >= 7) OR (severity >= 5 AND (personnel_exposure OR environmental_impact))"
    marginal:
      condition: "(severity >= 4) OR (severity >= 3 AND frequency >= 7)"
    negligible:
      condition: "default"
```

### 12.9 Risk Summary

| Primitive | Pure | SLO | Use Case |
|-----------|------|-----|----------|
| calculate_rpn | Yes | 5ms | Core RPN calculation |
| clamp_score | Yes | 1ms | Score normalization |
| determine_level | Yes | 2ms | Level threshold mapping |
| validate_fmea_scores | Yes | 3ms | Input validation |
| calculate_residual_rpn | Yes | 5ms | Post-mitigation analysis |
| format_failure_mode | Yes | 2ms | FMEA documentation |
| evaluate_safety_classification | Yes | 3ms | Safety analysis |

**Reference:** RISK-001 §4-9 for FMEA methodology, RISK-002 §7 for implementation details

---

## Section 13: Telemetry Primitives (catalog/telemetry.*)

### 13.1 Overview

Telemetry primitives provide pure functions for MELT (Metrics, Events, Logs, Traces) data processing and energy budget management per TEL-001. All primitives are tenant-scoped and correlation-aware.

### 13.2 Metrics Primitives

#### record_metric

```yaml
id: catalog.telemetry.record_metric
name: record_metric
namespace: catalog/telemetry
type: function
pure: false
tenant_scoped: true

description: |
  Records a metric sample to the TelemetryStore with automatic
  energy cost calculation per TEL-001 §4.

signature:
  input:
    metric_name:
      type: str
      required: true
      description: "Fully qualified metric name"
    metric_type:
      type: MetricType
      required: true
      description: "counter, gauge, histogram, summary, energy"
    value:
      type: float
      required: true
      description: "Metric value"
    labels:
      type: dict[str, str]
      required: false
      description: "Optional metric labels"
    layer:
      type: int
      required: false
      description: "SBL layer (1-14)"
    correlation_id:
      type: UUID
      required: true
      description: "Request correlation"
  output:
    type: MetricSample
    description: "Created metric sample record"

context_fields:
  - tenant_id
  - correlation_id
  - timestamp
  - energy_cost

slo:
  p95_latency: 10ms
  p99_latency: 25ms
  availability: 99.9%
```

#### query_metrics

```yaml
id: catalog.telemetry.query_metrics
name: query_metrics
namespace: catalog/telemetry
type: function
pure: true
tenant_scoped: true

description: |
  Queries metric samples from TelemetryStore with aggregation
  support per TEL-001 §3.2.

signature:
  input:
    metric_name:
      type: str
      required: true
      description: "Metric name pattern (supports wildcards)"
    start_time:
      type: datetime
      required: true
      description: "Query window start"
    end_time:
      type: datetime
      required: true
      description: "Query window end"
    aggregation:
      type: AggregationType
      required: false
      default: "none"
      description: "avg, sum, min, max, count, percentile"
    labels:
      type: dict[str, str]
      required: false
      description: "Label filter"
  output:
    type: list[MetricSample]
    description: "Matching metric samples"

slo:
  p95_latency: 50ms
  p99_latency: 100ms
```

### 13.3 Log Primitives

#### record_log

```yaml
id: catalog.telemetry.record_log
name: record_log
namespace: catalog/telemetry
type: function
pure: false
tenant_scoped: true

description: |
  Records an immutable log entry with hash chain verification
  per TEL-001 §6 and AUD-001.

signature:
  input:
    level:
      type: LogLevel
      required: true
      description: "DEBUG, INFO, WARNING, ERROR, CRITICAL"
    message:
      type: str
      required: true
      description: "Log message"
    context:
      type: dict
      required: false
      description: "Structured context data"
    layer:
      type: int
      required: false
      description: "SBL layer (1-14)"
    correlation_id:
      type: UUID
      required: true
  output:
    type: LogEntry
    description: "Created log entry with hash chain"

context_fields:
  - tenant_id
  - correlation_id
  - timestamp
  - hash_chain
  - previous_hash

slo:
  p95_latency: 15ms
  p99_latency: 30ms
```

#### verify_log_chain

```yaml
id: catalog.telemetry.verify_log_chain
name: verify_log_chain
namespace: catalog/telemetry
type: function
pure: true
tenant_scoped: true

description: |
  Verifies hash chain integrity for a sequence of log entries
  per AUD-001 immutability requirements.

signature:
  input:
    log_ids:
      type: list[UUID]
      required: true
      description: "Log entry IDs to verify"
  output:
    type: ChainVerificationResult
    description: "Verification status with any integrity violations"

slo:
  p95_latency: 100ms
  p99_latency: 200ms
```

### 13.4 Trace Primitives

#### start_span

```yaml
id: catalog.telemetry.start_span
name: start_span
namespace: catalog/telemetry
type: function
pure: false
tenant_scoped: true

description: |
  Starts a new trace span for distributed tracing
  per TEL-001 §7.

signature:
  input:
    operation_name:
      type: str
      required: true
      description: "Span operation name"
    parent_span_id:
      type: UUID
      required: false
      description: "Parent span for nested traces"
    service_name:
      type: str
      required: true
      description: "Service identifier"
    tags:
      type: dict[str, str]
      required: false
  output:
    type: TraceSpan
    description: "Started trace span"

context_fields:
  - tenant_id
  - trace_id
  - span_id
  - correlation_id

slo:
  p95_latency: 5ms
  p99_latency: 10ms
```

#### end_span

```yaml
id: catalog.telemetry.end_span
name: end_span
namespace: catalog/telemetry
type: function
pure: false
tenant_scoped: true

description: |
  Completes a trace span with duration and status.

signature:
  input:
    span_id:
      type: UUID
      required: true
    status:
      type: SpanStatus
      required: true
      description: "OK, ERROR, CANCELLED"
    error_message:
      type: str
      required: false
  output:
    type: TraceSpan
    description: "Completed trace span"

slo:
  p95_latency: 5ms
  p99_latency: 10ms
```

### 13.5 Energy Budget Primitives

#### record_energy

```yaml
id: catalog.telemetry.record_energy
name: record_energy
namespace: catalog/telemetry
type: function
pure: false
tenant_scoped: true

description: |
  Records energy consumption per TEL-001 §4 (ECU/ESU/ETU/EQU).

signature:
  input:
    unit_type:
      type: EnergyUnit
      required: true
      description: "ECU, ESU, ETU, EQU"
    amount:
      type: float
      required: true
      description: "Units consumed"
    operation:
      type: str
      required: true
      description: "Operation description"
    layer:
      type: int
      required: false
    correlation_id:
      type: UUID
      required: true
  output:
    type: EnergyConsumption
    description: "Recorded energy consumption"

slo:
  p95_latency: 10ms
  p99_latency: 25ms
```

#### check_budget

```yaml
id: catalog.telemetry.check_budget
name: check_budget
namespace: catalog/telemetry
type: function
pure: true
tenant_scoped: true

description: |
  Checks current energy budget usage against limits.

signature:
  input:
    unit_type:
      type: EnergyUnit
      required: true
      description: "ECU, ESU, ETU, EQU"
    period:
      type: str
      required: false
      default: "daily"
      description: "hourly, daily, monthly"
  output:
    type: BudgetStatus
    description: "Current usage, limit, percentage"

slo:
  p95_latency: 20ms
  p99_latency: 40ms
```

### 13.6 Telemetry Enums

```yaml
# Telemetry primitive enumerations

enums:
  MetricType:
    values: [counter, gauge, histogram, summary, energy]
    description: "Metric type classification per TEL-001"

  LogLevel:
    values: [DEBUG, INFO, WARNING, ERROR, CRITICAL]
    description: "Standard log levels"

  SpanStatus:
    values: [OK, ERROR, CANCELLED]
    description: "Trace span completion status"

  EnergyUnit:
    values: [ECU, ESU, ETU, EQU]
    description: "Energy Budget Units per TEL-001 §4"

  AggregationType:
    values: [none, avg, sum, min, max, count, percentile_95, percentile_99]
    description: "Metric aggregation functions"
```

### 13.7 Telemetry Summary

| Primitive | Pure | SLO | Use Case |
|-----------|------|-----|----------|
| record_metric | No | 10ms | Metric recording |
| query_metrics | Yes | 50ms | Metric queries |
| record_log | No | 15ms | Immutable logging |
| verify_log_chain | Yes | 100ms | Integrity verification |
| start_span | No | 5ms | Trace initiation |
| end_span | No | 5ms | Trace completion |
| record_energy | No | 10ms | Energy tracking |
| check_budget | Yes | 20ms | Budget monitoring |

**Reference:** TEL-001 §3-8 for MELT framework, TEL-002 §7 for primitive implementations

---

## Section 14: Governance Primitives (catalog/governance.*)

### 14.1 Governance Primitives Overview

Per GOV-001 §4, GOV-002 §6, POL-001 §4, and POL-002 §3, governance primitives provide Bayesian judgment evaluation, approval workflow management, and cognitive policy execution.

**Namespace:** `catalog.governance.*`
**Handler Module:** `syn.synara.primitives`

### 14.2 Governance Rule Primitives

#### 14.2.1 governance.rule.evaluate

```yaml
# catalog.governance.rule.evaluate
primitive:
  name: governance.rule.evaluate
  id: PCONF-GOV-001
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [rule_id, context_data]
    properties:
      rule_id:
        type: string
        format: uuid
        description: "GovernanceRule identifier"
      context_data:
        type: object
        description: "Context for JSONLogic evaluation"
      confidence_override:
        type: number
        minimum: 0.0
        maximum: 1.0
        description: "Optional confidence threshold override"

  output_schema:
    type: object
    required: [judgment, confidence_score]
    properties:
      judgment:
        type: string
        enum: [ALLOW, BLOCK, ESCALATE]
      confidence_score:
        type: number
        minimum: 0.0
        maximum: 1.0
      judgment_id:
        type: string
        format: uuid
      reasoning:
        type: string

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: optional

  compliance: ["21 CFR Part 11 §11.10(d)"]
```

#### 14.2.2 governance.rule.create

```yaml
# catalog.governance.rule.create
primitive:
  name: governance.rule.create
  id: PCONF-GOV-002
  pure: false
  slo_ms: 100

  input_schema:
    type: object
    required: [name, trigger_events, condition, confidence_threshold]
    properties:
      name:
        type: string
        maxLength: 255
      description:
        type: string
      trigger_events:
        type: array
        items:
          type: string
      condition:
        type: object
        description: "JSONLogic condition"
      confidence_threshold:
        type: number
        minimum: 0.0
        maximum: 1.0
        default: 0.5
      outcome_allow:
        type: string
      outcome_block:
        type: string
      outcome_escalate:
        type: string
      escalation_queue:
        type: string

  output_schema:
    type: object
    required: [rule_id, created_at]
    properties:
      rule_id:
        type: string
        format: uuid
      created_at:
        type: string
        format: date-time

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  compliance: ["ISO 9001:2015 §7.5"]
```

### 14.3 Approval Workflow Primitives

#### 14.3.1 governance.approval.request

```yaml
# catalog.governance.approval.request
primitive:
  name: governance.approval.request
  id: PCONF-GOV-101
  pure: false
  slo_ms: 75

  input_schema:
    type: object
    required: [target_object, approval_chain]
    properties:
      target_object:
        type: object
        required: [content_type_id, object_id]
        properties:
          content_type_id:
            type: integer
          object_id:
            type: string
            format: uuid
      approval_chain:
        type: array
        items:
          type: object
          required: [step, approvers]
          properties:
            step:
              type: integer
            approvers:
              type: array
              items:
                type: string
                format: uuid
            mode:
              type: string
              enum: [sequential, parallel]
              default: sequential
      escalation_config_id:
        type: string
        format: uuid
      expires_in_hours:
        type: integer
        default: 72

  output_schema:
    type: object
    required: [approval_request_id, status, expires_at]
    properties:
      approval_request_id:
        type: string
        format: uuid
      status:
        type: string
        enum: [PENDING, APPROVED, REJECTED, EXPIRED, CANCELLED]
      expires_at:
        type: string
        format: date-time
      current_step:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  emits_event: governance.approval.required
  compliance: ["21 CFR Part 11 §11.10(e)"]
```

#### 14.3.2 governance.approval.sign

```yaml
# catalog.governance.approval.sign
primitive:
  name: governance.approval.sign
  id: PCONF-GOV-102
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [approval_request_id, signature]
    properties:
      approval_request_id:
        type: string
        format: uuid
      signature:
        type: object
        required: [meaning, credential]
        properties:
          meaning:
            type: string
            enum: [APPROVED, REJECTED]
          credential:
            type: string
            description: "Signer credential (password hash or biometric)"
          comments:
            type: string

  output_schema:
    type: object
    required: [signature_id, valid]
    properties:
      signature_id:
        type: string
        format: uuid
      valid:
        type: boolean
      approval_status:
        type: string
        enum: [PENDING, APPROVED, REJECTED]
      next_step:
        type: integer
        nullable: true

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  emits_event: governance.approval.signed
  compliance: ["21 CFR Part 11 §11.50"]
```

### 14.4 Policy Evaluation Primitives

#### 14.4.1 governance.policy.evaluate

```yaml
# catalog.governance.policy.evaluate
primitive:
  name: governance.policy.evaluate
  id: PCONF-POL-001
  pure: false
  slo_ms: 100

  input_schema:
    type: object
    required: [policy_id, input_data]
    properties:
      policy_id:
        type: string
        format: uuid
      input_data:
        type: object
        description: "Policy input context"
      parent_decision_id:
        type: string
        format: uuid
        nullable: true
        description: "Parent policy for DAG aggregation"

  output_schema:
    type: object
    required: [decision_id, result, confidence_score]
    properties:
      decision_id:
        type: string
        format: uuid
      result:
        type: string
        enum: [ALLOW, DENY]
      confidence_score:
        type: number
        minimum: 0.0
        maximum: 1.0
      reasoning_trace:
        type: object
        description: "Execution trace for audit"
      input_hash:
        type: string
        maxLength: 64
      output_hash:
        type: string
        maxLength: 64

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: optional

  languages: [rego, python, cel]
  emits_event: policy.decision.evaluated
  compliance: ["AUD-001 §5.1"]
```

#### 14.4.2 governance.policy.aggregate

```yaml
# catalog.governance.policy.aggregate
primitive:
  name: governance.policy.aggregate
  id: PCONF-POL-002
  pure: true
  slo_ms: 30

  input_schema:
    type: object
    required: [decision_ids]
    properties:
      decision_ids:
        type: array
        items:
          type: string
          format: uuid
        minItems: 1
      aggregation_mode:
        type: string
        enum: [deny_wins, allow_wins, majority]
        default: deny_wins

  output_schema:
    type: object
    required: [aggregated_result, aggregated_confidence]
    properties:
      aggregated_result:
        type: string
        enum: [ALLOW, DENY]
      aggregated_confidence:
        type: number
        minimum: 0.0
        maximum: 1.0
      contributing_decisions:
        type: array
        items:
          type: object
          properties:
            decision_id:
              type: string
            result:
              type: string
            weight:
              type: number

  context_fields:
    - correlation_id: required
    - tenant_id: required

  aggregation_rules:
    deny_wins: "Any DENY propagates to aggregate result"
    confidence_min: "Minimum confidence value propagates"
  emits_event: policy.decision.aggregated
```

### 14.5 Escalation Primitives

#### 14.5.1 governance.escalation.route

```yaml
# catalog.governance.escalation.route
primitive:
  name: governance.escalation.route
  id: PCONF-GOV-201
  pure: false
  slo_ms: 30

  input_schema:
    type: object
    required: [escalation_config_id, source_judgment_id]
    properties:
      escalation_config_id:
        type: string
        format: uuid
      source_judgment_id:
        type: string
        format: uuid
      level:
        type: integer
        default: 1
        description: "Escalation level (1=first, 2=second, etc.)"

  output_schema:
    type: object
    required: [routed, target_queue]
    properties:
      routed:
        type: boolean
      target_queue:
        type: string
      approval_request_id:
        type: string
        format: uuid
        nullable: true
      timeout_at:
        type: string
        format: date-time

  context_fields:
    - correlation_id: required
    - tenant_id: required

  emits_event: governance.escalation.triggered
```

### 14.6 Governance Primitives Summary

| Primitive | ID | Pure | SLO (p95) | Description |
|-----------|-----|------|-----------|-------------|
| governance.rule.evaluate | PCONF-GOV-001 | No | 50ms | Bayesian rule evaluation |
| governance.rule.create | PCONF-GOV-002 | No | 100ms | Create governance rule |
| governance.approval.request | PCONF-GOV-101 | No | 75ms | Initiate approval workflow |
| governance.approval.sign | PCONF-GOV-102 | No | 50ms | Sign approval with credential |
| governance.policy.evaluate | PCONF-POL-001 | No | 100ms | Evaluate cognitive policy |
| governance.policy.aggregate | PCONF-POL-002 | Yes | 30ms | Aggregate policy decisions |
| governance.escalation.route | PCONF-GOV-201 | No | 30ms | Route escalation to queue |

**Total Governance Primitives:** 7

**Reference:** GOV-001 §4, GOV-002 §6, POL-001 §4, POL-002 §3

---

## Section 15: Cognition Primitives (catalog/cognition.*)

### 15.1 Cognition Primitives Overview

Per COG-001 §6, COG-002 §4, and PRM-001 §6, cognition primitives implement the cognitive engine's reasoning operations. These primitives form the "reflex of reflexes" - the meta-orchestration layer that coordinates multi-step reasoning workflows.

**Namespace:** `catalog.cognition.*`
**Handler Module:** `syn.cognition.primitives`

### 15.2 Session Management Primitives

#### 15.2.1 cognition.session.create

```yaml
# catalog.cognition.session.create
primitive:
  name: cognition.session.create
  id: PCONF-COG-001
  pure: false
  slo_ms: 100

  input_schema:
    type: object
    required: [session_type, initiated_by, tenant_id]
    properties:
      session_type:
        type: string
        enum: [RCA, CAPA, FMEA, GENERAL]
        description: "Session type per COG-001 §4"
      initiated_by:
        type: string
        format: uuid
        description: "User initiating the session"
      linked_entity_type:
        type: string
        nullable: true
        description: "Content type for loose coupling (ncr, capa, risk)"
      linked_entity_id:
        type: string
        nullable: true
        description: "Entity ID for loose coupling"
      tenant_id:
        type: string
        format: uuid

  output_schema:
    type: object
    required: [session_id, created_at, correlation_id]
    properties:
      session_id:
        type: string
        format: uuid
      created_at:
        type: string
        format: date-time
      correlation_id:
        type: string
        format: uuid
        description: "CTG linkage per SYS-100 §8.2"

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  emits_event: cognition.session.started
  compliance: ["COG-001 §4", "SEC-001 §3.1.2"]
```

#### 15.2.2 cognition.session.close

```yaml
# catalog.cognition.session.close
primitive:
  name: cognition.session.close
  id: PCONF-COG-002
  pure: false
  slo_ms: 150

  input_schema:
    type: object
    required: [session_id, conclusion, confidence]
    properties:
      session_id:
        type: string
        format: uuid
      conclusion:
        type: string
        description: "Final conclusion text"
      confidence:
        type: number
        minimum: 0.1
        maximum: 0.95
        description: "Final confidence score"
      conclusion_type:
        type: string
        enum: [root_cause, effectiveness_validated, mitigation_approved, inconclusive]

  output_schema:
    type: object
    required: [session_id, closed_at]
    properties:
      session_id:
        type: string
        format: uuid
      closed_at:
        type: string
        format: date-time
      evidence_package_url:
        type: string
        description: "URL to evidence package export"

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  governance_checks:
    - cog_minimum_evidence: "Require min 3 evidence items"
    - cog_confidence_validation: "Confidence within [0.1, 0.95]"
  emits_event: cognition.session.closed
  compliance: ["CGS-1001 §11", "IO-001 §7"]
```

### 15.3 Graph Manipulation Primitives

#### 15.3.1 cognition.node.add

```yaml
# catalog.cognition.node.add
primitive:
  name: cognition.node.add
  id: PCONF-COG-101
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [session_id, node_type, content]
    properties:
      session_id:
        type: string
        format: uuid
      node_type:
        type: string
        enum: [event, cause, hypothesis, evidence, constraint, action, intent, state, preference, outcome]
      content:
        type: object
        description: "Flexible schema per node type"
      confidence:
        type: number
        minimum: 0.1
        maximum: 0.95
        default: 0.5
      uncertainty_type:
        type: string
        enum: [ambiguity, variability, complexity, none]
        nullable: true

  output_schema:
    type: object
    required: [node_id, created_at]
    properties:
      node_id:
        type: string
        format: uuid
      created_at:
        type: string
        format: date-time

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  governance_checks:
    - cog_graph_integrity: "Validate graph constraints"
  emits_event: cognition.node.added
```

#### 15.3.2 cognition.edge.add

```yaml
# catalog.cognition.edge.add
primitive:
  name: cognition.edge.add
  id: PCONF-COG-102
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [session_id, from_node, to_node, edge_type]
    properties:
      session_id:
        type: string
        format: uuid
      from_node:
        type: string
        format: uuid
      to_node:
        type: string
        format: uuid
      edge_type:
        type: string
        enum: [causes, supports, contradicts, enables, precedes, resembles, prevents, mitigates]
      weight:
        type: number
        minimum: 0.0
        maximum: 1.0
        default: 1.0
        description: "Certainty score"

  output_schema:
    type: object
    required: [edge_id, created_at]
    properties:
      edge_id:
        type: string
        format: uuid
      created_at:
        type: string
        format: date-time

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  governance_checks:
    - cog_cycle_detection: "Prevent cycles (DAG invariant)"
    - cog_temporal_precedence: "Enforce cause before effect for 'causes' edges"
    - cog_self_loop: "Prevent self-loops"
  emits_event: cognition.edge.added
  compliance: ["CGS-1001 §4"]
```

#### 15.3.3 cognition.evidence.attach

```yaml
# catalog.cognition.evidence.attach
primitive:
  name: cognition.evidence.attach
  id: PCONF-COG-103
  pure: false
  slo_ms: 75

  input_schema:
    type: object
    required: [session_id, attached_to_node, evidence_type, content]
    properties:
      session_id:
        type: string
        format: uuid
      attached_to_node:
        type: string
        format: uuid
      evidence_type:
        type: string
        enum: [ctg_event, sensor_data, photo, document, operator_statement, log_file, hearsay, expert_opinion, simulation, historical]
      content:
        type: object
        description: "Evidence content payload"
      file_url:
        type: string
        nullable: true
        description: "S3/storage reference"
      reliability_score:
        type: number
        minimum: 0.0
        maximum: 1.0
        description: "Default by type, override supported"
      support_direction:
        type: string
        enum: [supports, refutes, neutral]
        default: supports

  output_schema:
    type: object
    required: [evidence_id, reliability_score]
    properties:
      evidence_id:
        type: string
        format: uuid
      reliability_score:
        type: number
        description: "Effective reliability (may use type default)"

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  governance_checks:
    - cog_block_hearsay_critical: "Block hearsay for CRITICAL sessions"
  emits_event: cognition.evidence.attached
```

#### 15.3.4 cognition.ctg.import

```yaml
# catalog.cognition.ctg.import
primitive:
  name: cognition.ctg.import
  id: PCONF-COG-104
  pure: false
  slo_ms: 500

  input_schema:
    type: object
    required: [session_id, correlation_ids]
    properties:
      session_id:
        type: string
        format: uuid
      correlation_ids:
        type: array
        items:
          type: string
          format: uuid
        description: "EventTrace correlation IDs to import"

  output_schema:
    type: object
    required: [imported_node_count, temporal_edges_created]
    properties:
      imported_node_count:
        type: integer
      temporal_edges_created:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required

  emits_event: cognition.graph.initialized
  compliance: ["SYS-100 §8.2", "CTG-001"]
```

### 15.4 Reasoning Primitives

#### 15.4.1 cognition.hypothesis.generate

```yaml
# catalog.cognition.hypothesis.generate
primitive:
  name: cognition.hypothesis.generate
  id: PCONF-COG-201
  pure: false
  slo_ms: 200

  input_schema:
    type: object
    required: [session_id, symptoms]
    properties:
      session_id:
        type: string
        format: uuid
      symptoms:
        type: array
        items:
          type: string
        description: "Observable symptoms/events"
      domain:
        type: string
        nullable: true
        description: "Domain context for filtering"

  output_schema:
    type: object
    required: [hypotheses]
    properties:
      hypotheses:
        type: array
        items:
          type: object
          properties:
            node_id:
              type: string
              format: uuid
            content:
              type: object
            confidence:
              type: number

  reasoning_mode: 5  # Abductive reasoning
  emits_event: cognition.hypothesis.generated
```

#### 15.4.2 cognition.confidence.update

```yaml
# catalog.cognition.confidence.update
primitive:
  name: cognition.confidence.update
  id: PCONF-COG-202
  pure: false
  slo_ms: 20

  input_schema:
    type: object
    required: [session_id, node_id, new_evidence]
    properties:
      session_id:
        type: string
        format: uuid
      node_id:
        type: string
        format: uuid
      new_evidence:
        type: object
        properties:
          reliability:
            type: number
          direction:
            type: string
            enum: [supports, refutes, neutral]

  output_schema:
    type: object
    required: [node_id, confidence_before, confidence_after]
    properties:
      node_id:
        type: string
        format: uuid
      confidence_before:
        type: number
      confidence_after:
        type: number
      evidence_count:
        type: integer

  formula: "new = (1-α)×old + α×evidence_reliability, α=0.1"
  reasoning_mode: 3  # Inferential reasoning
  emits_event: cognition.confidence.updated
  compliance: ["SBL-001 §6.8"]
```

#### 15.4.3 cognition.hypothesis.collapse

```yaml
# catalog.cognition.hypothesis.collapse
primitive:
  name: cognition.hypothesis.collapse
  id: PCONF-COG-203
  pure: false
  slo_ms: 100

  input_schema:
    type: object
    required: [session_id, confidence_threshold]
    properties:
      session_id:
        type: string
        format: uuid
      confidence_threshold:
        type: number
        minimum: 0.5
        maximum: 0.95
        default: 0.85
        description: "Threshold for collapse"
      winning_hypothesis_id:
        type: string
        format: uuid
        nullable: true
        description: "Force specific hypothesis as winner"

  output_schema:
    type: object
    required: [collapsed_hypothesis_id, dormant_hypothesis_ids]
    properties:
      collapsed_hypothesis_id:
        type: string
        format: uuid
        description: "Winner hypothesis"
      dormant_hypothesis_ids:
        type: array
        items:
          type: string
          format: uuid
        description: "Loser hypotheses"

  capability: 2  # Multi-hypothesis coexistence
  emits_event: cognition.hypotheses.collapsed
```

#### 15.4.4 cognition.counterfactual.simulate

```yaml
# catalog.cognition.counterfactual.simulate
primitive:
  name: cognition.counterfactual.simulate
  id: PCONF-COG-204
  pure: false
  slo_ms: 300

  input_schema:
    type: object
    required: [session_id, node_id]
    properties:
      session_id:
        type: string
        format: uuid
      node_id:
        type: string
        format: uuid
        description: "Node to remove for counterfactual"

  output_schema:
    type: object
    required: [removed_node, affected_paths, outcome_change]
    properties:
      removed_node:
        type: string
        format: uuid
      affected_paths:
        type: array
        items:
          type: object
      outcome_change:
        type: boolean
      prevented_incidents_count:
        type: integer

  reasoning_mode: 2  # Counterfactual reasoning
  emits_event: cognition.counterfactual.completed
```

### 15.5 Validation Primitives

#### 15.5.1 cognition.root_cause.validate

```yaml
# catalog.cognition.root_cause.validate
primitive:
  name: cognition.root_cause.validate
  id: PCONF-COG-301
  pure: false
  slo_ms: 200

  input_schema:
    type: object
    required: [session_id, node_id]
    properties:
      session_id:
        type: string
        format: uuid
      node_id:
        type: string
        format: uuid
        description: "Candidate root cause node"

  output_schema:
    type: object
    required: [valid, confidence, evidence_chain]
    properties:
      valid:
        type: boolean
      confidence:
        type: number
      evidence_chain:
        type: array
        items:
          type: string
          format: uuid

  governance_checks:
    - cog_evidence_minimum: "Require min 3 evidence items"
    - cog_confidence_threshold: "Confidence >= 0.85"
  emits_event: cognition.root_cause.identified
  compliance: ["ISO 9001:2015 §8.5.2"]
```

#### 15.5.2 cognition.effectiveness.finalize

```yaml
# catalog.cognition.effectiveness.finalize
primitive:
  name: cognition.effectiveness.finalize
  id: PCONF-COG-302
  pure: false
  slo_ms: 150

  input_schema:
    type: object
    required: [session_id, capa_id]
    properties:
      session_id:
        type: string
        format: uuid
      capa_id:
        type: string
        format: uuid

  output_schema:
    type: object
    required: [effective, confidence]
    properties:
      effective:
        type: boolean
      confidence:
        type: number
      counterfactual_evidence:
        type: object

  governance_checks:
    - cog_effectiveness_validation: "Require counterfactual analysis"
  emits_event: cognition.effectiveness.validated
  compliance: ["ISO 9001:2015 §8.5.2"]
```

### 15.6 Metacognitive Primitives

#### 15.6.1 cognition.bias.detect

```yaml
# catalog.cognition.bias.detect
primitive:
  name: cognition.bias.detect
  id: PCONF-COG-401
  pure: true
  slo_ms: 100

  input_schema:
    type: object
    required: [session_id]
    properties:
      session_id:
        type: string
        format: uuid
      bias_checks:
        type: array
        items:
          type: string
          enum: [confirmation, anchoring, availability, recency]
        default: [confirmation, anchoring, availability, recency]

  output_schema:
    type: object
    required: [biases_detected]
    properties:
      biases_detected:
        type: array
        items:
          type: object
          properties:
            bias_type:
              type: string
            indicators:
              type: object
            recommended_action:
              type: string

  bias_checks:
    confirmation: "supporting_evidence > 0 AND refuting_evidence == 0"
    anchoring: "first_hypothesis.confidence > 0.9"
    availability: "evidence_sources < 2"
    recency: "all_evidence_age < 24_hours"

  reasoning_mode: 17  # Metacognitive reasoning
  emits_event: cognition.bias.detected
  compliance: ["COG-001 §6.3"]
```

### 15.7 Cognition Primitives Summary

| Primitive | ID | Pure | SLO (p95) | Description |
|-----------|-----|------|-----------|-------------|
| cognition.session.create | PCONF-COG-001 | No | 100ms | Create cognitive session |
| cognition.session.close | PCONF-COG-002 | No | 150ms | Close session with conclusion |
| cognition.node.add | PCONF-COG-101 | No | 50ms | Add node to graph |
| cognition.edge.add | PCONF-COG-102 | No | 50ms | Add edge relationship |
| cognition.evidence.attach | PCONF-COG-103 | No | 75ms | Attach evidence to node |
| cognition.ctg.import | PCONF-COG-104 | No | 500ms | Import CTG events |
| cognition.hypothesis.generate | PCONF-COG-201 | No | 200ms | Generate hypotheses (abductive) |
| cognition.confidence.update | PCONF-COG-202 | No | 20ms | Bayesian confidence update |
| cognition.hypothesis.collapse | PCONF-COG-203 | No | 100ms | Collapse hypothesis superposition |
| cognition.counterfactual.simulate | PCONF-COG-204 | No | 300ms | Counterfactual analysis |
| cognition.root_cause.validate | PCONF-COG-301 | No | 200ms | Validate root cause |
| cognition.effectiveness.finalize | PCONF-COG-302 | No | 150ms | Finalize CAPA effectiveness |
| cognition.bias.detect | PCONF-COG-401 | Yes | 100ms | Metacognitive bias detection |

**Total Cognition Primitives:** 13

**Reference:** COG-001 §6, COG-002 §4, PRM-001 §6, SBL-001 §6.8

---

## Section 16: Scheduler Primitives (catalog/scheduler.*)

### 16.1 Scheduler Primitive Categories

Scheduler primitives provide task orchestration, queue management, resilience patterns, and ML-driven optimization per SCH-001/002/003.

| Category | Primitives | SLO Target | Description |
|----------|------------|------------|-------------|
| **Task** | 5 | ≤50ms | Task lifecycle operations |
| **Queue** | 3 | ≤20ms | Queue management |
| **Circuit** | 3 | ≤10ms | Circuit breaker operations |
| **DLQ** | 3 | ≤30ms | Dead letter queue management |
| **Quota** | 2 | ≤15ms | Quota and rate limiting |
| **Priority** | 2 | ≤25ms | Priority scoring |
| **DAG** | 3 | ≤100ms | DAG execution |
| **ML** | 2 | ≤200ms | ML model operations |

### 16.2 Task Primitives

#### 16.2.1 sched.task.enqueue

```yaml
# catalog.scheduler.task.enqueue
primitive:
  name: sched.task.enqueue
  id: PCONF-SCH-001
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [task_type, payload]
    properties:
      task_type:
        type: string
        description: "Task type identifier"
      payload:
        type: object
        description: "Task payload data"
      priority_override:
        type: number
        minimum: 0.0
        maximum: 1.0
        nullable: true
      urgency:
        type: number
        minimum: 0.0
        maximum: 1.0
        default: 0.5
      confidence:
        type: number
        minimum: 0.0
        maximum: 1.0
        default: 0.5
      queue_name:
        type: string
        default: "default"
      scheduled_at:
        type: string
        format: date-time
        nullable: true

  output_schema:
    type: object
    required: [task_id, priority_score, queue_name]
    properties:
      task_id:
        type: string
        format: uuid
      priority_score:
        type: number
      queue_name:
        type: string
      estimated_start:
        type: string
        format: date-time
        nullable: true

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: optional
    - cascade_depth: optional

  governance_checks:
    - sched_quota_check: "Verify tenant quota"
    - sched_cascade_check: "Check cascade depth"
  emits_event: sched.task.enqueued
  compliance: ["SCH-001 §4.1"]
```

#### 16.2.2 sched.task.cancel

```yaml
# catalog.scheduler.task.cancel
primitive:
  name: sched.task.cancel
  id: PCONF-SCH-002
  pure: false
  slo_ms: 30

  input_schema:
    type: object
    required: [task_id, reason]
    properties:
      task_id:
        type: string
        format: uuid
      reason:
        type: string
        description: "Cancellation reason"

  output_schema:
    type: object
    required: [cancelled, was_executing]
    properties:
      cancelled:
        type: boolean
      was_executing:
        type: boolean

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  emits_event: sched.task.cancelled
  compliance: ["SCH-002 §8"]
```

#### 16.2.3 sched.task.status

```yaml
# catalog.scheduler.task.status
primitive:
  name: sched.task.status
  id: PCONF-SCH-003
  pure: true
  slo_ms: 10

  input_schema:
    type: object
    required: [task_id]
    properties:
      task_id:
        type: string
        format: uuid

  output_schema:
    type: object
    required: [task_id, status, priority_score]
    properties:
      task_id:
        type: string
        format: uuid
      status:
        type: string
        enum: [PENDING, PRE_FLIGHT, QUEUED, EXECUTING, COMPLETED, FAILED, REJECTED, BLOCKED, THROTTLED, CANCELLED]
      priority_score:
        type: number
      worker_id:
        type: string
        nullable: true
      created_at:
        type: string
        format: date-time
      started_at:
        type: string
        format: date-time
        nullable: true
      completed_at:
        type: string
        format: date-time
        nullable: true

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-001 §3"]
```

#### 16.2.4 sched.task.retry

```yaml
# catalog.scheduler.task.retry
primitive:
  name: sched.task.retry
  id: PCONF-SCH-004
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [task_id]
    properties:
      task_id:
        type: string
        format: uuid
      delay_ms:
        type: integer
        minimum: 0
        default: 0
        description: "Delay before retry"
      reset_retry_count:
        type: boolean
        default: false

  output_schema:
    type: object
    required: [new_task_id, retry_count]
    properties:
      new_task_id:
        type: string
        format: uuid
      retry_count:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: optional

  emits_event: sched.task.enqueued
  compliance: ["SCH-001 §5.4", "SCH-002 §10"]
```

#### 16.2.5 sched.task.list

```yaml
# catalog.scheduler.task.list
primitive:
  name: sched.task.list
  id: PCONF-SCH-005
  pure: true
  slo_ms: 30

  input_schema:
    type: object
    properties:
      queue_name:
        type: string
        nullable: true
      status:
        type: array
        items:
          type: string
          enum: [PENDING, PRE_FLIGHT, QUEUED, EXECUTING, COMPLETED, FAILED, REJECTED, BLOCKED, THROTTLED, CANCELLED]
      limit:
        type: integer
        minimum: 1
        maximum: 100
        default: 20
      offset:
        type: integer
        minimum: 0
        default: 0

  output_schema:
    type: object
    required: [tasks, total_count]
    properties:
      tasks:
        type: array
        items:
          type: object
      total_count:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-001 §4"]
```

### 16.3 Queue Primitives

#### 16.3.1 sched.queue.depth

```yaml
# catalog.scheduler.queue.depth
primitive:
  name: sched.queue.depth
  id: PCONF-SCH-006
  pure: true
  slo_ms: 10

  input_schema:
    type: object
    properties:
      queue_name:
        type: string
        default: "default"

  output_schema:
    type: object
    required: [depth, oldest_age_seconds]
    properties:
      depth:
        type: integer
      oldest_age_seconds:
        type: integer
        nullable: true

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-001 §4.3"]
```

#### 16.3.2 sched.queue.purge

```yaml
# catalog.scheduler.queue.purge
primitive:
  name: sched.queue.purge
  id: PCONF-SCH-007
  pure: false
  slo_ms: 100

  input_schema:
    type: object
    required: [queue_name, reason]
    properties:
      queue_name:
        type: string
      reason:
        type: string
      preserve_in_progress:
        type: boolean
        default: true

  output_schema:
    type: object
    required: [purged_count]
    properties:
      purged_count:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  governance_checks:
    - sched_admin_required: "Requires scheduler admin role"
  compliance: ["SCH-002 §8"]
```

#### 16.3.3 sched.worker.status

```yaml
# catalog.scheduler.worker.status
primitive:
  name: sched.worker.status
  id: PCONF-SCH-008
  pure: true
  slo_ms: 15

  input_schema:
    type: object
    properties:
      worker_id:
        type: string
        nullable: true
        description: "Specific worker or all if null"

  output_schema:
    type: object
    required: [workers]
    properties:
      workers:
        type: array
        items:
          type: object
          properties:
            worker_id:
              type: string
            status:
              type: string
              enum: [IDLE, BUSY, STOPPING, STOPPED]
            current_task_id:
              type: string
              format: uuid
              nullable: true
            tasks_completed:
              type: integer
            uptime_seconds:
              type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-001 §5.1"]
```

### 16.4 Circuit Breaker Primitives

#### 16.4.1 sched.circuit.status

```yaml
# catalog.scheduler.circuit.status
primitive:
  name: sched.circuit.status
  id: PCONF-SCH-009
  pure: true
  slo_ms: 5

  input_schema:
    type: object
    required: [circuit_id]
    properties:
      circuit_id:
        type: string
        description: "Circuit breaker identifier"

  output_schema:
    type: object
    required: [circuit_id, state, failure_count]
    properties:
      circuit_id:
        type: string
      state:
        type: string
        enum: [CLOSED, OPEN, HALF_OPEN]
      failure_count:
        type: integer
      last_failure_time:
        type: string
        format: date-time
        nullable: true
      reset_timeout_at:
        type: string
        format: date-time
        nullable: true

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-002 §4"]
```

#### 16.4.2 sched.circuit.reset

```yaml
# catalog.scheduler.circuit.reset
primitive:
  name: sched.circuit.reset
  id: PCONF-SCH-010
  pure: false
  slo_ms: 10

  input_schema:
    type: object
    required: [circuit_id, reason]
    properties:
      circuit_id:
        type: string
      reason:
        type: string

  output_schema:
    type: object
    required: [reset, previous_state]
    properties:
      reset:
        type: boolean
      previous_state:
        type: string
        enum: [CLOSED, OPEN, HALF_OPEN]

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  governance_checks:
    - sched_admin_required: "Requires scheduler admin role"
  emits_event: sched.circuit.closed
  compliance: ["SCH-002 §4.3"]
```

#### 16.4.3 sched.circuit.list

```yaml
# catalog.scheduler.circuit.list
primitive:
  name: sched.circuit.list
  id: PCONF-SCH-011
  pure: true
  slo_ms: 15

  input_schema:
    type: object
    properties:
      state_filter:
        type: string
        enum: [CLOSED, OPEN, HALF_OPEN]
        nullable: true

  output_schema:
    type: object
    required: [circuits]
    properties:
      circuits:
        type: array
        items:
          type: object

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-002 §4"]
```

### 16.5 DLQ Primitives

#### 16.5.1 sched.dlq.list

```yaml
# catalog.scheduler.dlq.list
primitive:
  name: sched.dlq.list
  id: PCONF-SCH-012
  pure: true
  slo_ms: 30

  input_schema:
    type: object
    properties:
      task_type:
        type: string
        nullable: true
      limit:
        type: integer
        minimum: 1
        maximum: 100
        default: 20
      offset:
        type: integer
        minimum: 0
        default: 0

  output_schema:
    type: object
    required: [entries, total_count]
    properties:
      entries:
        type: array
        items:
          type: object
      total_count:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-002 §10"]
```

#### 16.5.2 sched.dlq.retry

```yaml
# catalog.scheduler.dlq.retry
primitive:
  name: sched.dlq.retry
  id: PCONF-SCH-013
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [dlq_entry_id]
    properties:
      dlq_entry_id:
        type: string
        format: uuid
      override_payload:
        type: object
        nullable: true
        description: "Optional payload modifications"

  output_schema:
    type: object
    required: [new_task_id]
    properties:
      new_task_id:
        type: string
        format: uuid

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  emits_event: sched.dlq.entry_retried
  compliance: ["SCH-002 §10.2"]
```

#### 16.5.3 sched.dlq.discard

```yaml
# catalog.scheduler.dlq.discard
primitive:
  name: sched.dlq.discard
  id: PCONF-SCH-014
  pure: false
  slo_ms: 20

  input_schema:
    type: object
    required: [dlq_entry_id, reason]
    properties:
      dlq_entry_id:
        type: string
        format: uuid
      reason:
        type: string

  output_schema:
    type: object
    required: [discarded]
    properties:
      discarded:
        type: boolean

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: required

  emits_event: sched.dlq.entry_discarded
  compliance: ["SCH-002 §10.3"]
```

### 16.6 Quota and Rate Limiting Primitives

#### 16.6.1 sched.quota.status

```yaml
# catalog.scheduler.quota.status
primitive:
  name: sched.quota.status
  id: PCONF-SCH-015
  pure: true
  slo_ms: 10

  input_schema:
    type: object
    properties: {}

  output_schema:
    type: object
    required: [tier, usage, limits]
    properties:
      tier:
        type: string
        enum: [FREE, STARTER, PROFESSIONAL, ENTERPRISE]
      usage:
        type: object
        properties:
          current_tasks:
            type: integer
          tasks_today:
            type: integer
      limits:
        type: object
        properties:
          max_concurrent:
            type: integer
          daily_limit:
            type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-002 §7"]
```

#### 16.6.2 sched.rate.check

```yaml
# catalog.scheduler.rate.check
primitive:
  name: sched.rate.check
  id: PCONF-SCH-016
  pure: true
  slo_ms: 5

  input_schema:
    type: object
    required: [confidence]
    properties:
      confidence:
        type: number
        minimum: 0.0
        maximum: 1.0
        description: "Current confidence score"

  output_schema:
    type: object
    required: [allowed, rate_limit, current_rate]
    properties:
      allowed:
        type: boolean
      rate_limit:
        type: integer
        description: "Tasks per minute allowed"
      current_rate:
        type: integer
        description: "Current tasks per minute"
      confidence_tier:
        type: string
        enum: [HIGH, MEDIUM, LOW]

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-003 §6"]
```

### 16.7 Priority Primitives

#### 16.7.1 sched.priority.calculate

```yaml
# catalog.scheduler.priority.calculate
primitive:
  name: sched.priority.calculate
  id: PCONF-SCH-017
  pure: true
  slo_ms: 5

  input_schema:
    type: object
    required: [urgency, confidence, governance_risk, resource_weight]
    properties:
      urgency:
        type: number
        minimum: 0.0
        maximum: 1.0
      confidence:
        type: number
        minimum: 0.0
        maximum: 1.0
      governance_risk:
        type: number
        minimum: 0.0
        maximum: 1.0
      resource_weight:
        type: number
        minimum: 0.0
        maximum: 1.0

  output_schema:
    type: object
    required: [priority_score]
    properties:
      priority_score:
        type: number
        description: "P = (U×0.4)+(C×0.3)+((1-G)×0.2)+((1-R)×0.1)"

  context_fields:
    - correlation_id: optional

  compliance: ["SCH-003 §4"]
```

#### 16.7.2 sched.priority.recalculate_queue

```yaml
# catalog.scheduler.priority.recalculate_queue
primitive:
  name: sched.priority.recalculate_queue
  id: PCONF-SCH-018
  pure: false
  slo_ms: 200

  input_schema:
    type: object
    properties:
      queue_name:
        type: string
        default: "default"

  output_schema:
    type: object
    required: [tasks_updated]
    properties:
      tasks_updated:
        type: integer

  context_fields:
    - correlation_id: required
    - tenant_id: required

  emits_event: sched.priority.recalculated
  compliance: ["SCH-003 §4"]
```

### 16.8 DAG Primitives

#### 16.8.1 sched.dag.create

```yaml
# catalog.scheduler.dag.create
primitive:
  name: sched.dag.create
  id: PCONF-SCH-019
  pure: false
  slo_ms: 100

  input_schema:
    type: object
    required: [dag_name, nodes, edges]
    properties:
      dag_name:
        type: string
      nodes:
        type: array
        items:
          type: object
          required: [node_id, task_type]
          properties:
            node_id:
              type: string
            task_type:
              type: string
            payload:
              type: object
      edges:
        type: array
        items:
          type: object
          required: [from_node, to_node]
          properties:
            from_node:
              type: string
            to_node:
              type: string
            condition:
              type: string
              nullable: true

  output_schema:
    type: object
    required: [dag_id]
    properties:
      dag_id:
        type: string
        format: uuid

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: optional

  governance_checks:
    - sched_dag_acyclic: "Validate DAG has no cycles"
  compliance: ["SCH-003 §8"]
```

#### 16.8.2 sched.dag.start

```yaml
# catalog.scheduler.dag.start
primitive:
  name: sched.dag.start
  id: PCONF-SCH-020
  pure: false
  slo_ms: 50

  input_schema:
    type: object
    required: [dag_id]
    properties:
      dag_id:
        type: string
        format: uuid
      context_data:
        type: object
        nullable: true
        description: "Shared context for all nodes"

  output_schema:
    type: object
    required: [execution_id, root_tasks]
    properties:
      execution_id:
        type: string
        format: uuid
      root_tasks:
        type: array
        items:
          type: string
          format: uuid

  context_fields:
    - correlation_id: required
    - tenant_id: required
    - user_id: optional

  emits_event: sched.dag.started
  compliance: ["SCH-003 §8.1"]
```

#### 16.8.3 sched.dag.status

```yaml
# catalog.scheduler.dag.status
primitive:
  name: sched.dag.status
  id: PCONF-SCH-021
  pure: true
  slo_ms: 20

  input_schema:
    type: object
    required: [dag_id]
    properties:
      dag_id:
        type: string
        format: uuid

  output_schema:
    type: object
    required: [dag_id, status, nodes]
    properties:
      dag_id:
        type: string
        format: uuid
      status:
        type: string
        enum: [PENDING, RUNNING, COMPLETED, FAILED, PARTIAL]
      nodes:
        type: array
        items:
          type: object
          properties:
            node_id:
              type: string
            status:
              type: string
            task_id:
              type: string
              format: uuid
              nullable: true

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-003 §8"]
```

### 16.9 ML Primitives

#### 16.9.1 sched.ml.predict_duration

```yaml
# catalog.scheduler.ml.predict_duration
primitive:
  name: sched.ml.predict_duration
  id: PCONF-SCH-022
  pure: true
  slo_ms: 50

  input_schema:
    type: object
    required: [task_type]
    properties:
      task_type:
        type: string
      payload_size:
        type: integer
        nullable: true
      historical_samples:
        type: integer
        default: 100

  output_schema:
    type: object
    required: [predicted_duration_ms, confidence]
    properties:
      predicted_duration_ms:
        type: integer
      confidence:
        type: number
        minimum: 0.0
        maximum: 1.0
      p50:
        type: integer
      p95:
        type: integer
      p99:
        type: integer

  context_fields:
    - correlation_id: optional
    - tenant_id: required

  compliance: ["SCH-003 §11"]
```

#### 16.9.2 sched.ml.detect_anomaly

```yaml
# catalog.scheduler.ml.detect_anomaly
primitive:
  name: sched.ml.detect_anomaly
  id: PCONF-SCH-023
  pure: true
  slo_ms: 100

  input_schema:
    type: object
    properties:
      queue_name:
        type: string
        nullable: true
      worker_id:
        type: string
        nullable: true
      time_window_minutes:
        type: integer
        default: 60

  output_schema:
    type: object
    required: [anomalies]
    properties:
      anomalies:
        type: array
        items:
          type: object
          properties:
            type:
              type: string
              enum: [QUEUE_DEPTH, LATENCY, ERROR_RATE, WORKER_LOAD]
            score:
              type: number
            description:
              type: string
            recommended_action:
              type: string

  context_fields:
    - correlation_id: required
    - tenant_id: required

  compliance: ["SCH-003 §11.2"]
```

### 16.10 Scheduler Primitive Summary

| Primitive | ID | Pure | SLO | Description |
|-----------|-----|------|-----|-------------|
| sched.task.enqueue | PCONF-SCH-001 | No | 50ms | Enqueue task |
| sched.task.cancel | PCONF-SCH-002 | No | 30ms | Cancel task |
| sched.task.status | PCONF-SCH-003 | Yes | 10ms | Get task status |
| sched.task.retry | PCONF-SCH-004 | No | 50ms | Retry failed task |
| sched.task.list | PCONF-SCH-005 | Yes | 30ms | List tasks |
| sched.queue.depth | PCONF-SCH-006 | Yes | 10ms | Get queue depth |
| sched.queue.purge | PCONF-SCH-007 | No | 100ms | Purge queue |
| sched.worker.status | PCONF-SCH-008 | Yes | 15ms | Worker status |
| sched.circuit.status | PCONF-SCH-009 | Yes | 5ms | Circuit status |
| sched.circuit.reset | PCONF-SCH-010 | No | 10ms | Reset circuit |
| sched.circuit.list | PCONF-SCH-011 | Yes | 15ms | List circuits |
| sched.dlq.list | PCONF-SCH-012 | Yes | 30ms | List DLQ entries |
| sched.dlq.retry | PCONF-SCH-013 | No | 50ms | Retry DLQ entry |
| sched.dlq.discard | PCONF-SCH-014 | No | 20ms | Discard DLQ entry |
| sched.quota.status | PCONF-SCH-015 | Yes | 10ms | Get quota status |
| sched.rate.check | PCONF-SCH-016 | Yes | 5ms | Check rate limit |
| sched.priority.calculate | PCONF-SCH-017 | Yes | 5ms | Calculate priority |
| sched.priority.recalculate_queue | PCONF-SCH-018 | No | 200ms | Recalculate queue |
| sched.dag.create | PCONF-SCH-019 | No | 100ms | Create DAG |
| sched.dag.start | PCONF-SCH-020 | No | 50ms | Start DAG |
| sched.dag.status | PCONF-SCH-021 | Yes | 20ms | DAG status |
| sched.ml.predict_duration | PCONF-SCH-022 | Yes | 50ms | Predict duration |
| sched.ml.detect_anomaly | PCONF-SCH-023 | Yes | 100ms | Detect anomaly |

**Total Scheduler Primitives:** 23

**Reference:** SCH-001 §4-6, SCH-002 §4-10, SCH-003 §4-11, PRM-001 §6

---

## Section 17: Primitive Summary

### 17.1 Primitives by Namespace

| Namespace | Category | Count | SLO (p95) | Handler Module |
|-----------|----------|-------|-----------|----------------|
| **stdlib** | stdlib | 8 | ≤10ms | syn.primitives.stdlib |
| **stdlib.event** | stdlib | 2 | ≤25ms | syn.events.primitives |
| **stdlib.federation** | stdlib | 4 | ≤50ms | syn.federation.primitives |
| **catalog.forms** | catalog | 7 | ≤200ms | syn.forms.primitives |
| **catalog.binder** | catalog | 2 | ≤50ms | syn.binder.primitives |
| **catalog.erm** | catalog | 6 | ≤40ms | syn.erm.primitives |
| **catalog.task** | catalog | 8 | ≤20ms | syn.task.primitives |
| **catalog.sop** | catalog | 5 | ≤10ms | syn.sop.primitives |
| **catalog.risk** | catalog | 7 | ≤5ms | syn.risk.primitives |
| **catalog.telemetry** | catalog | 8 | ≤50ms | syn.telemetry.primitives |
| **catalog.governance** | catalog | 7 | ≤100ms | syn.synara.primitives |
| **catalog.cognition** | catalog | 13 | ≤500ms | syn.cognition.primitives |
| **catalog.scheduler** | catalog | 23 | ≤200ms | syn.scheduler.primitives |
| **Total** | | **100** | | |

### 17.2 Primitives by Type

| Type | Count | Description |
|------|-------|-------------|
| **Functions** | 57 | Executable primitive functions |
| **Enums** | 4 | Type-safe enumerations |
| **Dataclasses** | 2 | Structured data types |
| **Total** | **63** | |

### 17.3 Performance SLO Summary

| SLO Tier | p95 Target | Primitives | Use Case |
|----------|------------|------------|----------|
| **Ultra-fast** | ≤5ms | federation.consent.verify, federation.trust.query | Lookup operations |
| **Fast** | ≤10ms | stdlib.* utilities | String, collection, date ops |
| **Standard** | ≤30ms | forms.validate_*, event.emit | Validation, events |
| **Extended** | ≤100ms | forms.approve_*, forms.reject_* | Approval workflows |
| **Heavy** | ≤200ms | forms.export_*, sched.priority.recalculate | Export/batch operations |
| **Cognitive** | ≤500ms | cognition.ctg.import | CTG import operations |
| **Scheduler** | ≤100ms | sched.dag.*, sched.ml.* | DAG/ML operations |

### 17.4 Context Field Usage

| Context Field | Required | Primitives Using |
|---------------|----------|------------------|
| correlation_id | Yes | 15 primitives |
| tenant_id | Yes | 12 primitives |
| user_id | Optional | 4 primitives |
| source | Optional | 2 primitives |
| org_domain_id | Optional | 0 primitives |
| session_id | Optional | 13 primitives (cognition) |
| cascade_depth | Optional | 1 primitive (sched.task.enqueue) |

### 17.5 SCG Primitive Folder Structure

```
standards/primitives/
├── _base/
│   ├── contract.yaml           # Base execution contract
│   ├── context.yaml            # Context field definitions
│   └── performance.yaml        # SLO baselines from PRM-002
├── stdlib/
│   ├── strings.yaml            # 2 primitives
│   ├── collections.yaml        # 3 primitives
│   ├── dates.yaml              # 3 primitives
│   ├── event.yaml              # 2 primitives
│   └── federation/
│       ├── consent.yaml        # 1 primitive
│       ├── pattern.yaml        # 2 primitives
│       └── trust.yaml          # 1 primitive
├── catalog/
│   ├── forms/
│   │   ├── validation.yaml     # 2 primitives
│   │   ├── submission.yaml     # 2 primitives
│   │   ├── approval.yaml       # 2 primitives
│   │   └── export.yaml         # 1 primitive
│   ├── binder/
│   │   ├── lifecycle.yaml      # 4 enums
│   │   ├── versioning.yaml     # 2 dataclasses
│   │   └── integrity.yaml      # 2 primitives
│   ├── task/
│   │   ├── lifecycle.yaml      # 2 primitives
│   │   ├── blocking.yaml       # 2 primitives
│   │   ├── project.yaml        # 2 primitives
│   │   ├── type_binding.yaml   # 1 primitive
│   │   └── snapshot.yaml       # 2 primitives
│   ├── sop/
│   │   ├── content.yaml        # 1 primitive
│   │   ├── versioning.yaml     # 1 primitive
│   │   ├── sections.yaml       # 1 primitive
│   │   ├── notification.yaml   # 1 primitive
│   │   └── export.yaml         # 1 primitive
│   ├── risk/
│   │   ├── fmea.yaml           # 4 primitives (rpn, clamp, level, validate)
│   │   ├── mitigation.yaml     # 1 primitive (residual_rpn)
│   │   ├── manufacturing.yaml  # 1 primitive (format_failure_mode)
│   │   └── safety.yaml         # 1 primitive (evaluate_safety_classification)
│   ├── telemetry/
│   │   ├── metrics.yaml        # 2 primitives (record_metric, query_metrics)
│   │   ├── logs.yaml           # 2 primitives (record_log, verify_log_chain)
│   │   ├── traces.yaml         # 2 primitives (start_span, end_span)
│   │   └── energy.yaml         # 2 primitives (record_energy, check_budget)
│   ├── governance/
│   │   ├── rule.yaml           # 2 primitives (evaluate, create)
│   │   ├── approval.yaml       # 2 primitives (request, sign)
│   │   ├── policy.yaml         # 2 primitives (evaluate, aggregate)
│   │   └── escalation.yaml     # 1 primitive (route)
│   ├── cognition/
│   │   ├── session.yaml        # 2 primitives (create, close)
│   │   ├── graph.yaml          # 4 primitives (node.add, edge.add, evidence.attach, ctg.import)
│   │   ├── reasoning.yaml      # 4 primitives (hypothesis.generate, confidence.update, hypothesis.collapse, counterfactual.simulate)
│   │   ├── validation.yaml     # 2 primitives (root_cause.validate, effectiveness.finalize)
│   │   └── metacognitive.yaml  # 1 primitive (bias.detect)
│   └── scheduler/
│       ├── task.yaml           # 5 primitives (enqueue, cancel, status, retry, list)
│       ├── queue.yaml          # 3 primitives (depth, purge, worker.status)
│       ├── circuit.yaml        # 3 primitives (status, reset, list)
│       ├── dlq.yaml            # 3 primitives (list, retry, discard)
│       ├── quota.yaml          # 2 primitives (status, rate.check)
│       ├── priority.yaml       # 2 primitives (calculate, recalculate_queue)
│       ├── dag.yaml            # 3 primitives (create, start, status)
│       └── ml.yaml             # 2 primitives (predict_duration, detect_anomaly)
└── marketplace/
    └── (third-party primitives)
```

---

## Section 18: Acceptance Criteria

### 18.1 Primitive Definition Criteria

| ID | Criterion | Method | Standard |
|----|-----------|--------|----------|
| ACC-PRM-001 | Primitives implement base execution contract | Signature validation | PRM-001 §5 |
| ACC-PRM-002 | Context contains required fields | Field check | EVT-001 §5 |
| ACC-PRM-003 | Input schemas valid JSON Schema | Schema validation | DAT-001 §4 |
| ACC-PRM-004 | Output schemas valid JSON Schema | Schema validation | DAT-001 §4 |
| ACC-PRM-005 | Primitive names follow namespace pattern | Regex: `^[a-z]+(\.[a-z_]+)+$` | DOC-001 §4 |
| ACC-PRM-006 | Version follows semantic versioning | Regex: `^\d+\.\d+\.\d+$` | DOC-001 §3 |

### 18.2 Performance Criteria

| ID | Criterion | Method | Standard |
|----|-----------|--------|----------|
| ACC-PRF-001 | stdlib primitives meet ≤10ms p95 | Load test | PRM-002 §6 |
| ACC-PRF-002 | event primitives meet ≤25ms p95 | Load test | PRM-002 §6 |
| ACC-PRF-003 | catalog primitives meet SLO tier | Load test | PRM-002 §6 |
| ACC-PRF-004 | federation primitives meet ≤50ms p95 | Load test | FED-002 §7 |
| ACC-PRF-005 | Cold start ≤100ms | Startup test | PRM-002 §6.2 |

### 18.3 Security Criteria

| ID | Criterion | Method | Standard |
|----|-----------|--------|----------|
| ACC-SEC-001 | Tenant isolation enforced | Penetration test | SEC-001 §5.2 |
| ACC-SEC-002 | Audit trail maintained | Log verification | AUD-001 §4 |
| ACC-SEC-003 | No SQL injection vulnerabilities | SAST scan | SEC-001 §7 |
| ACC-SEC-004 | Input validation present | Code review | DAT-001 §5 |
| ACC-SEC-005 | Consent verification for federation | Integration test | FED-001 §5 |

### 18.4 SCG Integration Criteria

| ID | Criterion | Method | Standard |
|----|-----------|--------|----------|
| ACC-SCG-001 | YAML files parseable by SCG | scg_parse_test | SCG-001 §5 |
| ACC-SCG-002 | Generated classes compile | Build test | SCG-002 §4 |
| ACC-SCG-003 | Generated primitives pass type check | mypy validation | DAT-001 §4 |
| ACC-SCG-004 | Primitive registry loadable | Import test | PRM-001 §6 |

---

## Section 19: Compliance Mapping

### 19.1 SOC 2 Type II Mapping

| Control | Implementation | Primitives |
|---------|----------------|------------|
| CC5.1 | Primitive access controls | All catalog.* primitives |
| CC5.2 | Tenant isolation verification | federation.consent.verify |
| CC6.1 | Logical access controls | stdlib.event.emit (access events) |
| CC6.6 | Security event logging | All event-emitting primitives |
| CC7.2 | Security monitoring | federation.trust.query |

### 17.2 ISO 27001:2022 Mapping

| Control | Implementation | Primitives |
|---------|----------------|------------|
| A.5.15 | Access control | All catalog.* primitives |
| A.8.9 | Configuration management | SCG-generated primitives |
| A.8.15 | Logging | stdlib.event.emit |
| A.8.24 | Cryptographic controls | binder.integrity.* |

### 17.3 21 CFR Part 11 Mapping

| Requirement | Implementation | Primitives |
|-------------|----------------|------------|
| §11.10(a) | Validation | forms.validate_data, forms.validate_choice |
| §11.10(d) | Audit trail | All primitives via context.correlation_id |
| §11.10(e) | Electronic signatures | Referenced via BIND-002 §5 |
| §11.50 | Signature manifestations | binder.signature_meaning enum |
| §11.70 | Signature/record linking | binder.compute_hash |

### 17.4 GDPR Article 25 Mapping

| Principle | Implementation | Primitives |
|-----------|----------------|------------|
| Data minimization | Input schema validation | All primitives |
| Privacy by design | Consent verification | federation.consent.verify |
| Cross-border controls | Pattern deployment | federation.pattern.deploy |

---

## Section 20: Cross-References

### 20.1 Standard Dependencies

```yaml
dependencies:
  architectural:
    - PRM-001: "Primitive architecture (Layer 7 executor)"
    - PRM-002: "Primitive implementation, SLOs"
    - SCG-001: "Code generation specification"
    - SCG-002: "Build and compilation"

  data:
    - DAT-001: "Data types and schemas"
    - EVT-001: "Event taxonomy (context fields)"
    - EVT-002: "Event implementation"

  security:
    - SEC-001: "Security architecture"
    - AUD-001: "Audit requirements"

  domain:
    - FORM-001: "Forms control system"
    - FORM-002: "Forms implementation"
    - BIND-001: "Binder control system"
    - BIND-002: "Binder implementation"
    - FED-001: "Federation control"
    - FED-002: "Federation implementation"
```

### 17.2 Supersedes

This standard supersedes primitive definitions in:

| Standard | Section | Status |
|----------|---------|--------|
| PRM-002 | §5 Primitives | Superseded |
| FORM-002 | §5 Primitives | Superseded |
| BIND-002 | §5 Primitives | Superseded |
| FED-002 | §6 Primitives | Superseded |
| EVT-002 | §10 Event Primitives | Superseded |

### 17.3 XRF Compliance Matrix

| Section | XRF-001 Requirement | Status |
|---------|---------------------|--------|
| §3 | Normative references | ✓ Complete |
| §4-8 | Unique section IDs | ✓ Complete |
| §10 | Acceptance criteria | ✓ Complete |
| §11 | Compliance mapping | ✓ Complete |
| §12 | Cross-references | ✓ Complete |

---

## Section 21: Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-11-29 | Synara Standards Committee | Initial primitive configuration standard |
| 2.0.0 | 2025-11-29 | Claude (Systems Architect) | Add form template, assignment, schedule primitives per FORM-001 v2.0 |
| 2.1.0 | 2025-11-29 | Claude (Systems Architect) | Add Task Primitives (§10): lifecycle, blocking, project, type binding, snapshot per TASK-001 v1.2 |
| 2.2.0 | 2025-11-29 | Claude (Systems Architect) | Add SOP Primitives (§11): content hash, versioning, section numbering, notification, export per SOP-001 v1.0 |
| 2.3.0 | 2025-11-29 | Claude (Systems Architect) | Add Risk Primitives (§12): FMEA calculation, score validation, safety classification per RISK-001/002 |

---

## Appendix A: Primitive Quick Reference

### A.1 All Primitives by Namespace

```
stdlib (8 primitives):
  ├── strings.join          - Join strings with delimiter
  ├── strings.format        - Template string formatting
  ├── collections.filter    - Filter collection items
  ├── collections.map       - Transform collection items
  ├── collections.reduce    - Reduce collection to value
  ├── dates.parse           - Parse date strings
  ├── dates.format          - Format dates to strings
  └── dates.diff            - Calculate date difference

stdlib.event (2 primitives):
  ├── event.emit            - Emit event to bus
  └── event.register        - Register event handler

stdlib.federation (4 primitives):
  ├── consent.verify        - Verify data sharing consent
  ├── pattern.emit          - Emit pattern to network
  ├── pattern.deploy        - Deploy pattern to tenants
  └── trust.query           - Query trust relationships

catalog.forms (18 primitives):
  ├── validate_data         - Validate form data
  ├── validate_choice       - Validate choice fields
  ├── submit_instance       - Submit form instance
  ├── save_draft            - Save form draft
  ├── approve_instance      - Approve form instance
  ├── reject_instance       - Reject form instance
  ├── export_instance       - Export to format
  ├── template.create       - Create form template
  ├── template.publish      - Publish template
  ├── template.upgrade_schema - Upgrade schema version
  ├── assignment.create     - Create assignment
  ├── assignment.accept     - Accept assignment
  ├── assignment.start      - Start assignment
  ├── assignment.complete   - Complete assignment
  ├── schedule.create       - Create schedule
  ├── schedule.pause        - Pause schedule
  ├── schedule.resume       - Resume schedule
  └── schedule.execute      - Execute schedule

catalog.binder (8 items):
  ├── compute_hash          - Compute document hash
  ├── verify_chain          - Verify hash chain
  ├── DocumentLifecycle     - [Enum] Lifecycle states
  ├── SignatureMeaning      - [Enum] Signature meanings
  ├── DocumentType          - [Enum] Document types
  ├── SignerRole            - [Enum] Signer roles
  ├── DocumentVersion       - [Dataclass] Version info
  └── LifecycleTransition   - [Dataclass] Transition info
```

### A.2 Handler Module Reference

| Module | Primitives | Source Standard |
|--------|------------|-----------------|
| syn.primitives.stdlib | 8 | PRM-002 §5.1 |
| syn.events.primitives | 2 | EVT-002 §10 |
| syn.federation.primitives | 4 | FED-002 §6 |
| syn.forms.primitives | 7 | FORM-002 §5 |
| syn.binder.primitives | 8 | BIND-002 §5 |

---

*End of PCONF-001*
