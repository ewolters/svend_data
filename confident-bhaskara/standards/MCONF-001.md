⟡ **MCONF-001: MODEL CONFIGURATION STANDARD**

**Version:** 1.0.0
**Status:** APPROVED
**Date:** 2025-01-15
**Supersedes:** Inline model definitions in -002 implementation standards
**Author:** Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 3.0 (Documentation Structure - Mandatory Sections §4)
- DAT-001 ≥ 2.0 (Data Model Design - Field Standards §4)
- DAT-002 ≥ 1.0 (Relationships - ForeignKey, M2M, Cascade)
- DAT-003 ≥ 1.0 (Constraints - Indexing, Performance)
- FMT-001 ≥ 1.0 (Standard Formatting - Model Structure §3)
- FLD-001 ≥ 1.0 (Field Naming Conventions)
- SCG-001 ≥ 1.1 (Synara Code Generator - Model Compilation)
- SBL-001 ≥ 1.0 (Biological Layering - Layer 8 Persistence)
- SEC-001 ≥ 2.0 (Security Architecture - Tenant Isolation)
- XRF-001 ≥ 1.0 (Cross-Reference Engine)
- ISO 9001:2015 §7.5 (Documented Information)
- ISO 27001:2022 A.8.1 (Asset Management)
**Machine-Readable:** MCONF-001.yaml

---

## Section 1: Scope and Purpose

### 1.1 Purpose

MCONF-001 defines the **Model Configuration Standard** for Synara—a centralized specification for all Django models across the codebase. This standard:

- **Consolidates model definitions** from scattered implementation standards into a single source of truth
- **Enables SCG compilation** by providing machine-readable model specifications
- **Enforces DAT/FMT/FLD compliance** through standardized field definitions
- **Supports modular organization** with per-module model folders for SCG output

**Core Principle:**

> Models are configuration, not implementation. MCONF-001 declares WHAT models exist; -002 standards describe HOW to use them.

### 1.2 What is Model Configuration?

Model Configuration is the declarative specification of:

1. **Model Identity**: Name, module, database table
2. **Field Definitions**: Type, constraints, defaults, help text
3. **Relationships**: ForeignKey, ManyToMany, OneToOne mappings
4. **Indexes**: Performance optimization indexes
5. **Constraints**: Uniqueness, check constraints
6. **Methods**: Core model methods (save, clean, properties)

### 1.3 Scope

**Applies to:**
- All Django models in syn/ modules
- Model field specifications per DAT-001
- Relationship definitions per DAT-002
- Constraint specifications per DAT-003
- SCG model compilation targets

**Does NOT apply to:**
- Business logic implementation (see -002 standards)
- API endpoint definitions (see API-002)
- Serializer specifications (see SER-001)
- Test fixtures (see TST-001)

### 1.4 SCG Integration

MCONF-001 provides model specifications that SCG-001 compiles into:

```
standards/models/                    # MCONF-001 source files
├── synara/                          # Core module models
│   ├── tenant.yaml
│   ├── event.yaml
│   └── primitive.yaml
├── forms/                           # Forms module models
│   ├── schema_version.yaml
│   ├── instance.yaml
│   └── choice.yaml
├── binder/                          # Binder module models
│   ├── document.yaml
│   ├── signature.yaml
│   └── training.yaml
└── ...

syn/                                 # SCG output targets
├── synara/models/
├── forms/models/
├── binder/models/
└── ...
```

---

## Section 2: Normative References

### 2.1 Foundation Standards

**DAT-001: Data Model Design Standard ≥ 2.0**
- §4: Field Types (CharField, TextField, UUIDField, DateTimeField)
- §4.2: Mandatory Fields (tenant_id, created_at, updated_at)
- §9: Soft Delete Pattern (is_deleted, deleted_at)
- §18: Canonical Triplet (Model → Schema → Event)

**DAT-002: Relationship Patterns ≥ 1.0**
- §4: ForeignKey Definitions (on_delete, related_name)
- §5: ManyToMany Patterns (through models)
- §6: Cascade Behavior (PROTECT, CASCADE, SET_NULL)
- §7: Polymorphic Relationships

**DAT-003: Constraint Patterns ≥ 1.0**
- §4: UniqueConstraint Definitions
- §5: CheckConstraint Patterns
- §6: Index Strategy (B-tree, GIN, partial)
- §8: Migration Safety

### 2.2 Formatting Standards

**FMT-001: Standard Formatting ≥ 1.0**
- §3: Django Model Structure (field ordering)
- §3.1: Canonical Model File Layout
- §4: Import Organization

**FLD-001: Field Naming Conventions ≥ 1.0**
- §4: Standard Field Names (created_at, updated_at, tenant_id)
- §5: Boolean Field Prefixes (is_, has_, can_)
- §6: ForeignKey Naming (_id suffix convention)
- §7: Timestamp Fields (auto_now, auto_now_add)

### 2.3 Generation Standards

**SCG-001: Synara Code Generator ≥ 1.1**
- §4: Generation Pipeline (Parse → Validate → Expand → Generate → Emit)
- §5: Model Template System
- §6: Field Type Mapping
- §7: Constraint Generation

### 2.4 Integration Standards

**SBL-001: Biological Layering ≥ 1.0**
- §6.8: Layer 8 (Persistence/CTG)
- §6.9: Layer 9 (Memory/Audit)

**SEC-001: Security Architecture ≥ 2.0**
- §5.2: Tenant Isolation (tenant_id requirement)
- §7: Audit Trail Requirements

**TEL-001: Telemetry Standard ≥ 2.0**
- §3: MELT Framework (Metrics, Events, Logs, Traces)
- §4: Energy Budget Units (ECU, ESU, ETU, EQU)
- §5: TelemetryStore Models

**TEL-002: Telemetry Implementation ≥ 1.0**
- §3: Django Model Implementations (MetricSample, LogEntry, TraceSpan)
- §4: Manager Implementations
- §5: Signal Handlers

**GOV-001: Governance Patterns ≥ 1.1**
- §4: GovernanceRule Pattern (ALLOW/BLOCK/ESCALATE)
- §5: GovernanceJudgement Immutability
- §6: ApprovalRequest Workflows
- §7: EscalationConfig Routing

**GOV-002: Governance Implementation ≥ 1.0**
- §3: Django Model Implementations
- §5: Reflex Implementations
- §6: Primitive Implementations

**POL-001: Cognitive Policy Framework ≥ 1.0**
- §4: CognitivePolicy DAG Execution
- §5: PolicyDecision Confidence Propagation
- §6: Deny-Wins Aggregation

**POL-002: Compliance & Redaction ≥ 1.0**
- §5: Classification Enforcement
- §6: Minimum Necessary Principle
- §9: Error Scrubbing

**COG-001: Cognition Module Standard ≥ 1.1**
- §4: Session Types (RCA, CAPA, FMEA, GENERAL)
- §5: Graph Model (Nodes, Edges, Evidence)
- §6: Events and Primitives
- §8: Reflex Definitions

**COG-002: Cognition Engine Standard ≥ 1.0**
- §4: Engine Components (Controller, Planner, Evaluator)
- §5: Lifecycle States (IDLE→LOADED→RUNNING→COMPLETED)
- §6: Reasoning Phases (OBSERVE, PROPOSE, EVALUATE, UPDATE_GRAPH, GOVERN, EMIT)
- §10: Governance Preflight Checks (CGS-1001)

**SCH-001: Cognitive Scheduler Standard ≥ 2.1**
- §3: Task Status and Priority Enums
- §4: Core Task and Context Models
- §5: Worker Execution Model
- §6: Temporal Scheduling Patterns
- §7: Confidence Decay Tracking

**SCH-002: Cognitive Scheduler Advanced Operations ≥ 1.1**
- §4: Circuit Breaker State Machine
- §5: Contention Arbitration
- §6: Cascade Budget System
- §7: Resource Quotas (Tenant Tiers)
- §10: Dead Letter Queue (DLQ)

**SCH-003: Cognitive Scheduler Intelligence ≥ 1.1**
- §4: Priority Scoring Formula
- §5: Governance Pre-flight Integration
- §6: Confidence-Adaptive Rate Limiting
- §8: DAG Execution Engine
- §11: ML Optimization (PriorityLearner, AnomalyDetector)

---

## Section 3: Model Architecture

### 3.1 Base Model Classes

All models inherit from standardized base classes per DAT-001 §18.3:

```python
# syn/core/models/base.py

from django.db import models
from django.utils import timezone
import uuid


class TenantAwareModel(models.Model):
    """
    Base model with tenant isolation per SEC-001 §5.2.

    All tenant-scoped models MUST inherit from this class.
    """

    tenant_id = models.UUIDField(
        db_index=True,
        help_text="Tenant isolation identifier (SEC-001 §5.2)",
    )

    class Meta:
        abstract = True


class AuditableMixin(models.Model):
    """
    Mixin providing audit fields per DAT-001 §4.2.

    Provides created_at/updated_at timestamps and
    optional created_by/updated_by tracking.
    """

    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Record creation timestamp (DAT-001 §4.2)",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Last modification timestamp (DAT-001 §4.2)",
    )
    created_by = models.ForeignKey(
        "iam.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_created",
        help_text="User who created this record",
    )
    updated_by = models.ForeignKey(
        "iam.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_updated",
        help_text="User who last modified this record",
    )

    class Meta:
        abstract = True


class SoftDeleteMixin(models.Model):
    """
    Mixin providing soft delete per DAT-001 §9.

    Records are marked as deleted rather than physically removed.
    """

    is_deleted = models.BooleanField(
        default=False,
        db_index=True,
        help_text="Soft delete flag (DAT-001 §9)",
    )
    deleted_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Deletion timestamp",
    )
    deleted_by = models.ForeignKey(
        "iam.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_deleted",
        help_text="User who deleted this record",
    )

    def soft_delete(self, user=None):
        """Mark record as deleted."""
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.deleted_by = user
        self.save(update_fields=["is_deleted", "deleted_at", "deleted_by"])

    class Meta:
        abstract = True


class SecureBaseModel(TenantAwareModel, AuditableMixin, SoftDeleteMixin):
    """
    Canonical base model combining all security patterns.

    Provides: tenant isolation, audit timestamps, soft delete.
    Per DAT-001 §18.3, most models inherit from this.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        help_text="Primary key (UUID per DAT-001 §4.3)",
    )

    class Meta:
        abstract = True
```

### 3.2 Field Type Standards

Per DAT-001 §4 and FLD-001, fields follow standardized patterns:

| Field Category | Type | Standard Pattern |
|----------------|------|------------------|
| Primary Key | UUIDField | `primary_key=True, default=uuid.uuid4` |
| Tenant ID | UUIDField | `db_index=True` (SEC-001) |
| Timestamps | DateTimeField | `auto_now_add=True` or `auto_now=True` |
| Status | CharField | `max_length=20, choices=[...]` |
| Slug | SlugField | `max_length=100, db_index=True` |
| JSON Data | JSONField | `default=dict` or `default=list` |
| Boolean | BooleanField | `is_` or `has_` prefix (FLD-001 §5) |
| ForeignKey | ForeignKey | `on_delete=PROTECT/CASCADE/SET_NULL` |

### 3.3 Module Organization

Models are organized by syn/ module with consistent structure:

```
syn/<module>/
├── models/
│   ├── __init__.py          # Model exports
│   ├── <model_name>.py      # One file per model
│   └── managers.py          # Custom managers
├── schemas/                  # Pydantic schemas (SER-001)
├── primitives/              # Business logic (PRM-001)
├── events.py                # Event definitions (EVT-002)
└── ...
```

### 3.4 Model Specification Format

Each model is specified in YAML format for SCG compilation:

```yaml
# standards/models/<module>/<model>.yaml

model:
  name: ModelName
  module: syn.<module>
  table: <module>_<table_name>
  inherits:
    - SecureBaseModel

  doc: |
    Model description with compliance references.

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [field1, field2]
        name: idx_name
    constraints:
      - type: unique
        fields: [field1, field2]
        name: unique_name

  fields:
    field_name:
      type: CharField
      max_length: 100
      required: true
      db_index: true
      help_text: "Field description"
      validators:
        - MinLengthValidator(3)

  relationships:
    related_model:
      type: ForeignKey
      to: other.Model
      on_delete: PROTECT
      related_name: related_items

  methods:
    - name: clean
      doc: "Validation logic"
    - name: save
      doc: "Pre-save hooks"
```

### 3.5 Taxonomy Scope and Registry Pattern

<!-- begin: normative -->

> **Core Distinction (SYS-100 §8.7):** Model configuration defines **infrastructure models** (field types, relationships). User-facing taxonomies (statuses, types, categories) MUST use **registry models** instead of hardcoded enums.

**Registry Pattern (MOD-001 §4):**

Models referencing user-customizable values MUST use ForeignKey to registry models:

```yaml
# PROHIBITED: Hardcoded choices
fields:
  status:
    type: CharField
    max_length: 20
    choices: [draft, active, closed]  # NOT user-customizable

# REQUIRED: Registry reference
fields:
  status:
    type: ForeignKey
    to: TaskStatusRegistry
    on_delete: PROTECT
    doc: "User-defined status (SYS-100 §8.7)"
```

**Registry Model Template:**

```yaml
model:
  name: "{Entity}TypeRegistry"
  module: syn.{module}
  table: "{module}_{entity}_type_registry"
  inherits: [TenantScopedModel]

  fields:
    code:
      type: CharField
      max_length: 50
      db_index: true
      doc: "Immutable machine identifier"
    label:
      type: CharField
      max_length: 100
      doc: "User-customizable display label"
    display_order:
      type: PositiveIntegerField
      default: 0
      doc: "Dropdown ordering"
    is_active:
      type: BooleanField
      default: true
      doc: "Soft delete support"
```

**Affected Standards:**
- ORG-001 §3.3: DomainTypeRegistry, MembershipTypeRegistry
- TASK-001 §3.2: TaskStatusRegistry, TaskPriorityRegistry, TaskTypeRegistry
- ERM-001 §5.0: PartyTypeRegistry, TierRegistry, StatusRegistry, etc.

<!-- end: normative -->

---

## Section 4: Core Module Models (syn.synara)

### 4.1 Tenant

```yaml
# standards/models/synara/tenant.yaml
model:
  name: Tenant
  module: syn.synara
  table: synara_tenant
  inherits: []  # Root model, no SecureBaseModel

  doc: |
    Multi-tenant SaaS organization model.
    Each tenant represents an isolated organization with its own
    governance rules, documents, forms, and user access.
    Compliance: ISO 27001 A.9.4, SOC 2 CC6.1, 21 CFR Part 11

  meta:
    ordering: ["org_name"]

  fields:
    id:
      type: BigAutoField
      primary_key: true
    org_name:
      type: CharField
      max_length: 255
      unique: true
      help_text: "Organization name"
    domain:
      type: CharField
      max_length: 255
      unique: true
      help_text: "Tenant domain (e.g., acme.synara.io)"
    contact_email:
      type: EmailField
      help_text: "Primary contact email"
    is_active:
      type: BooleanField
      default: true
      help_text: "Tenant active status"
    settings:
      type: JSONField
      default: dict
      blank: true
      help_text: "Tenant-specific settings"
    rate_limit_per_hour:
      type: IntegerField
      default: 1000
      help_text: "API rate limit per hour"
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true

  methods:
    - name: is_rate_limited
      signature: "(self, current_usage: int) -> bool"
      doc: "Check if tenant has exceeded rate limit"
    - name: __str__
      returns: "{org_name} ({domain})"
```

### 4.2 Rule

```yaml
# standards/models/synara/rule.yaml
model:
  name: Rule
  module: syn.synara
  table: synara_rule
  inherits: []

  doc: |
    Governance rule definition with condition expression and action.
    Evaluated against event context dictionaries.

  fields:
    id:
      type: BigAutoField
      primary_key: true
    name:
      type: CharField
      max_length: 100
    condition:
      type: TextField
      help_text: "Python expression evaluated with context dict"
    action:
      type: CharField
      max_length: 255
      help_text: "Import path to callable"
    args:
      type: JSONField
      default: dict
      blank: true

  methods:
    - name: evaluate
      signature: "(self, context: dict) -> bool"
      doc: "Safely evaluate the condition expression"
    - name: execute
      signature: "(self, context: dict) -> None"
      doc: "Execute action if condition evaluates true"
```

### 4.3 EventTrace

```yaml
# standards/models/synara/event_trace.yaml
model:
  name: EventTrace
  module: syn.synara
  table: synara_eventtrace
  inherits: []

  doc: |
    Audit trail for event executions and rule evaluations.
    Provides correlation chain via parent_id linking.

  meta:
    ordering: ["-timestamp"]

  fields:
    id:
      type: BigAutoField
      primary_key: true
    name:
      type: CharField
      max_length: 200
    scope:
      type: ForeignKey
      to: org.OrgDomain
      on_delete: SET_NULL
      null: true
      blank: true
    rule:
      type: ForeignKey
      to: synara.Rule
      on_delete: SET_NULL
      null: true
      blank: true
    action:
      type: CharField
      max_length: 200
      null: true
      blank: true
    context:
      type: JSONField
      default: dict
      blank: true
    result:
      type: CharField
      max_length: 50
      default: "EXECUTED"
    correlation_id:
      type: UUIDField
      default: uuid.uuid4
      editable: false
      db_index: true
    parent_id:
      type: UUIDField
      null: true
      blank: true
      db_index: true
    timestamp:
      type: DateTimeField
      auto_now_add: true
    idempotency_key:
      type: CharField
      max_length: 128
      null: true
      blank: true
      unique: true
```

### 4.4 GovernanceRule

```yaml
# standards/models/synara/governance_rule.yaml
model:
  name: GovernanceRule
  module: syn.synara
  table: synara_governancerule
  inherits: []

  doc: |
    Bayesian governance rule with confidence scoring.
    Provides ALLOW/BLOCK/ESCALATE judgment with adaptive confidence.
    Compliance: CGS-1001 §4, SEC-001 §7

  meta:
    indexes:
      - fields: [tenant_id, enabled]
        name: synara_gov_rule_tenant

  fields:
    id:
      type: BigAutoField
      primary_key: true
    name:
      type: CharField
      max_length: 100
      unique: true
    description:
      type: TextField
      blank: true
    trigger_condition:
      type: TextField
      blank: true
    judgment:
      type: CharField
      max_length: 20
      choices:
        - [ALLOW, Allow]
        - [BLOCK, Block]
        - [ESCALATE, Escalate]
      default: ALLOW
    category:
      type: CharField
      max_length: 50
      choices:
        - [safety, Safety]
        - [ethics, Ethics]
        - [integrity, Integrity]
        - [compliance, Compliance]
        - [system, System]
      default: system
    severity:
      type: IntegerField
      default: 1
    enabled:
      type: BooleanField
      default: true
    alpha:
      type: FloatField
      default: 1.0
    beta:
      type: FloatField
      default: 1.0
    confidence:
      type: FloatField
      default: 0.5
    confidence_floor:
      type: FloatField
      default: 0.10
    confidence_ceiling:
      type: FloatField
      default: 0.90
    auto_threshold:
      type: FloatField
      default: 0.80
      help_text: ">= auto => autonomous execution"
    supervise_threshold:
      type: FloatField
      default: 0.60
      help_text: ">= supervise => supervised execution"
    action:
      type: TextField
      blank: true
    scope:
      type: ForeignKey
      to: org.OrgDomain
      on_delete: CASCADE
      null: true
      blank: true
    tenant_id:
      type: UUIDField
      null: true
      blank: true
      db_index: true
      help_text: "SEC-001 §5.2 tenant isolation"
    bundle:
      type: ForeignKey
      to: synara.ReflexBundle
      on_delete: SET_NULL
      null: true
      blank: true
    last_enforced:
      type: DateTimeField
      default: timezone.now
    last_decay_at:
      type: DateTimeField
      null: true
      blank: true
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true

  methods:
    - name: clamp_confidence
      doc: "Prevent runaway drift"
    - name: evaluate_preflight
      signature: "(cls, event_name, context) -> bool"
      doc: "Evaluate all active rules before event emission"
```

### 4.5 NeuralLink

```yaml
# standards/models/synara/neural_link.yaml
model:
  name: NeuralLink
  module: syn.synara
  table: synara_neurallink
  inherits: []

  doc: |
    Reflexive relationship between two events (synapse).
    When trigger_event fires, response_event may fire automatically.

  meta:
    unique_together: [[trigger_event, response_event]]
    verbose_name: "Neural Link"
    verbose_name_plural: "Neural Map"

  fields:
    id:
      type: BigAutoField
      primary_key: true
    trigger_event:
      type: CharField
      max_length: 255
    response_event:
      type: CharField
      max_length: 255
    condition:
      type: ForeignKey
      to: synara.Rule
      on_delete: SET_NULL
      null: true
      blank: true
    weight:
      type: FloatField
      default: 1.0
      help_text: "Relative strength of link (prioritization)"
    enabled:
      type: BooleanField
      default: true
    bundle:
      type: ForeignKey
      to: synara.ReflexBundle
      on_delete: SET_NULL
      null: true
      blank: true
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true
```

### 4.6 ReflexBundle

```yaml
# standards/models/synara/reflex_bundle.yaml
model:
  name: ReflexBundle
  module: syn.synara
  table: synara_reflexbundle
  inherits: []

  doc: |
    Packaged ecosystem of governance rules, neural links, and actions.
    Enables plug-and-play installation of standardized reflex frameworks
    (e.g., ISO 9001, OSHA, GMP).

  fields:
    id:
      type: BigAutoField
      primary_key: true
    code:
      type: CharField
      max_length: 100
      unique: true
    name:
      type: CharField
      max_length: 255
    description:
      type: TextField
      blank: true
    version:
      type: CharField
      max_length: 20
      default: "1.0"
    manifest:
      type: JSONField
      default: dict
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true

  methods:
    - name: install
      signature: "(self, domain: OrgDomain) -> dict"
      doc: "Install bundle rules and links for domain"
```

### 4.7 GovernanceJudgement

```yaml
# standards/models/synara/governance_judgement.yaml
model:
  name: GovernanceJudgement
  module: syn.synara
  table: synara_governancejudgement
  inherits: [ImmutableMixin]

  doc: |
    Immutable record of a governance judgment evaluation.
    Cannot be modified after creation per AUD-001.
    Compliance: GOV-001 §5.1, 21 CFR Part 11 §11.10(e)

  meta:
    ordering: ["-judged_at"]
    indexes:
      - fields: [tenant_id, correlation_id]
        name: synara_judgment_tenant_corr
      - fields: [rule_id, judged_at]
        name: synara_judgment_rule_time

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tenant_id:
      type: UUIDField
      db_index: true
      help_text: "SEC-001 §5.2 tenant isolation"
    rule:
      type: ForeignKey
      to: synara.GovernanceRule
      on_delete: PROTECT
      related_name: judgements
    correlation_id:
      type: UUIDField
      db_index: true
      help_text: "Request correlation for CTG lineage"
    event_name:
      type: CharField
      max_length: 255
      help_text: "Event that triggered evaluation"
    event_payload:
      type: JSONField
      default: dict
      help_text: "Snapshot of event payload"
    judgment:
      type: CharField
      max_length: 20
      choices:
        - [ALLOW, Allow]
        - [BLOCK, Block]
        - [ESCALATE, Escalate]
    confidence_score:
      type: FloatField
      help_text: "Confidence at time of judgment"
    actor_id:
      type: UUIDField
      null: true
      blank: true
      help_text: "User/system that triggered"
    judged_at:
      type: DateTimeField
      auto_now_add: true
```

### 4.8 ApprovalRequest

```yaml
# standards/models/synara/approval_request.yaml
model:
  name: ApprovalRequest
  module: syn.synara
  table: synara_approvalrequest
  inherits: [TenantScopedModel, AuditableMixin]

  doc: |
    Multi-level approval workflow request per GOV-001 §6.1.
    Supports sequential and parallel approval chains.
    Compliance: 21 CFR Part 11 §11.10(e), ISO 9001:2015

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
        name: synara_approval_tenant_status
      - fields: [target_type, target_id]
        name: synara_approval_target

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tenant_id:
      type: UUIDField
      db_index: true
    correlation_id:
      type: UUIDField
      db_index: true
    target_type:
      type: CharField
      max_length: 100
      help_text: "Entity type requiring approval"
    target_id:
      type: UUIDField
      help_text: "Entity ID requiring approval"
    approval_chain:
      type: JSONField
      default: list
      help_text: "Sequential/parallel approval steps"
    current_step:
      type: IntegerField
      default: 0
    status:
      type: CharField
      max_length: 20
      choices:
        - [PENDING, Pending]
        - [APPROVED, Approved]
        - [REJECTED, Rejected]
        - [EXPIRED, Expired]
        - [CANCELLED, Cancelled]
      default: PENDING
    requester_id:
      type: UUIDField
      help_text: "User who initiated request"
    expires_at:
      type: DateTimeField
      null: true
      blank: true
    completed_at:
      type: DateTimeField
      null: true
      blank: true
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true
```

### 4.9 EscalationConfig

```yaml
# standards/models/synara/escalation_config.yaml
model:
  name: EscalationConfig
  module: syn.synara
  table: synara_escalationconfig
  inherits: [TenantScopedModel]

  doc: |
    Domain-scoped escalation routing configuration per GOV-001 §7.2.
    Defines targets, timeouts, and notification channels for escalations.

  meta:
    unique_together: [[tenant_id, org_domain_id]]

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tenant_id:
      type: UUIDField
      db_index: true
    org_domain_id:
      type: ForeignKey
      to: org.OrgDomain
      on_delete: CASCADE
      null: true
      blank: true
    escalation_targets:
      type: JSONField
      default: dict
      help_text: "Targets by trigger type"
    timeout_minutes:
      type: IntegerField
      default: 60
    timeout_action:
      type: CharField
      max_length: 20
      choices:
        - [BLOCK, Block]
        - [ALLOW, Allow]
        - [ESCALATE_UP, Escalate Up]
      default: ESCALATE_UP
    notification_channels:
      type: JSONField
      default: list
      help_text: "Email, Slack, etc."
    enabled:
      type: BooleanField
      default: true
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true
```

### 4.10 CognitivePolicy

```yaml
# standards/models/synara/cognitive_policy.yaml
model:
  name: CognitivePolicy
  module: syn.synara
  table: synara_cognitivepolicy
  inherits: [TenantScopedModel, AuditableMixin]

  doc: |
    Cognitive policy definition per POL-001.
    Supports Rego, Python, and CEL policy languages.
    Executes in DAG with confidence propagation.

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
        name: synara_policy_tenant_status

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tenant_id:
      type: UUIDField
      db_index: true
    policy_id:
      type: CharField
      max_length: 100
      unique: true
      help_text: "Unique policy identifier"
    name:
      type: CharField
      max_length: 255
    description:
      type: TextField
      blank: true
    code:
      type: TextField
      help_text: "Policy code (Rego/Python/CEL)"
    language:
      type: CharField
      max_length: 20
      choices:
        - [rego, Rego]
        - [python, Python]
        - [cel, CEL]
      default: rego
    base_confidence:
      type: FloatField
      default: 0.5
      help_text: "Default confidence score (0.0-1.0)"
    dependencies:
      type: JSONField
      default: list
      help_text: "List of policy_ids for DAG execution"
    result_type:
      type: CharField
      max_length: 10
      choices:
        - [ALLOW, Allow]
        - [DENY, Deny]
      default: ALLOW
    audit_trail:
      type: BooleanField
      default: true
    status:
      type: CharField
      max_length: 20
      choices:
        - [DRAFT, Draft]
        - [ACTIVE, Active]
        - [DEPRECATED, Deprecated]
      default: DRAFT
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true
```

### 4.11 PolicyDecision

```yaml
# standards/models/synara/policy_decision.yaml
model:
  name: PolicyDecision
  module: syn.synara
  table: synara_policydecision
  inherits: [TenantScopedModel, ImmutableMixin]

  doc: |
    Immutable policy decision output per POL-001.
    Records evaluation result with confidence and reasoning trace.
    Compliance: AUD-001, 21 CFR Part 11 §11.10(e)

  meta:
    ordering: ["-evaluated_at"]
    indexes:
      - fields: [tenant_id, correlation_id]
        name: synara_decision_tenant_corr
      - fields: [policy_id, evaluated_at]
        name: synara_decision_policy_time

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tenant_id:
      type: UUIDField
      db_index: true
    correlation_id:
      type: UUIDField
      db_index: true
    policy:
      type: ForeignKey
      to: synara.CognitivePolicy
      on_delete: PROTECT
      related_name: decisions
    result:
      type: CharField
      max_length: 10
      choices:
        - [ALLOW, Allow]
        - [DENY, Deny]
    confidence_score:
      type: FloatField
      help_text: "Aggregated confidence"
    reasoning_trace:
      type: JSONField
      default: list
      help_text: "Explanation of decision path"
    input_hash:
      type: CharField
      max_length: 64
      help_text: "SHA-256 of input for audit"
    output_hash:
      type: CharField
      max_length: 64
      help_text: "SHA-256 of output for audit"
    evaluated_at:
      type: DateTimeField
      auto_now_add: true
```

---

### 4.12 CognitiveSession

```yaml
# standards/models/cognition/cognitive_session.yaml
model:
  name: CognitiveSession
  module: syn.cognition
  table: cognition_session
  inherits: [TenantScopedModel, AuditableMixin]

  doc: |
    Session container for cognitive reasoning per COG-001 §4.
    Supports RCA, CAPA, FMEA, and GENERAL session types.
    The "reflex of reflexes" - orchestrates multi-step reasoning workflows.
    Compliance: SEC-001 §3.1.2, CGS-1001, SYS-100 §8.2

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
        name: cognition_session_tenant_status
      - fields: [correlation_id]
        name: cognition_session_correlation
      - fields: [linked_entity_type, linked_entity_id]
        name: cognition_session_entity

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tenant_id:
      type: UUIDField
      db_index: true
      null: false
      help_text: "Tenant isolation (mandatory per SEC-001)"
    session_type:
      type: CharField
      max_length: 20
      choices:
        - [RCA, Root Cause Analysis]
        - [CAPA, CAPA Effectiveness]
        - [FMEA, Failure Mode Analysis]
        - [GENERAL, General Reasoning]
    status:
      type: CharField
      max_length: 20
      default: OPEN
      choices:
        - [OPEN, Open]
        - [IN_PROGRESS, In Progress]
        - [UNDER_REVIEW, Under Review]
        - [CLOSED, Closed]
        - [REOPENED, Reopened]
    correlation_id:
      type: UUIDField
      db_index: true
      help_text: "CTG linkage per SYS-100 §8.2"
    linked_entity_type:
      type: CharField
      max_length: 50
      blank: true
      help_text: "Content type for loose coupling (NCR, CAPA, Risk)"
    linked_entity_id:
      type: CharField
      max_length: 64
      blank: true
      help_text: "Entity ID for loose coupling"
    conclusion:
      type: TextField
      blank: true
      help_text: "Final conclusion text"
    confidence:
      type: FloatField
      default: 0.5
      validators:
        - MinValueValidator(0.1)
        - MaxValueValidator(0.95)
      help_text: "Bayesian confidence [0.1, 0.95]"
    initiated_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      related_name: initiated_sessions
    assigned_to:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      related_name: assigned_sessions
    closed_at:
      type: DateTimeField
      null: true
      blank: true
```

### 4.13 CognitiveNode

```yaml
# standards/models/cognition/cognitive_node.yaml
model:
  name: CognitiveNode
  module: syn.cognition
  table: cognition_node
  inherits: []

  doc: |
    Graph vertex in cognitive reasoning per COG-001 §5.
    Supports 10 node types with Bayesian confidence scoring.
    Multi-hypothesis coexistence via status field.
    Compliance: PRM-001, CGS-1001, SBL-001 §6.8

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [session_id, node_type]
        name: cognition_node_session_type
      - fields: [session_id, status]
        name: cognition_node_session_status
      - fields: [ctg_correlation_id]
        name: cognition_node_ctg_corr
      - fields: [confidence]
        name: cognition_node_confidence

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    session:
      type: ForeignKey
      to: cognition.CognitiveSession
      on_delete: CASCADE
      related_name: nodes
    node_type:
      type: CharField
      max_length: 20
      choices:
        - [event, Event]
        - [cause, Cause]
        - [hypothesis, Hypothesis]
        - [evidence, Evidence]
        - [constraint, Constraint]
        - [action, Action]
        - [intent, Intent]
        - [state, State]
        - [preference, Preference]
        - [outcome, Outcome]
    content:
      type: JSONField
      default: dict
      help_text: "Flexible schema per node type"
    confidence:
      type: FloatField
      default: 0.5
      validators:
        - MinValueValidator(0.1)
        - MaxValueValidator(0.95)
      help_text: "Bayesian confidence [0.1, 0.95]"
    status:
      type: CharField
      max_length: 20
      default: active
      choices:
        - [active, Active]
        - [dormant, Dormant]
        - [collapsed, Collapsed]
        - [rejected, Rejected]
    is_relaxed:
      type: BooleanField
      default: false
      help_text: "Constraint relaxation for testing"
    relaxed_at:
      type: DateTimeField
      null: true
      blank: true
    relaxed_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    uncertainty_type:
      type: CharField
      max_length: 20
      blank: true
      choices:
        - [ambiguity, Ambiguity]
        - [variability, Variability]
        - [complexity, Complexity]
        - [none, None]
    ctg_correlation_id:
      type: UUIDField
      null: true
      db_index: true
      help_text: "Link to EventTrace for CTG import"
    created_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    created_at:
      type: DateTimeField
      auto_now_add: true
```

### 4.14 CognitiveEdge

```yaml
# standards/models/cognition/cognitive_edge.yaml
model:
  name: CognitiveEdge
  module: syn.cognition
  table: cognition_edge
  inherits: []

  doc: |
    Directed relationship in cognitive graph per COG-001 §5.
    Supports 8 edge types with certainty weighting.
    Governance enforces DAG invariant and temporal precedence.
    Compliance: CGS-1001 §4

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [session_id, edge_type]
        name: cognition_edge_session_type
      - fields: [from_node_id]
        name: cognition_edge_from
      - fields: [to_node_id]
        name: cognition_edge_to
    constraints:
      - check:
          condition: from_node_id != to_node_id
          name: cognition_edge_no_self_loop

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    session:
      type: ForeignKey
      to: cognition.CognitiveSession
      on_delete: CASCADE
      related_name: edges
    from_node:
      type: ForeignKey
      to: cognition.CognitiveNode
      on_delete: CASCADE
      related_name: outgoing_edges
    to_node:
      type: ForeignKey
      to: cognition.CognitiveNode
      on_delete: CASCADE
      related_name: incoming_edges
    edge_type:
      type: CharField
      max_length: 20
      choices:
        - [causes, Causes]
        - [supports, Supports]
        - [contradicts, Contradicts]
        - [enables, Enables]
        - [precedes, Precedes]
        - [resembles, Resembles]
        - [prevents, Prevents]
        - [mitigates, Mitigates]
    weight:
      type: FloatField
      default: 1.0
      validators:
        - MinValueValidator(0.0)
        - MaxValueValidator(1.0)
      help_text: "Certainty score [0.0, 1.0]"
    created_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    created_at:
      type: DateTimeField
      auto_now_add: true
```

### 4.15 CognitiveEvidence

```yaml
# standards/models/cognition/cognitive_evidence.yaml
model:
  name: CognitiveEvidence
  module: syn.cognition
  table: cognition_evidence
  inherits: []

  doc: |
    Evidence attachment with reliability scoring per COG-001 §4.5.
    Supports 10 evidence types with default reliability mappings.
    Direction indicates support/refute/neutral per Capability 4.
    Compliance: CGS-1001

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [session_id, attached_to_node_id]
        name: cognition_evidence_session_node
      - fields: [evidence_type]
        name: cognition_evidence_type
      - fields: [support_direction]
        name: cognition_evidence_direction
      - fields: [ctg_correlation_id]
        name: cognition_evidence_ctg

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    session:
      type: ForeignKey
      to: cognition.CognitiveSession
      on_delete: CASCADE
      related_name: evidence_items
    attached_to_node:
      type: ForeignKey
      to: cognition.CognitiveNode
      on_delete: CASCADE
      related_name: evidence
    evidence_type:
      type: CharField
      max_length: 30
      choices:
        - [ctg_event, CTG Event (0.95)]
        - [sensor_data, Sensor Data (0.90)]
        - [photo, Photo (0.85)]
        - [document, Document (0.80)]
        - [operator_statement, Operator Statement (0.60)]
        - [log_file, Log File (0.85)]
        - [hearsay, Hearsay (0.30)]
        - [expert_opinion, Expert Opinion (0.75)]
        - [simulation, Simulation (0.70)]
        - [historical, Historical (0.65)]
    content:
      type: JSONField
      default: dict
      help_text: "Evidence content payload"
    file_url:
      type: CharField
      max_length: 500
      blank: true
      help_text: "S3/storage reference"
    reliability_score:
      type: FloatField
      default: 0.5
      validators:
        - MinValueValidator(0.0)
        - MaxValueValidator(1.0)
      help_text: "Default by type, override supported"
    support_direction:
      type: CharField
      max_length: 10
      default: supports
      choices:
        - [supports, Supports]
        - [refutes, Refutes]
        - [neutral, Neutral]
    ctg_correlation_id:
      type: UUIDField
      null: true
      db_index: true
      help_text: "EventTrace linkage"
    created_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    created_at:
      type: DateTimeField
      auto_now_add: true
```

### 4.16 CognitiveConclusion

```yaml
# standards/models/cognition/cognitive_conclusion.yaml
model:
  name: CognitiveConclusion
  module: syn.cognition
  table: cognition_conclusion
  inherits: [ImmutableMixin]

  doc: |
    Validated session conclusion per COG-001 §5.
    Immutable record of reasoning output with evidence chain.
    Compliance: IO-001 §7, CGS-1001 §11, ISO 9001:2015 §8.5.2

  meta:
    ordering: ["-validated_at"]
    indexes:
      - fields: [session_id, conclusion_type]
        name: cognition_conclusion_session_type
      - fields: [ctg_correlation_id]
        name: cognition_conclusion_ctg

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    session:
      type: ForeignKey
      to: cognition.CognitiveSession
      on_delete: PROTECT
      related_name: conclusions
    conclusion_type:
      type: CharField
      max_length: 30
      choices:
        - [root_cause, Root Cause Identified]
        - [effectiveness_validated, Effectiveness Validated]
        - [mitigation_approved, Mitigation Approved]
        - [inconclusive, Inconclusive]
    conclusion_text:
      type: TextField
      help_text: "Human-readable conclusion"
    confidence:
      type: FloatField
      validators:
        - MinValueValidator(0.1)
        - MaxValueValidator(0.95)
      help_text: "Aggregate confidence from evidence"
    evidence_chain:
      type: JSONField
      default: list
      help_text: "Ordered list of node IDs supporting conclusion"
    ctg_correlation_id:
      type: UUIDField
      db_index: true
      help_text: "Links to cognition.rca.completed event"
    validated_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    validated_at:
      type: DateTimeField
      auto_now_add: true
```

### 4.17 SchedulerTaskContext

```yaml
# standards/models/sched/task_context.yaml
model:
  name: SchedulerTaskContext
  module: syn.sched
  table: sched_task_context
  inherits: [TenantScopedModel]

  doc: |
    Cognitive metadata for task execution per SCH-001 §4.2.
    Carries confidence, urgency, governance risk, and resource weight
    for priority calculation and adaptive rate limiting.
    Compliance: SOC 2 CC7.2, ISO 9001:2015 §9.5

  meta:
    verbose_name: "Scheduler Task Context"
    verbose_name_plural: "Scheduler Task Contexts"
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, created_at]
        name: sched_ctx_tenant_time
      - fields: [correlation_id]
        name: sched_ctx_correlation
      - fields: [cascade_depth]
        name: sched_ctx_cascade

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    correlation_id:
      type: UUIDField
      db_index: true
      help_text: "Distributed trace correlation ID"
    confidence_score:
      type: FloatField
      default: 0.5
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Confidence from triggering reflex [0.0-1.0]"
    urgency:
      type: FloatField
      default: 0.5
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Time-sensitivity of task [0.0-1.0]"
    governance_risk:
      type: FloatField
      default: 0.0
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Assessed risk from governance [0.0-1.0]"
    resource_weight:
      type: FloatField
      default: 0.5
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Estimated resource intensity [0.0-1.0]"
    cascade_depth:
      type: IntegerField
      default: 0
      validators: [MinValueValidator(0), MaxValueValidator(5)]
      help_text: "Current cascade depth (max=5)"
    triggered_by:
      type: CharField
      max_length: 255
      blank: true
      null: true
      help_text: "Reflex ID or event type that created this task"
    tags:
      type: JSONField
      default: dict
      help_text: "Arbitrary metadata tags"
    created_at:
      type: DateTimeField
      auto_now_add: true
    scheduled_at:
      type: DateTimeField
      null: true
      help_text: "Scheduled execution time (null=immediate)"
    execute_after:
      type: DateTimeField
      null: true
      help_text: "Earliest execution time for delayed tasks"
```

### 4.18 SchedulerTask

```yaml
# standards/models/sched/task.yaml
model:
  name: SchedulerTask
  module: syn.sched
  table: sched_task
  inherits: [TenantScopedModel, AuditableMixin]

  doc: |
    Schedulable unit of work with cognitive context per SCH-001 §4.2.
    Replaces Celery tasks with governance-aware, confidence-adaptive execution.
    Compliance: SOC 2 CC7.2, ISO 9001:2015 §9.5

  meta:
    verbose_name: "Scheduler Task"
    verbose_name_plural: "Scheduler Tasks"
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
        name: sched_task_tenant_status
      - fields: [status, created_at]
        name: sched_task_status_time
      - fields: [priority_score]
        name: sched_task_priority

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    name:
      type: CharField
      max_length: 512
      help_text: "Task function name or identifier"
    context:
      type: ForeignKey
      to: sched.SchedulerTaskContext
      on_delete: CASCADE
      related_name: tasks
    status:
      type: CharField
      max_length: 20
      choices: [PENDING, PRE_FLIGHT, QUEUED, EXECUTING, COMPLETED, FAILED, REJECTED, BLOCKED, THROTTLED]
      default: PENDING
      db_index: true
    priority_score:
      type: FloatField
      default: 0.5
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Computed priority P = (U×0.4)+(C×0.3)+((1-G)×0.2)+((1-R)×0.1)"
    queue_name:
      type: CharField
      max_length: 100
      default: "synara:sched:queue:normal"
      help_text: "Target queue based on priority threshold"
    requires_pre_flight:
      type: BooleanField
      default: true
      help_text: "Whether CGS-1001 pre-flight is required"
    rate_limit_key:
      type: CharField
      max_length: 255
      blank: true
      null: true
      help_text: "Key for rate limiting (tenant:task_type)"
    resource_locks:
      type: JSONField
      default: list
      help_text: "Resources to acquire before execution"
    payload:
      type: JSONField
      default: dict
      help_text: "Task arguments and kwargs"
    result:
      type: JSONField
      null: true
      blank: true
      help_text: "Task execution result"
    error_message:
      type: TextField
      blank: true
      null: true
      help_text: "Last error message if failed"
    attempts:
      type: IntegerField
      default: 0
      help_text: "Number of execution attempts"
    max_attempts:
      type: IntegerField
      default: 3
      help_text: "Maximum retry attempts"
    started_at:
      type: DateTimeField
      null: true
    completed_at:
      type: DateTimeField
      null: true
    worker_id:
      type: CharField
      max_length: 100
      blank: true
      null: true
      help_text: "Worker that executed/is executing this task"
```

### 4.19 CircuitBreakerConfig

```yaml
# standards/models/sched/circuit_breaker.yaml
model:
  name: CircuitBreakerConfig
  module: syn.sched
  table: sched_circuit_breaker
  inherits: [TenantScopedModel]

  doc: |
    Service-specific circuit breaker configuration per SCH-002 §4.
    Implements 3-state machine: CLOSED → OPEN → HALF_OPEN → CLOSED.
    Prevents cascade failures by failing fast on unhealthy services.
    Compliance: NIST SP 800-53 SC-5

  meta:
    verbose_name: "Circuit Breaker Config"
    verbose_name_plural: "Circuit Breaker Configs"
    indexes:
      - fields: [service_name, state]
        name: sched_cb_service_state
      - fields: [tenant_id, service_name]
        name: sched_cb_tenant_service
    constraints:
      - type: unique
        fields: [tenant_id, service_name]
        name: unique_tenant_service_cb

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    service_name:
      type: CharField
      max_length: 255
      db_index: true
      help_text: "Service identifier (e.g., 'email_service', 'payment_gateway')"
    state:
      type: CharField
      max_length: 15
      choices: [CLOSED, OPEN, HALF_OPEN]
      default: CLOSED
      db_index: true
    failure_threshold:
      type: IntegerField
      default: 5
      help_text: "Failures before opening circuit"
    recovery_timeout_seconds:
      type: IntegerField
      default: 30
      help_text: "Seconds before transitioning OPEN → HALF_OPEN"
    success_threshold:
      type: IntegerField
      default: 3
      help_text: "Successes in HALF_OPEN before closing"
    consecutive_failures:
      type: IntegerField
      default: 0
    consecutive_successes:
      type: IntegerField
      default: 0
    last_failure_at:
      type: DateTimeField
      null: true
    last_success_at:
      type: DateTimeField
      null: true
    state_changed_at:
      type: DateTimeField
      auto_now: true
    created_at:
      type: DateTimeField
      auto_now_add: true
```

### 4.20 ResourceQuota

```yaml
# standards/models/sched/quota.yaml
model:
  name: ResourceQuota
  module: syn.sched
  table: sched_resource_quota
  inherits: [TenantScopedModel]

  doc: |
    Per-tenant resource quotas per SCH-002 §7.
    Enforces limits on queued tasks, rate, CPU time, memory, and DLQ entries.
    Tier-based: FREE, STARTER, PROFESSIONAL, ENTERPRISE.
    Compliance: SOC 2 CC5.2

  meta:
    verbose_name: "Resource Quota"
    verbose_name_plural: "Resource Quotas"
    indexes:
      - fields: [tenant_id, tier]
        name: sched_quota_tenant_tier
    constraints:
      - type: unique
        fields: [tenant_id]
        name: unique_tenant_quota
      - type: check
        condition: "current_queued_tasks <= max_queued_tasks"
        name: sched_quota_queued_check
      - type: check
        condition: "current_dlq_entries <= max_dlq_entries"
        name: sched_quota_dlq_check

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    tier:
      type: CharField
      max_length: 20
      choices: [FREE, STARTER, PROFESSIONAL, ENTERPRISE]
      default: FREE
      help_text: "Tenant tier determines quota limits"
    max_queued_tasks:
      type: IntegerField
      default: 100
      help_text: "Maximum tasks in queue (FREE=100, STARTER=1000, PRO=10000, ENT=100000)"
    current_queued_tasks:
      type: IntegerField
      default: 0
    rate_limit_per_second:
      type: FloatField
      default: 10.0
      help_text: "Tasks per second (FREE=10, STARTER=50, PRO=200, ENT=1000)"
    max_cpu_seconds_per_day:
      type: IntegerField
      default: 3600
      help_text: "CPU time per day in seconds (FREE=1hr, STARTER=10hr, PRO=100hr, ENT=1000hr)"
    current_cpu_seconds_used:
      type: IntegerField
      default: 0
    cpu_quota_reset_at:
      type: DateTimeField
      auto_now_add: true
    max_memory_gb_per_task:
      type: FloatField
      default: 1.0
      help_text: "Memory limit per task (FREE=1GB, STARTER=2GB, PRO=8GB, ENT=32GB)"
    max_execution_seconds_per_task:
      type: IntegerField
      default: 60
      help_text: "Max task duration (FREE=60s, STARTER=300s, PRO=1800s, ENT=7200s)"
    max_dlq_entries:
      type: IntegerField
      default: 1000
      help_text: "Maximum DLQ entries before overflow"
    current_dlq_entries:
      type: IntegerField
      default: 0
    created_at:
      type: DateTimeField
      auto_now_add: true
    updated_at:
      type: DateTimeField
      auto_now: true
```

### 4.21 DLQEntry

```yaml
# standards/models/sched/dlq.yaml
model:
  name: DLQEntry
  module: syn.sched
  table: sched_dlq_entry
  inherits: [TenantScopedModel]

  doc: |
    Dead Letter Queue entry for failed tasks per SCH-002 §10.
    Tasks land here after max retries, permanent failures, governance denial,
    or quota exceeded. Supports manual review and replay.
    Compliance: SOC 2 CC7.2

  meta:
    verbose_name: "DLQ Entry"
    verbose_name_plural: "DLQ Entries"
    ordering: ["-entered_at"]
    indexes:
      - fields: [tenant_id, entered_at]
        name: sched_dlq_tenant_time
      - fields: [failure_reason]
        name: sched_dlq_reason
      - fields: [status]
        name: sched_dlq_status

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    original_task_id:
      type: UUIDField
      db_index: true
      help_text: "ID of the failed task"
    task_name:
      type: CharField
      max_length: 512
      help_text: "Original task name"
    payload:
      type: JSONField
      default: dict
      help_text: "Original task payload for replay"
    failure_reason:
      type: CharField
      max_length: 30
      choices: [MAX_RETRIES_EXCEEDED, PERMANENT_FAILURE, GOVERNANCE_DENIAL, QUOTA_EXCEEDED]
      db_index: true
    error_message:
      type: TextField
      help_text: "Human-readable error description"
    last_error_trace:
      type: TextField
      blank: true
      null: true
      help_text: "Full stack trace of last error"
    attempt_count:
      type: IntegerField
      help_text: "Number of attempts before DLQ routing"
    status:
      type: CharField
      max_length: 20
      choices: [PENDING, UNDER_REVIEW, APPROVED, REJECTED, READY_TO_RETRY, REPLAYED]
      default: PENDING
      db_index: true
    entered_at:
      type: DateTimeField
      auto_now_add: true
    reviewed_at:
      type: DateTimeField
      null: true
    reviewed_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    retry_count:
      type: IntegerField
      default: 0
      help_text: "Number of replay attempts from DLQ"
    correlation_id:
      type: UUIDField
      db_index: true
      help_text: "Original correlation ID for tracing"
```

### 4.22 TaskDAG

```yaml
# standards/models/sched/dag.yaml
model:
  name: TaskDAG
  module: syn.sched
  table: sched_task_dag
  inherits: [TenantScopedModel, AuditableMixin]

  doc: |
    Directed Acyclic Graph definition for task dependencies per SCH-003 §8.
    Enables complex multi-step workflows with parallel execution
    and dependency resolution. Confidence propagates through nodes.
    Compliance: ISO 9001:2015 §9.5

  meta:
    verbose_name: "Task DAG"
    verbose_name_plural: "Task DAGs"
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
        name: sched_dag_tenant_status
      - fields: [created_at]
        name: sched_dag_created

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    name:
      type: CharField
      max_length: 512
      help_text: "Human-readable DAG name"
    description:
      type: TextField
      blank: true
      null: true
    status:
      type: CharField
      max_length: 20
      choices: [PENDING, VALIDATING, EXECUTING, COMPLETED, FAILED, CANCELLED]
      default: PENDING
      db_index: true
    node_count:
      type: IntegerField
      default: 0
      help_text: "Number of nodes in DAG"
    edge_count:
      type: IntegerField
      default: 0
      help_text: "Number of dependency edges"
    overall_confidence:
      type: FloatField
      default: 1.0
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Propagated confidence across all nodes"
    started_at:
      type: DateTimeField
      null: true
    completed_at:
      type: DateTimeField
      null: true
    result:
      type: JSONField
      null: true
      blank: true
      help_text: "Aggregated results from all nodes"
    correlation_id:
      type: UUIDField
      db_index: true
      default: uuid.uuid4
```

### 4.23 TaskDAGNode

```yaml
# standards/models/sched/dag_node.yaml
model:
  name: TaskDAGNode
  module: syn.sched
  table: sched_task_dag_node
  inherits: [TenantScopedModel]

  doc: |
    Individual node in a Task DAG per SCH-003 §8.
    Each node represents a schedulable task with its own
    retry policy and confidence score.
    Compliance: ISO 9001:2015 §9.5

  meta:
    verbose_name: "Task DAG Node"
    verbose_name_plural: "Task DAG Nodes"
    indexes:
      - fields: [dag, status]
        name: sched_dag_node_dag_status
      - fields: [dag, sequence_number]
        name: sched_dag_node_sequence

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    dag:
      type: ForeignKey
      to: sched.TaskDAG
      on_delete: CASCADE
      related_name: nodes
    task_name:
      type: CharField
      max_length: 512
      help_text: "Task function name"
    task_type:
      type: CharField
      max_length: 255
      help_text: "Task type identifier"
    status:
      type: CharField
      max_length: 20
      choices: [PENDING, WAITING, EXECUTING, COMPLETED, FAILED, SKIPPED]
      default: PENDING
      db_index: true
    sequence_number:
      type: IntegerField
      help_text: "Topological sort order"
    payload:
      type: JSONField
      default: dict
      help_text: "Task arguments"
    retry_policy:
      type: JSONField
      default: dict
      help_text: "{'max_retries': 3, 'backoff': 'exponential'}"
    confidence_score:
      type: FloatField
      null: true
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Node confidence (propagated from parents)"
    started_at:
      type: DateTimeField
      null: true
    completed_at:
      type: DateTimeField
      null: true
    result:
      type: JSONField
      null: true
    error_message:
      type: TextField
      blank: true
      null: true
```

### 4.24 TaskDAGDependency

```yaml
# standards/models/sched/dag_dependency.yaml
model:
  name: TaskDAGDependency
  module: syn.sched
  table: sched_task_dag_dependency
  inherits: []

  doc: |
    Dependency edge between DAG nodes per SCH-003 §8.
    Defines execution order: source must complete before target.
    Supports confidence propagation along edges.
    Compliance: ISO 9001:2015 §9.5

  meta:
    verbose_name: "Task DAG Dependency"
    verbose_name_plural: "Task DAG Dependencies"
    indexes:
      - fields: [source_node, target_node]
        name: sched_dag_dep_source_target
      - fields: [dag]
        name: sched_dag_dep_dag
    constraints:
      - type: unique
        fields: [source_node, target_node]
        name: unique_dag_dependency
      - type: check
        condition: "source_node_id != target_node_id"
        name: sched_dag_no_self_dep

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
    dag:
      type: ForeignKey
      to: sched.TaskDAG
      on_delete: CASCADE
      related_name: dependencies
    source_node:
      type: ForeignKey
      to: sched.TaskDAGNode
      on_delete: CASCADE
      related_name: outgoing_deps
      help_text: "Upstream node (must complete first)"
    target_node:
      type: ForeignKey
      to: sched.TaskDAGNode
      on_delete: CASCADE
      related_name: incoming_deps
      help_text: "Downstream node (waits for source)"
    confidence_weight:
      type: FloatField
      default: 1.0
      validators: [MinValueValidator(0.0), MaxValueValidator(1.0)]
      help_text: "Weight for confidence propagation"
    created_at:
      type: DateTimeField
      auto_now_add: true
```

**Reference:** SCH-001 §4, SCH-002 §4-10, SCH-003 §8, MCONF-001 §3

---

## Section 5: CTG Module Models (syn.ctg)

### 5.1 CausalEdge

```yaml
# standards/models/ctg/causal_edge.yaml
model:
  name: CausalEdge
  module: syn.ctg
  table: ctg_causaledge
  inherits: []

  doc: |
    Directed edge in the causal trace graph (CTG).
    Captures parent→child relationships via correlation IDs.
    Domain-neutral: No FKs to specific modules.
    Compliance: SOC 2 CC6.1, ISO 27001 A.12.4.1

  meta:
    verbose_name: "Causal Edge"
    verbose_name_plural: "Causal Edges"
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, parent_correlation_id]
        name: ctg_edge_tenant_parent
      - fields: [tenant_id, child_correlation_id]
        name: ctg_edge_tenant_child
      - fields: [parent_correlation_id]
        name: ctg_edge_parent
      - fields: [child_correlation_id]
        name: ctg_edge_child
      - fields: [event_name, created_at]
        name: ctg_edge_event_time
      - fields: [tenant_id, created_at]
        name: ctg_edge_tenant_time
    constraints:
      - type: unique
        fields: [tenant_id, parent_correlation_id, child_correlation_id]
        name: unique_ctg_edge

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
      editable: false
    tenant_id:
      type: UUIDField
      db_index: true
      null: true
      blank: true
      help_text: "Tenant identifier for multi-tenant deployments"
    parent_correlation_id:
      type: UUIDField
      db_index: true
      null: true
      blank: true
      help_text: "Parent entity correlation_id (source of causal edge)"
    child_correlation_id:
      type: UUIDField
      db_index: true
      help_text: "Child entity correlation_id (target of causal edge)"
    event_name:
      type: CharField
      max_length: 255
      db_index: true
      help_text: "Event that created this edge"
    metadata:
      type: JSONField
      default: dict
      blank: true
      help_text: "Event payload and additional context"
    created_at:
      type: DateTimeField
      auto_now_add: true
      db_index: true

  methods:
    - name: __str__
      returns: "{parent[:8]} → {child[:8]} ({event_name})"
```

### 5.2 EvidenceNode

```yaml
# standards/models/ctg/evidence_node.yaml
model:
  name: EvidenceNode
  module: syn.ctg
  table: ctg_evidencenode
  inherits: []

  doc: |
    Verified completion or HITL evidence for correlation lineage.
    Records terminal states, human verification, and temporal metrics.
    Compliance: SOC 2 CC7.2, ISO 27001 A.12.7.1

  meta:
    verbose_name: "Evidence Node"
    verbose_name_plural: "Evidence Nodes"
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
        name: ctg_evidence_tenant_status
      - fields: [correlation_id]
        name: ctg_evidence_correlation
      - fields: [entity_type, created_at]
        name: ctg_evidence_entity_time

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
      editable: false
    tenant_id:
      type: UUIDField
      db_index: true
      null: true
      blank: true
    correlation_id:
      type: UUIDField
      db_index: true
      unique: true
      help_text: "Unique correlation_id for this evidence node"
    entity_type:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Type of entity (task, governance, compliance)"
    status:
      type: CharField
      max_length: 50
      db_index: true
      choices:
        - [PENDING, Pending]
        - [IN_PROGRESS, In Progress]
        - [COMPLETED, Completed]
        - [FAILED, Failed]
        - [CANCELLED, Cancelled]
        - [VERIFIED, Verified]
      default: PENDING
    evidence_type:
      type: CharField
      max_length: 50
      choices:
        - [SYSTEM, System Generated]
        - [HITL, Human In The Loop]
        - [AUTOMATED, Automated Verification]
      default: SYSTEM
    evidence_data:
      type: JSONField
      default: dict
      blank: true
      help_text: "Evidence payload and verification data"
    verified_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      blank: true
    verified_at:
      type: DateTimeField
      null: true
      blank: true
    duration_ms:
      type: BigIntegerField
      null: true
      blank: true
      help_text: "Execution duration in milliseconds"
    created_at:
      type: DateTimeField
      auto_now_add: true
      db_index: true
    updated_at:
      type: DateTimeField
      auto_now: true
```

---

## Section 6: Forms Module Models (syn.forms)

### 6.1 FormSchemaVersion

```yaml
# standards/models/forms/schema_version.yaml
model:
  name: FormSchemaVersion
  module: syn.forms
  table: forms_formschemaversion
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Versioned form schema with JSON Schema validation.
    Stores form structure, conditional rules, and appearance config.
    Per FORM-001 S3 architecture requirements.
    Compliance: ISO 9001:2015 §7.5, 21 CFR Part 11

  meta:
    ordering: ["-version", "-created_at"]
    unique_together: [[slug, version]]
    indexes:
      - fields: [slug, version]
        name: forms_schema_slug_ver_idx
      - fields: [is_active, is_published]
        name: forms_schema_status_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    name:
      type: CharField
      max_length: 200
      help_text: "Form display name"
    slug:
      type: SlugField
      max_length: 200
      db_index: true
      help_text: "URL-safe identifier"
    version:
      type: PositiveIntegerField
      default: 1
      help_text: "Schema version number"
    description:
      type: TextField
      blank: true
      null: true
    schema:
      type: JSONField
      help_text: "JSON Schema definition per FORM-001 S4"
    conditional_rules:
      type: JSONField
      default: list
      blank: true
      help_text: "Conditional logic rules per FORM-001 S6"
    is_active:
      type: BooleanField
      default: true
    is_published:
      type: BooleanField
      default: false
    tags:
      type: ArrayField
      base_field: CharField(max_length=100)
      default: list
      blank: true
    storage_backend:
      type: CharField
      max_length: 20
      default: "local"
      choices:
        - [local, Local Storage]
        - [s3, Amazon S3]
        - [azure, Azure Blob]
    storage_config:
      type: JSONField
      default: dict
      blank: true
    trigger_reflex:
      type: BooleanField
      default: false
      help_text: "Trigger reflex on submission"
    domain:
      type: ForeignKey
      to: org.OrgDomain
      on_delete: CASCADE
      null: true
      blank: true
      related_name: form_schemas

  methods:
    - name: validate_data
      signature: "(self, data: dict) -> tuple[bool, list[str]]"
      doc: "Validate data against JSON Schema"
    - name: get_latest_version
      signature: "(cls, slug: str) -> FormSchemaVersion"
      doc: "Get latest version for slug"
    - name: create_new_version
      signature: "(self) -> FormSchemaVersion"
      doc: "Create new version from current"
```

### 6.2 FormInstance

```yaml
# standards/models/forms/instance.yaml
model:
  name: FormInstance
  module: syn.forms
  table: forms_forminstance
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Submitted form instance with lifecycle tracking.
    Per FORM-001 S8 lifecycle: draft → submitted → approved/rejected.
    Compliance: 21 CFR Part 11 §11.10

  meta:
    ordering: ["-submitted_at"]
    indexes:
      - fields: [schema, status]
        name: forms_instance_schema_idx
      - fields: [submitted_by, submitted_at]
        name: forms_instance_user_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    schema:
      type: ForeignKey
      to: forms.FormSchemaVersion
      on_delete: PROTECT
      related_name: instances
    data:
      type: JSONField
      help_text: "Form submission data"
    status:
      type: CharField
      max_length: 20
      default: "draft"
      choices:
        - [draft, Draft]
        - [submitted, Submitted]
        - [approved, Approved]
        - [rejected, Rejected]
    is_valid:
      type: BooleanField
      default: false
    validation_errors:
      type: JSONField
      default: list
      blank: true
    submitted_at:
      type: DateTimeField
      auto_now_add: true
    submitted_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      related_name: form_instances
    governance_judgment:
      type: CharField
      max_length: 20
      blank: true
      help_text: "GOV-001 judgment result"

  methods:
    - name: validate
      signature: "(self) -> tuple[bool, list[str]]"
      doc: "Run validation against schema"
    - name: submit
      signature: "(self) -> bool"
      doc: "Transition to submitted status"
    - name: approve
      signature: "(self, approved_by: User) -> bool"
      doc: "Approve form instance"
    - name: reject
      signature: "(self, rejected_by: User, reason: str) -> bool"
      doc: "Reject form instance"
```

### 6.3 FormDraft

```yaml
# standards/models/forms/draft.yaml
model:
  name: FormDraft
  module: syn.forms
  table: forms_formdraft
  inherits: [AuditableMixin]

  doc: |
    Autosaved form draft per user.
    Provides save-as-you-type functionality per FORM-001 S8.1.

  meta:
    ordering: ["-updated_at"]
    unique_together: [[schema, created_by, draft_key]]

  fields:
    id:
      type: BigAutoField
      primary_key: true
    schema:
      type: ForeignKey
      to: forms.FormSchemaVersion
      on_delete: CASCADE
      related_name: drafts
    data:
      type: JSONField
      default: dict
      blank: true
    draft_key:
      type: CharField
      max_length: 200
      help_text: "User-defined draft identifier"

  methods:
    - name: update_data
      signature: "(self, partial_data: dict) -> None"
      doc: "Merge partial data into draft"
    - name: to_instance
      signature: "(self) -> FormInstance"
      doc: "Convert draft to instance"
```

### 6.4 FormChoice

```yaml
# standards/models/forms/choice.yaml
model:
  name: FormChoice
  module: syn.forms
  table: forms_formchoice
  inherits: [TenantAwareModel]

  doc: |
    User-defined enumeration option for polymorphic choice fields.
    Per FORM-001 S5 user-defined enumerations.

  meta:
    unique_together: [[category, value, domain]]
    ordering: ["category", "sort_order"]

  fields:
    id:
      type: BigAutoField
      primary_key: true
    category:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Enumeration category (e.g., priority, status)"
    value:
      type: CharField
      max_length: 200
      help_text: "Machine value"
    label:
      type: CharField
      max_length: 200
      help_text: "Display label"
    sort_order:
      type: IntegerField
      default: 0
    is_active:
      type: BooleanField
      default: true
    metadata:
      type: JSONField
      default: dict
      blank: true
      help_text: "Additional choice metadata"
    domain:
      type: ForeignKey
      to: org.OrgDomain
      on_delete: CASCADE
      null: true
      blank: true

  class_methods:
    - name: get_choices_for_category
      signature: "(cls, category: str, domain=None) -> QuerySet"
      doc: "Get all active choices for category"
```

### 6.5 FormField

```yaml
# standards/models/forms/field.yaml
model:
  name: FormField
  module: syn.forms
  table: forms_formfield
  inherits: [AuditableMixin]

  doc: |
    Reusable form field definition.
    Per FORM-001 S4 field type specifications.

  fields:
    id:
      type: BigAutoField
      primary_key: true
    name:
      type: CharField
      max_length: 100
      unique: true
    field_type:
      type: CharField
      max_length: 50
      choices:
        - [text, Text]
        - [textarea, Text Area]
        - [number, Number]
        - [email, Email]
        - [phone, Phone]
        - [date, Date]
        - [datetime, Date Time]
        - [time, Time]
        - [select, Select]
        - [multiselect, Multi-Select]
        - [checkbox, Checkbox]
        - [radio, Radio]
        - [file, File Upload]
        - [signature, Signature]
        - [rating, Rating]
        - [score, Score]
        - [relation, Relation]
        - [rich_text, Rich Text]
    label:
      type: CharField
      max_length: 200
    help_text:
      type: TextField
      blank: true
    validation_rules:
      type: JSONField
      default: dict
      help_text: "Validation configuration per FORM-001 S6"
    default_value:
      type: JSONField
      null: true
      blank: true
    appearance_config:
      type: JSONField
      default: dict
      help_text: "Appearance settings per FORM-001 S7"
    is_active:
      type: BooleanField
      default: true
```

### 6.6 FormTypeRegistry

```yaml
# standards/models/forms/type_registry.yaml
model:
  name: FormTypeRegistry
  module: syn.forms
  table: forms_formtype_registry
  inherits: [TenantScopedModel]

  doc: |
    User-defined form types per SYS-100 §8.7 polymorphic taxonomy.
    Allows tenants to define custom form categories (audits, inspections, etc.)
    Per FORM-001 S9 Form Types.

  meta:
    ordering: ["display_order", "code"]
    indexes:
      - fields: [tenant_id, code]
        name: forms_type_tenant_code_idx
        unique: true
      - fields: [tenant_id, is_active]
        name: forms_type_active_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    code:
      type: CharField
      max_length: 50
      db_index: true
      help_text: "Unique code within tenant"
    label:
      type: CharField
      max_length: 100
      help_text: "Display label"
    description:
      type: TextField
      blank: true
      help_text: "Type description and usage"
    display_order:
      type: PositiveIntegerField
      default: 0
    is_active:
      type: BooleanField
      default: true

    # Behavior Configuration
    requires_assignment:
      type: BooleanField
      default: false
      help_text: "Form must be assigned to user"
    requires_scheduling:
      type: BooleanField
      default: false
      help_text: "Supports recurring schedules"
    requires_approval:
      type: BooleanField
      default: true
      help_text: "Needs approval workflow"
    default_due_days:
      type: PositiveIntegerField
      default: 0
      help_text: "Default days until due (0 = no due date)"

    # UI Configuration
    icon:
      type: CharField
      max_length: 50
      blank: true
      help_text: "UI icon identifier"
    color:
      type: CharField
      max_length: 20
      blank: true
      help_text: "UI color code (hex)"
    metadata:
      type: JSONField
      default: dict
      blank: true
      help_text: "Additional type-specific configuration"

  seed_values:
    - code: audit
      label: Audit
      requires_assignment: true
      requires_scheduling: true
      default_due_days: 30
    - code: inspection
      label: Inspection
      requires_assignment: true
      requires_scheduling: true
      default_due_days: 7
    - code: checklist
      label: Checklist
      requires_assignment: false
      requires_scheduling: true
      default_due_days: 1
    - code: assessment
      label: Assessment
      requires_assignment: true
      requires_scheduling: false
      default_due_days: 14
    - code: survey
      label: Survey
      requires_assignment: false
      requires_scheduling: false
      default_due_days: 0
    - code: form
      label: General Form
      requires_assignment: false
      requires_scheduling: false
      default_due_days: 0
```

### 6.7 FormTemplate

```yaml
# standards/models/forms/template.yaml
model:
  name: FormTemplate
  module: syn.forms
  table: forms_formtemplate
  inherits: [SecureBaseModel]

  doc: |
    Logical form template linking type, schema, and configuration.
    Provides stable reference for assignments and schedules.
    Per FORM-001 S10 Form Templates.

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, code]
        name: forms_template_tenant_code_idx
        unique: true
      - fields: [form_type, is_active]
        name: forms_template_type_active_idx
      - fields: [is_published]
        name: forms_template_published_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    name:
      type: CharField
      max_length: 200
      help_text: "Template display name"
    code:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Unique code per tenant"
    description:
      type: TextField
      blank: true
      help_text: "Template purpose and usage"

    # Type Association
    form_type:
      type: ForeignKey
      to: forms.FormTypeRegistry
      on_delete: PROTECT
      related_name: templates
      help_text: "Form type per FORM-001 S9"

    # Schema Reference
    current_schema:
      type: ForeignKey
      to: forms.FormSchemaVersion
      on_delete: PROTECT
      related_name: templates
      help_text: "Active schema version"

    # Status
    is_active:
      type: BooleanField
      default: true
    is_published:
      type: BooleanField
      default: false
    published_at:
      type: DateTimeField
      null: true
      blank: true

    # Configuration
    default_assignee_role:
      type: CharField
      max_length: 100
      blank: true
      help_text: "Default role for assignments"
    notification_config:
      type: JSONField
      default: dict
      blank: true
      help_text: "Notification preferences"
    metadata:
      type: JSONField
      default: dict
      blank: true

  methods:
    - name: upgrade_schema
      signature: "(self, new_schema: FormSchemaVersion) -> bool"
      doc: "Upgrade template to new schema version"
    - name: create_instance
      signature: "(self, assigned_to: User = None, due_date: datetime = None) -> FormInstance"
      doc: "Create form instance from template"
```

### 6.8 FormAssignment

```yaml
# standards/models/forms/assignment.yaml
model:
  name: FormAssignment
  module: syn.forms
  table: forms_formassignment
  inherits: [SecureBaseModel]

  doc: |
    Assignment of form to user for completion.
    Supports ad-hoc and scheduled assignments.
    Per FORM-001 S11 Form Assignments.

  meta:
    ordering: ["-assigned_at"]
    indexes:
      - fields: [tenant_id, assigned_to, status]
        name: forms_assign_user_status_idx
      - fields: [tenant_id, due_date, status]
        name: forms_assign_due_status_idx
      - fields: [schedule, status]
        name: forms_assign_schedule_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true

    # Assignment Target
    template:
      type: ForeignKey
      to: forms.FormTemplate
      on_delete: CASCADE
      related_name: assignments
    form_instance:
      type: ForeignKey
      to: forms.FormInstance
      on_delete: SET_NULL
      null: true
      blank: true
      related_name: assignment
      help_text: "Created form instance"

    # Assignee
    assigned_to:
      type: ForeignKey
      to: iam.User
      on_delete: CASCADE
      related_name: form_assignments
    assigned_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      related_name: form_assignments_made
    assigned_at:
      type: DateTimeField
      auto_now_add: true

    # Scheduling
    due_date:
      type: DateTimeField
      null: true
      blank: true
    schedule:
      type: ForeignKey
      to: forms.FormSchedule
      on_delete: SET_NULL
      null: true
      blank: true
      related_name: assignments
      help_text: "Source schedule for recurring assignments"

    # Status
    status:
      type: CharField
      max_length: 20
      default: "assigned"
      choices:
        - [assigned, Assigned]
        - [accepted, Accepted]
        - [in_progress, In Progress]
        - [completed, Completed]
        - [overdue, Overdue]
        - [escalated, Escalated]
        - [cancelled, Cancelled]

    # Completion
    started_at:
      type: DateTimeField
      null: true
      blank: true
    completed_at:
      type: DateTimeField
      null: true
      blank: true
    completion_notes:
      type: TextField
      blank: true

    # Context
    context:
      type: JSONField
      default: dict
      blank: true
      help_text: "Assignment-specific context"
    priority:
      type: CharField
      max_length: 20
      default: "normal"
      choices:
        - [low, Low]
        - [normal, Normal]
        - [high, High]
        - [urgent, Urgent]

  methods:
    - name: accept
      signature: "(self) -> bool"
      doc: "Mark assignment as accepted"
    - name: start
      signature: "(self) -> bool"
      doc: "Mark assignment as in progress"
    - name: complete
      signature: "(self, notes: str = '') -> bool"
      doc: "Mark assignment as completed"
    - name: is_overdue
      signature: "(self) -> bool"
      doc: "Check if assignment is past due"
```

### 6.9 FormSchedule

```yaml
# standards/models/forms/schedule.yaml
model:
  name: FormSchedule
  module: syn.forms
  table: forms_formschedule
  inherits: [SecureBaseModel]

  doc: |
    Recurring schedule for automatic form assignment.
    Integrates with Meridian scheduler.
    Per FORM-001 S12 Form Scheduling.

  meta:
    ordering: ["next_run_at"]
    indexes:
      - fields: [tenant_id, code]
        name: forms_sched_tenant_code_idx
        unique: true
      - fields: [is_active, next_run_at]
        name: forms_sched_active_next_idx
      - fields: [template]
        name: forms_sched_template_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true

    # Identity
    name:
      type: CharField
      max_length: 200
      help_text: "Schedule display name"
    code:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Unique code per tenant"
    description:
      type: TextField
      blank: true

    # Template Reference
    template:
      type: ForeignKey
      to: forms.FormTemplate
      on_delete: CASCADE
      related_name: schedules

    # Timing Configuration
    schedule_type:
      type: CharField
      max_length: 20
      choices:
        - [daily, Daily]
        - [weekly, Weekly]
        - [monthly, Monthly]
        - [quarterly, Quarterly]
        - [annual, Annual]
        - [cron, Cron Expression]
    cron_expression:
      type: CharField
      max_length: 100
      blank: true
      help_text: "Cron expression for custom schedules"
    timezone:
      type: CharField
      max_length: 50
      default: "UTC"
      help_text: "Schedule timezone"

    # Assignment Configuration
    assignee_type:
      type: CharField
      max_length: 20
      choices:
        - [user, Fixed User]
        - [role, Role-Based]
        - [rotation, Rotation]
        - [dynamic, Dynamic Rule]
    assignee_config:
      type: JSONField
      default: dict
      help_text: "Assignee resolution configuration"

    # Schedule Window
    start_date:
      type: DateField
      help_text: "When schedule becomes active"
    end_date:
      type: DateField
      null: true
      blank: true
      help_text: "When schedule ends (null = indefinite)"

    # Status
    is_active:
      type: BooleanField
      default: true
    last_run_at:
      type: DateTimeField
      null: true
      blank: true
    next_run_at:
      type: DateTimeField
      null: true
      blank: true

    # Behavior
    create_days_before:
      type: PositiveIntegerField
      default: 0
      help_text: "Days before due to create assignment"
    notification_config:
      type: JSONField
      default: dict
      blank: true

  methods:
    - name: calculate_next_run
      signature: "(self) -> datetime"
      doc: "Calculate next execution time"
    - name: execute
      signature: "(self) -> list[FormAssignment]"
      doc: "Execute schedule and create assignments"
    - name: resolve_assignees
      signature: "(self) -> list[User]"
      doc: "Resolve assignees based on configuration"
```

---

## Section 7: Binder Module Models (syn.binder)

### 7.1 BinderDocument

```yaml
# standards/models/binder/document.yaml
model:
  name: BinderDocument
  module: syn.binder
  table: binder_document
  inherits: [TenantAwareModel, AuditableMixin, SoftDeleteMixin]

  doc: |
    Controlled document with version control and hash chain integrity.
    Per BIND-001 S3 document lifecycle and S4 version control.
    Compliance: ISO 9001:2015 §7.5, 21 CFR Part 11

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [document_id, version]
        name: binder_doc_id_ver_idx
      - fields: [status]
        name: binder_doc_status_idx
      - fields: [document_type]
        name: binder_doc_type_idx
      - fields: [effective_date]
        name: binder_doc_effective_idx
    constraints:
      - type: unique
        fields: [document_id, version]
        name: unique_document_version

  fields:
    id:
      type: BigAutoField
      primary_key: true
    document_id:
      type: CharField
      max_length: 50
      db_index: true
      help_text: "Unique document identifier (e.g., SOP-001)"
    title:
      type: CharField
      max_length: 255
    document_type:
      type: CharField
      max_length: 50
      choices:
        - [policy, Policy]
        - [sop, Standard Operating Procedure]
        - [wi, Work Instruction]
        - [form, Form]
        - [spec, Specification]
        - [protocol, Protocol]
        - [report, Report]
        - [training, Training Material]
        - [competency, Competency Record]
        - [submission, Regulatory Submission]
        - [certificate, Certificate]
        - [diagram, Diagram]
        - [schema, Schema]
    content:
      type: TextField
      help_text: "Document content (markdown)"
    content_hash:
      type: CharField
      max_length: 64
      blank: true
      help_text: "SHA-256 hash of content"
    version:
      type: CharField
      max_length: 20
      default: "1.0"
      help_text: "Semantic version (MAJOR.MINOR[.PATCH])"
    integrity_hash:
      type: CharField
      max_length: 64
      blank: true
      help_text: "SHA-256 hash of content + metadata"
    previous_hash:
      type: CharField
      max_length: 64
      blank: true
      null: true
      help_text: "Hash of previous version (chain link)"
    supersedes:
      type: ForeignKey
      to: binder.BinderDocument
      on_delete: SET_NULL
      null: true
      blank: true
      related_name: superseded_by
    status:
      type: CharField
      max_length: 20
      default: "draft"
      db_index: true
      choices:
        - [draft, Draft]
        - [review, Under Review]
        - [approved, Approved]
        - [superseded, Superseded]
        - [obsolete, Obsolete]
        - [archived, Archived]
        - [rejected, Rejected]
    effective_date:
      type: DateTimeField
      null: true
      blank: true
    review_date:
      type: DateTimeField
      null: true
      blank: true
    author:
      type: CharField
      max_length: 255
    owner:
      type: CharField
      max_length: 255
    change_reason:
      type: TextField
      blank: true
    change_summary:
      type: TextField
      blank: true
    tags:
      type: JSONField
      default: list
    metadata:
      type: JSONField
      default: dict

  methods:
    - name: compute_content_hash
      signature: "(self) -> str"
      doc: "Compute SHA-256 of content"
    - name: compute_integrity_hash
      signature: "(self) -> str"
      doc: "Compute SHA-256 of content + metadata"
    - name: verify_integrity
      signature: "(self) -> bool"
      doc: "Verify hash chain integrity"
```

### 7.2 BinderSignature

```yaml
# standards/models/binder/signature.yaml
model:
  name: BinderSignature
  module: syn.binder
  table: binder_signature
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Electronic signature record for document approval.
    Per BIND-001 S6 electronic signatures and 21 CFR Part 11.

  meta:
    ordering: ["-signed_at"]
    indexes:
      - fields: [document, signature_type]
        name: binder_sig_doc_type_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    document:
      type: ForeignKey
      to: binder.BinderDocument
      on_delete: CASCADE
      related_name: signatures
    signer:
      type: ForeignKey
      to: iam.User
      on_delete: PROTECT
      related_name: document_signatures
    signature_type:
      type: CharField
      max_length: 30
      choices:
        - [author, Author]
        - [reviewer, Reviewer]
        - [approver, Approver]
        - [effective_approver, Effective Approver]
    signed_at:
      type: DateTimeField
      auto_now_add: true
    signature_hash:
      type: CharField
      max_length: 64
      help_text: "SHA-256 hash of document at signing"
    meaning:
      type: CharField
      max_length: 200
      help_text: "Signature meaning per 21 CFR Part 11 §11.50"
    ip_address:
      type: GenericIPAddressField
      null: true
      blank: true
    user_agent:
      type: CharField
      max_length: 500
      blank: true
    is_valid:
      type: BooleanField
      default: true

  methods:
    - name: verify_signature
      signature: "(self) -> bool"
      doc: "Verify signature against document hash"
```

### 7.3 TrainingRecord

```yaml
# standards/models/binder/training_record.yaml
model:
  name: TrainingRecord
  module: syn.binder
  table: binder_trainingrecord
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Training completion record linked to controlled documents.
    Per BIND-001 S9 training integration.

  meta:
    ordering: ["-completed_at"]
    unique_together: [[document, trainee]]

  fields:
    id:
      type: BigAutoField
      primary_key: true
    document:
      type: ForeignKey
      to: binder.BinderDocument
      on_delete: CASCADE
      related_name: training_records
    trainee:
      type: ForeignKey
      to: iam.User
      on_delete: CASCADE
      related_name: training_records
    trainer:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      blank: true
      related_name: conducted_trainings
    status:
      type: CharField
      max_length: 20
      default: "pending"
      choices:
        - [pending, Pending]
        - [in_progress, In Progress]
        - [completed, Completed]
        - [expired, Expired]
        - [exempted, Exempted]
    completed_at:
      type: DateTimeField
      null: true
      blank: true
    expires_at:
      type: DateTimeField
      null: true
      blank: true
    score:
      type: DecimalField
      max_digits: 5
      decimal_places: 2
      null: true
      blank: true
      help_text: "Assessment score if applicable"
    notes:
      type: TextField
      blank: true
    evidence:
      type: JSONField
      default: dict
      help_text: "Training completion evidence"
```

### 7.4 ChangeControlLog

```yaml
# standards/models/binder/change_control_log.yaml
model:
  name: ChangeControlLog
  module: syn.binder
  table: binder_changecontrollog
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Change control audit log for document modifications.
    Per BIND-001 S7 change control requirements.

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [document, change_type]
        name: binder_ccl_doc_type_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    document:
      type: ForeignKey
      to: binder.BinderDocument
      on_delete: CASCADE
      related_name: change_logs
    change_type:
      type: CharField
      max_length: 30
      choices:
        - [created, Created]
        - [updated, Updated]
        - [reviewed, Reviewed]
        - [approved, Approved]
        - [rejected, Rejected]
        - [superseded, Superseded]
        - [archived, Archived]
        - [restored, Restored]
    from_version:
      type: CharField
      max_length: 20
      blank: true
    to_version:
      type: CharField
      max_length: 20
      blank: true
    change_description:
      type: TextField
    justification:
      type: TextField
      blank: true
    impact_assessment:
      type: TextField
      blank: true
    changed_by:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
    correlation_id:
      type: UUIDField
      default: uuid.uuid4
      db_index: true
```

---

## Section 8: Event Module Models (syn.events)

### 8.1 EventRegistration

```yaml
# standards/models/events/registration.yaml
model:
  name: EventRegistration
  module: syn.events
  table: events_eventregistration
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Registry entry for event types and their handlers.
    Per EVT-002 event registration patterns.

  meta:
    ordering: ["namespace", "event_name"]
    unique_together: [[namespace, event_name, tenant_id]]

  fields:
    id:
      type: BigAutoField
      primary_key: true
    namespace:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Event namespace (e.g., forms, binder)"
    event_name:
      type: CharField
      max_length: 200
      db_index: true
      help_text: "Full event name (e.g., forms.instance.submitted)"
    description:
      type: TextField
      blank: true
    payload_schema:
      type: JSONField
      default: dict
      help_text: "JSON Schema for event payload"
    is_active:
      type: BooleanField
      default: true
    is_internal:
      type: BooleanField
      default: false
      help_text: "Internal system event (not exposed to API)"
    handler_path:
      type: CharField
      max_length: 255
      blank: true
      help_text: "Import path to handler function"
    retry_policy:
      type: JSONField
      default: dict
      help_text: "Retry configuration for failed handlers"
    version:
      type: CharField
      max_length: 20
      default: "1.0"

  methods:
    - name: get_handler
      signature: "(self) -> Callable"
      doc: "Import and return handler function"
    - name: validate_payload
      signature: "(self, payload: dict) -> bool"
      doc: "Validate payload against schema"
```

### 8.2 EventLog

```yaml
# standards/models/events/log.yaml
model:
  name: EventLog
  module: syn.events
  table: events_eventlog
  inherits: [TenantAwareModel]

  doc: |
    Immutable event log for audit trails.
    Per EVT-002 event persistence and AUD-001.

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [correlation_id]
        name: events_log_correlation_idx
      - fields: [event_name, created_at]
        name: events_log_name_time_idx
      - fields: [tenant_id, created_at]
        name: events_log_tenant_time_idx

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
      editable: false
    event_name:
      type: CharField
      max_length: 200
      db_index: true
    correlation_id:
      type: UUIDField
      db_index: true
    parent_correlation_id:
      type: UUIDField
      null: true
      blank: true
      db_index: true
    payload:
      type: JSONField
      default: dict
    source:
      type: CharField
      max_length: 100
      help_text: "Event source module"
    actor_id:
      type: UUIDField
      null: true
      blank: true
      help_text: "User or system that triggered event"
    actor_type:
      type: CharField
      max_length: 50
      default: "user"
      choices:
        - [user, User]
        - [system, System]
        - [reflex, Reflex]
        - [external, External]
    created_at:
      type: DateTimeField
      auto_now_add: true
      db_index: true
    processed_at:
      type: DateTimeField
      null: true
      blank: true
    status:
      type: CharField
      max_length: 20
      default: "pending"
      choices:
        - [pending, Pending]
        - [processing, Processing]
        - [completed, Completed]
        - [failed, Failed]
        - [retrying, Retrying]
    error_message:
      type: TextField
      blank: true
    retry_count:
      type: IntegerField
      default: 0
```

---

## Section 9: Audit Module Models (syn.audit)

### 9.1 AuditLog

```yaml
# standards/models/audit/audit_log.yaml
model:
  name: AuditLog
  module: syn.audit
  table: audit_auditlog
  inherits: [TenantAwareModel]

  doc: |
    Comprehensive audit log for compliance requirements.
    Per AUD-001 audit logging and SOC 2 CC7.2.

  meta:
    ordering: ["-timestamp"]
    indexes:
      - fields: [tenant_id, timestamp]
        name: audit_log_tenant_time_idx
      - fields: [action_type, timestamp]
        name: audit_log_action_time_idx
      - fields: [entity_type, entity_id]
        name: audit_log_entity_idx
      - fields: [actor_id]
        name: audit_log_actor_idx

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
      editable: false
    action_type:
      type: CharField
      max_length: 50
      db_index: true
      choices:
        - [CREATE, Create]
        - [READ, Read]
        - [UPDATE, Update]
        - [DELETE, Delete]
        - [LOGIN, Login]
        - [LOGOUT, Logout]
        - [ACCESS, Access]
        - [APPROVE, Approve]
        - [REJECT, Reject]
        - [EXPORT, Export]
        - [IMPORT, Import]
    entity_type:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Model or resource type"
    entity_id:
      type: CharField
      max_length: 100
      db_index: true
    entity_name:
      type: CharField
      max_length: 255
      blank: true
    actor_id:
      type: UUIDField
      null: true
      blank: true
      db_index: true
    actor_email:
      type: EmailField
      blank: true
    actor_ip:
      type: GenericIPAddressField
      null: true
      blank: true
    actor_user_agent:
      type: CharField
      max_length: 500
      blank: true
    timestamp:
      type: DateTimeField
      auto_now_add: true
      db_index: true
    old_values:
      type: JSONField
      default: dict
      blank: true
      help_text: "Previous field values"
    new_values:
      type: JSONField
      default: dict
      blank: true
      help_text: "New field values"
    changes:
      type: JSONField
      default: list
      blank: true
      help_text: "List of changed fields"
    metadata:
      type: JSONField
      default: dict
      blank: true
    correlation_id:
      type: UUIDField
      db_index: true
      default: uuid.uuid4
    session_id:
      type: CharField
      max_length: 100
      blank: true
```

### 9.2 SysLogEntry

```yaml
# standards/models/audit/syslog_entry.yaml
model:
  name: SysLogEntry
  module: syn.audit
  table: audit_syslogentry
  inherits: []

  doc: |
    System log entry for infrastructure and application logs.
    Per AUD-002 system logging requirements.

  meta:
    ordering: ["-timestamp"]
    indexes:
      - fields: [level, timestamp]
        name: syslog_level_time_idx
      - fields: [source, timestamp]
        name: syslog_source_time_idx

  fields:
    id:
      type: BigAutoField
      primary_key: true
    level:
      type: CharField
      max_length: 20
      db_index: true
      choices:
        - [DEBUG, Debug]
        - [INFO, Info]
        - [WARNING, Warning]
        - [ERROR, Error]
        - [CRITICAL, Critical]
    source:
      type: CharField
      max_length: 100
      db_index: true
      help_text: "Logger name or module"
    message:
      type: TextField
    timestamp:
      type: DateTimeField
      auto_now_add: true
      db_index: true
    exception:
      type: TextField
      blank: true
    stack_trace:
      type: TextField
      blank: true
    context:
      type: JSONField
      default: dict
      blank: true
    correlation_id:
      type: UUIDField
      null: true
      blank: true
      db_index: true
    tenant_id:
      type: UUIDField
      null: true
      blank: true
      db_index: true
```

### 9.3 Risk

```yaml
# standards/models/audit/risk.yaml
model:
  name: Risk
  module: syn.audit
  table: audit_risk
  inherits: [TenantAwareModel, AuditableMixin, SoftDeleteMixin]

  doc: |
    Risk register entry per RISK-002 risk management.
    Compliance: ISO 31000, SOC 2

  meta:
    ordering: ["-severity", "-created_at"]
    indexes:
      - fields: [status, severity]
        name: risk_status_sev_idx
      - fields: [category]
        name: risk_category_idx

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
      editable: false
    title:
      type: CharField
      max_length: 255
    description:
      type: TextField
    category:
      type: CharField
      max_length: 50
      db_index: true
      choices:
        - [operational, Operational]
        - [security, Security]
        - [compliance, Compliance]
        - [financial, Financial]
        - [strategic, Strategic]
        - [reputational, Reputational]
    likelihood:
      type: IntegerField
      default: 3
      help_text: "1-5 scale (1=rare, 5=almost certain)"
    impact:
      type: IntegerField
      default: 3
      help_text: "1-5 scale (1=negligible, 5=catastrophic)"
    severity:
      type: IntegerField
      default: 9
      help_text: "Computed: likelihood * impact"
    status:
      type: CharField
      max_length: 30
      default: "identified"
      choices:
        - [identified, Identified]
        - [assessed, Assessed]
        - [mitigating, Mitigating]
        - [monitoring, Monitoring]
        - [closed, Closed]
        - [accepted, Accepted]
    owner:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      blank: true
      related_name: owned_risks
    due_date:
      type: DateField
      null: true
      blank: true
    residual_likelihood:
      type: IntegerField
      null: true
      blank: true
    residual_impact:
      type: IntegerField
      null: true
      blank: true
    residual_severity:
      type: IntegerField
      null: true
      blank: true
    mitigation_plan:
      type: TextField
      blank: true
    controls:
      type: JSONField
      default: list
      help_text: "List of control references"

  methods:
    - name: calculate_severity
      signature: "(self) -> int"
      doc: "Compute severity from likelihood and impact"
```

### 9.4 Mitigation

```yaml
# standards/models/audit/mitigation.yaml
model:
  name: Mitigation
  module: syn.audit
  table: audit_mitigation
  inherits: [TenantAwareModel, AuditableMixin]

  doc: |
    Risk mitigation action per RISK-002.

  meta:
    ordering: ["-created_at"]

  fields:
    id:
      type: UUIDField
      primary_key: true
      default: uuid.uuid4
      editable: false
    risk:
      type: ForeignKey
      to: audit.Risk
      on_delete: CASCADE
      related_name: mitigations
    title:
      type: CharField
      max_length: 255
    description:
      type: TextField
    action_type:
      type: CharField
      max_length: 30
      choices:
        - [avoid, Avoid]
        - [transfer, Transfer]
        - [mitigate, Mitigate]
        - [accept, Accept]
    status:
      type: CharField
      max_length: 30
      default: "planned"
      choices:
        - [planned, Planned]
        - [in_progress, In Progress]
        - [completed, Completed]
        - [verified, Verified]
    assignee:
      type: ForeignKey
      to: iam.User
      on_delete: SET_NULL
      null: true
      blank: true
    due_date:
      type: DateField
      null: true
      blank: true
    completed_date:
      type: DateField
      null: true
      blank: true
    effectiveness:
      type: IntegerField
      null: true
      blank: true
      help_text: "1-5 scale post-implementation"
    evidence:
      type: JSONField
      default: dict
```

---

## Section 10: ERM Module Models (syn.erm)

### 10.1 ERM Registry Models

Per SYS-100 §8.7 and ERM-001 §5.0, all ERM taxonomies use registry models:

```yaml
# standards/models/erm/registries/party_type_registry.yaml
model:
  name: PartyTypeRegistry
  module: syn.erm
  table: erm_party_type_registry
  inherits: [TenantScopedModel]

  doc: |
    User-defined party type taxonomy per SYS-100 §8.7.
    Seed values: customer, supplier, partner, regulator, investor, prospect

  fields:
    code: { type: CharField, max_length: 50, db_index: true }
    label: { type: CharField, max_length: 100 }
    display_order: { type: PositiveIntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }
```

**Registry Models:**

| Registry | Table | Seed Values |
|----------|-------|-------------|
| PartyTypeRegistry | erm_party_type_registry | customer, supplier, partner, regulator |
| TierRegistry | erm_tier_registry | strategic, key, standard, transactional |
| StatusRegistry | erm_status_registry | prospect, active, at_risk, churned, terminated |
| ContactRoleRegistry | erm_contact_role_registry | decision_maker, influencer, champion, user |
| InteractionTypeRegistry | erm_interaction_type_registry | meeting, call, email, support_ticket |
| OutcomeRegistry | erm_outcome_registry | positive, neutral, negative, follow_up_required |
| SentimentRegistry | erm_sentiment_registry | very_positive, positive, neutral, negative |

### 10.2 ExternalParty

```yaml
# standards/models/erm/external_party.yaml
model:
  name: ExternalParty
  module: syn.erm
  table: erm_external_party
  inherits: [SecureBaseModel]

  doc: |
    External party entity per ERM-001 §4.1.
    Compliance: ISO 9001:2015 §8.4, ISO 27001:2022 A.15

  meta:
    ordering: ["-created_at"]
    indexes:
      - fields: [tenant_id, status]
      - fields: [tenant_id, party_type]
      - fields: [tenant_id, tier]

  fields:
    name: { type: CharField, max_length: 255 }
    party_type: { type: ForeignKey, to: erm.PartyTypeRegistry, on_delete: PROTECT }
    tier: { type: ForeignKey, to: erm.TierRegistry, on_delete: PROTECT }
    status: { type: ForeignKey, to: erm.StatusRegistry, on_delete: PROTECT }
    health_score: { type: DecimalField, max_digits: 5, decimal_places: 2, default: "50.00" }
    owner_domain: { type: ForeignKey, to: org.OrgDomain, on_delete: SET_NULL, null: true }
    last_interaction_at: { type: DateTimeField, null: true }
```

### 10.3 Contact

```yaml
# standards/models/erm/contact.yaml
model:
  name: Contact
  module: syn.erm
  table: erm_contact
  inherits: [SecureBaseModel]

  doc: |
    Individual contact at external party per ERM-001 §4.2.

  fields:
    party: { type: ForeignKey, to: erm.ExternalParty, on_delete: CASCADE }
    first_name: { type: CharField, max_length: 100 }
    last_name: { type: CharField, max_length: 100 }
    email: { type: EmailField, blank: true }
    role: { type: ForeignKey, to: erm.ContactRoleRegistry, on_delete: PROTECT }
    is_primary: { type: BooleanField, default: false }
    is_active: { type: BooleanField, default: true }
```

### 10.4 Interaction

```yaml
# standards/models/erm/interaction.yaml
model:
  name: Interaction
  module: syn.erm
  table: erm_interaction
  inherits: [SecureBaseModel]

  doc: |
    Recorded touchpoint with external party per ERM-001 §6.1.

  meta:
    ordering: ["-occurred_at"]
    indexes:
      - fields: [tenant_id, party, occurred_at]
      - fields: [correlation_id]

  fields:
    party: { type: ForeignKey, to: erm.ExternalParty, on_delete: CASCADE }
    contact: { type: ForeignKey, to: erm.Contact, on_delete: SET_NULL, null: true }
    interaction_type: { type: ForeignKey, to: erm.InteractionTypeRegistry, on_delete: PROTECT }
    channel: { type: CharField, max_length: 30, choices: [in_person, phone, video, email, portal] }
    direction: { type: CharField, max_length: 20, choices: [inbound, outbound] }
    occurred_at: { type: DateTimeField }
    summary: { type: TextField }
    outcome: { type: ForeignKey, to: erm.OutcomeRegistry, on_delete: PROTECT }
    sentiment: { type: ForeignKey, to: erm.SentimentRegistry, on_delete: PROTECT, null: true }
    correlation_id: { type: UUIDField, db_index: true }
```

**Reference:** ERM-002 §3 for complete model specifications

---

## Section 11: Task Module Models (syn.task)

### 11.1 Task Registry Models

Per **SYS-100 §8.7** (Polymorphic Taxonomy Principle), task taxonomies use registry models:

```yaml
# standards/models/task/status_registry.yaml
model:
  name: TaskStatus
  module: syn.task
  table: task_status_registry
  doc: "Task status taxonomy per TASK-001 §4.3.1"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    color: { type: CharField, max_length: 7, blank: true }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }
    is_terminal: { type: BooleanField, default: false }

# standards/models/task/priority_registry.yaml
model:
  name: TaskPriority
  module: syn.task
  table: task_priority_registry
  doc: "Task priority taxonomy per TASK-001 §4.3.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    color: { type: CharField, max_length: 7, blank: true }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }

# standards/models/task/type_registry.yaml
model:
  name: TaskType
  module: syn.task
  table: task_type_registry
  doc: "Task type taxonomy per TASK-001 §4.3.3"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    color: { type: CharField, max_length: 7, blank: true }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }
    default_priority: { type: ForeignKey, to: task.TaskPriority, on_delete: SET_NULL, null: true }
```

### 11.2 Task Model

```yaml
# standards/models/task/task.yaml
model:
  name: Task
  module: syn.task
  table: task_task
  inherits: [TenantScopedModel, AuditableMixin]
  manager: TaskManager
  doc: "Cognitive task entity per TASK-001 §4.1"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }
    parent_correlation_id: { type: UUIDField, null: true, db_index: true }
    title: { type: CharField, max_length: 255 }
    description: { type: TextField, blank: true }
    status: { type: ForeignKey, to: task.TaskStatus, on_delete: PROTECT }
    priority: { type: ForeignKey, to: task.TaskPriority, on_delete: PROTECT }
    task_type: { type: ForeignKey, to: task.TaskType, on_delete: PROTECT }
    project: { type: ForeignKey, to: task.Project, on_delete: SET_NULL, null: true }
    owner: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: owned_tasks }
    assignee: { type: ForeignKey, to: auth.User, on_delete: SET_NULL, null: true, related_name: assigned_tasks }
    due_date: { type: DateField, null: true }
    started_at: { type: DateTimeField, null: true }
    completed_at: { type: DateTimeField, null: true }
    is_deleted: { type: BooleanField, default: false }

  indexes:
    - fields: [tenant_id, status]
    - fields: [tenant_id, assignee]
    - fields: [tenant_id, due_date]
    - fields: [tenant_id, project]
```

### 11.3 Project Models

```yaml
# standards/models/task/project.yaml
model:
  name: Project
  module: syn.task
  table: task_project
  inherits: [TenantScopedModel, AuditableMixin]
  manager: ProjectManager
  doc: "Project entity per TASK-001 §17.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }
    parent_correlation_id: { type: UUIDField, null: true, db_index: true }
    code: { type: CharField, max_length: 32 }
    name: { type: CharField, max_length: 255 }
    description: { type: TextField, blank: true }
    status: { type: ForeignKey, to: task.ProjectStatus, on_delete: PROTECT }
    priority: { type: ForeignKey, to: task.ProjectPriority, on_delete: PROTECT, null: true }
    owner: { type: ForeignKey, to: auth.User, on_delete: PROTECT }
    start_date: { type: DateField, null: true }
    target_date: { type: DateField, null: true }
    completed_at: { type: DateTimeField, null: true }
    is_deleted: { type: BooleanField, default: false }

  constraints:
    - type: UniqueConstraint
      fields: [tenant_id, code]
      name: unique_project_code_per_tenant

# standards/models/task/project_status_registry.yaml
model:
  name: ProjectStatus
  module: syn.task
  table: task_project_status_registry
  doc: "Project status taxonomy per TASK-001 §17.3.1"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    color: { type: CharField, max_length: 7, blank: true }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }
    is_terminal: { type: BooleanField, default: false }

# standards/models/task/project_priority_registry.yaml
model:
  name: ProjectPriority
  module: syn.task
  table: task_project_priority_registry
  doc: "Project priority taxonomy per TASK-001 §17.3.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    color: { type: CharField, max_length: 7, blank: true }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }
```

### 11.4 Task Linking Models

```yaml
# standards/models/task/link.yaml
model:
  name: TaskLink
  module: syn.task
  table: task_link
  inherits: [TenantScopedModel]
  doc: "Task relationship link per TASK-001 §18.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }
    source_task: { type: ForeignKey, to: task.Task, on_delete: CASCADE, related_name: outgoing_links }
    target_task: { type: ForeignKey, to: task.Task, on_delete: CASCADE, related_name: incoming_links }
    link_type: { type: ForeignKey, to: task.TaskLinkType, on_delete: PROTECT }
    created_by: { type: ForeignKey, to: auth.User, on_delete: PROTECT }
    notes: { type: TextField, blank: true }

  constraints:
    - type: UniqueConstraint
      fields: [source_task, target_task, link_type]
      name: unique_task_link
    - type: CheckConstraint
      check: source_task != target_task
      name: no_self_link

# standards/models/task/link_type_registry.yaml
model:
  name: TaskLinkType
  module: syn.task
  table: task_link_type_registry
  doc: "Task link type taxonomy per TASK-001 §18.3"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    reverse_label: { type: CharField, max_length: 64 }
    is_blocking: { type: BooleanField, default: false }
    is_hierarchical: { type: BooleanField, default: false }
    is_active: { type: BooleanField, default: true }
```

### 11.5 Task Type Event Binding

```yaml
# standards/models/task/type_event_binding.yaml
model:
  name: TaskTypeEventBinding
  module: syn.task
  table: task_type_event_binding
  inherits: [TenantScopedModel]
  doc: "Task type event binding per TASK-001 §19.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    task_type: { type: ForeignKey, to: task.TaskType, on_delete: CASCADE }
    event_type: { type: CharField, max_length: 128 }
    trigger_phase: { type: CharField, max_length: 32, choices: [created, assigned, started, completed, overdue] }
    payload_template: { type: JSONField, default: dict }
    is_active: { type: BooleanField, default: true }

  constraints:
    - type: UniqueConstraint
      fields: [tenant_id, task_type, event_type, trigger_phase]
      name: unique_task_type_event_binding
```

### 11.6 Audit Models

```yaml
# standards/models/task/comment.yaml
model:
  name: TaskComment
  module: syn.task
  table: task_comment
  inherits: [TenantScopedModel, AuditableMixin, SoftDeleteMixin]
  doc: "Task comment per TASK-001 §4.5"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }
    task: { type: ForeignKey, to: task.Task, on_delete: CASCADE }
    author: { type: ForeignKey, to: auth.User, on_delete: PROTECT }
    content: { type: TextField }

# standards/models/task/log.yaml
model:
  name: TaskLog
  module: syn.task
  table: task_log
  inherits: [TenantScopedModel]
  immutable: true
  doc: "Immutable task audit log per TASK-001 §4.6"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, db_index: true }
    task: { type: ForeignKey, to: task.Task, on_delete: CASCADE }
    action: { type: CharField, max_length: 32 }
    actor: { type: ForeignKey, to: auth.User, on_delete: PROTECT }
    before_snapshot: { type: JSONField, null: true }
    after_snapshot: { type: JSONField }
    changes: { type: JSONField, default: dict }
    reason: { type: TextField, blank: true }
    timestamp: { type: DateTimeField, auto_now_add: true }
```

**Reference:** TASK-001 §4 for entity definitions, TASK-002 §4-19 for implementation details

---

## Section 12: SOP Module Models (syn.sop)

### 12.1 DocumentType

```yaml
name: DocumentType
module: syn.sop
table: sop_document_type_registry
doc: "Document type registry per SOP-001 §4.1"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  code: { type: CharField, max_length: 32, unique: true }
  label: { type: CharField, max_length: 128 }
  description: { type: TextField, blank: true }
  template_schema: { type: JSONField, default: dict, blank: true }
  numbering_pattern: { type: CharField, max_length: 64, blank: true }
  requires_approval: { type: BooleanField, default: true }
  approval_levels: { type: IntegerField, default: 1 }
  retention_days: { type: IntegerField, null: true, blank: true }
  is_system: { type: BooleanField, default: false }
  is_active: { type: BooleanField, default: true }
  weight: { type: IntegerField, default: 0 }

meta:
  ordering: [weight, label]
  verbose_name_plural: "Document Types"
```

### 12.2 DocumentStatus

```yaml
name: DocumentStatus
module: syn.sop
table: sop_document_status_registry
doc: "Document status registry per SOP-001 §5.3"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  code: { type: CharField, max_length: 32, unique: true }
  label: { type: CharField, max_length: 64 }
  color: { type: CharField, max_length: 7, blank: true }
  weight: { type: IntegerField, default: 0 }
  is_active: { type: BooleanField, default: true }
  is_terminal: { type: BooleanField, default: false }

meta:
  ordering: [weight, label]
  verbose_name_plural: "Document Statuses"
```

### 12.3 Document

```yaml
name: Document
module: syn.sop
table: sop_document
inherits: [TenantScopedModel, AuditableMixin]
manager: DocumentManager
doc: "Authored document entity per SOP-001 §5.2"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  correlation_id: { type: UUIDField, default: uuid4, db_index: true }
  parent_correlation_id: { type: UUIDField, null: true, blank: true, db_index: true }
  document_id: { type: CharField, max_length: 32 }
  document_type: { type: ForeignKey, to: sop.DocumentType, on_delete: PROTECT }
  parent_document: { type: ForeignKey, to: self, on_delete: SET_NULL, null: true, blank: true, related_name: child_documents }
  title: { type: CharField, max_length: 255 }
  description: { type: TextField, blank: true }
  status: { type: ForeignKey, to: sop.DocumentStatus, on_delete: PROTECT }
  owner: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: owned_sop_documents }
  owner_org_unit: { type: ForeignKey, to: org.OrgUnit, on_delete: SET_NULL, null: true, blank: true }
  effective_date: { type: DateField, null: true, blank: true }
  review_date: { type: DateField, null: true, blank: true }
  classification: { type: ForeignKey, to: sop.ClassificationLevel, on_delete: PROTECT, null: true, blank: true }
  current_version: { type: ForeignKey, to: sop.DocumentVersion, on_delete: SET_NULL, null: true, blank: true, related_name: "+" }
  is_deleted: { type: BooleanField, default: false }

constraints:
  - type: UniqueConstraint
    fields: [tenant_id, document_id]
    name: unique_sop_document_id_per_tenant

indexes:
  - fields: [tenant_id, status]
  - fields: [tenant_id, document_type]
  - fields: [correlation_id]
```

### 12.4 Section

```yaml
name: Section
module: syn.sop
table: sop_section
inherits: [TenantScopedModel, AuditableMixin]
doc: "Versioned content block per SOP-001 §6.1"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  correlation_id: { type: UUIDField, default: uuid4, db_index: true }
  document: { type: ForeignKey, to: sop.Document, on_delete: CASCADE, related_name: sections }
  code: { type: CharField, max_length: 32 }
  title: { type: CharField, max_length: 255 }
  content: { type: TextField, blank: true }
  section_number: { type: CharField, max_length: 16, blank: true }
  weight: { type: IntegerField, default: 0 }
  parent_section: { type: ForeignKey, to: self, on_delete: CASCADE, null: true, blank: true, related_name: child_sections }
  is_required: { type: BooleanField, default: false }
  is_locked: { type: BooleanField, default: false }
  version: { type: IntegerField, default: 1 }

constraints:
  - type: UniqueConstraint
    fields: [document, code, version]
    name: unique_sop_section_version

indexes:
  - fields: [document, weight]
  - fields: [correlation_id]

meta:
  ordering: [weight, section_number]
```

### 12.5 DocumentVersion

```yaml
name: DocumentVersion
module: syn.sop
table: sop_document_version
inherits: [TenantScopedModel]
immutable: true
doc: "Immutable version snapshot per SOP-001 §8.3"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  correlation_id: { type: UUIDField, default: uuid4, db_index: true }
  document: { type: ForeignKey, to: sop.Document, on_delete: CASCADE, related_name: versions }
  version_number: { type: CharField, max_length: 16 }
  content_snapshot: { type: JSONField }
  section_versions: { type: JSONField, default: dict }
  content_hash: { type: CharField, max_length: 64 }
  approved_at: { type: DateTimeField, null: true }
  approved_by: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: approved_sop_versions }
  effective_from: { type: DateField, null: true, blank: true }
  effective_until: { type: DateField, null: true, blank: true }
  change_summary: { type: TextField, blank: true }

constraints:
  - type: UniqueConstraint
    fields: [document, version_number]
    name: unique_sop_version_number

meta:
  ordering: ["-approved_at"]
```

### 12.6 DocumentExport

```yaml
name: DocumentExport
module: syn.sop
table: sop_export
inherits: [TenantScopedModel]
doc: "Export record per SOP-001 §9.2"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  correlation_id: { type: UUIDField, default: uuid4, db_index: true }
  parent_correlation_id: { type: UUIDField, db_index: true }
  document_version: { type: ForeignKey, to: sop.DocumentVersion, on_delete: CASCADE, related_name: exports }
  format: { type: CharField, max_length: 16, choices: [markdown, pdf, docx, html] }
  file_path: { type: CharField, max_length: 512 }
  file_hash: { type: CharField, max_length: 64 }
  file_size: { type: IntegerField }
  generated_at: { type: DateTimeField, auto_now_add: true }
  generated_by: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: sop_exports }
  options: { type: JSONField, default: dict, blank: true }

indexes:
  - fields: [document_version, format]
  - fields: [correlation_id]

meta:
  ordering: ["-generated_at"]
```

### 12.7 DocumentApproval

```yaml
name: DocumentApproval
module: syn.sop
table: sop_approval
inherits: [TenantScopedModel]
doc: "Approval record per SOP-001 §10.2"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  correlation_id: { type: UUIDField, default: uuid4, db_index: true }
  document: { type: ForeignKey, to: sop.Document, on_delete: CASCADE, related_name: approvals }
  version_snapshot: { type: ForeignKey, to: sop.DocumentVersion, on_delete: CASCADE, related_name: approvals }
  stage: { type: IntegerField }
  approver: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: sop_approval_assignments }
  status: { type: CharField, max_length: 16, choices: [pending, approved, rejected], default: pending }
  decision_at: { type: DateTimeField, null: true, blank: true }
  comments: { type: TextField, blank: true }
  signature: { type: ForeignKey, to: binder.Signature, on_delete: SET_NULL, null: true, blank: true }

constraints:
  - type: UniqueConstraint
    fields: [document, version_snapshot, stage, approver]
    name: unique_sop_approval_assignment

meta:
  ordering: [stage, "-decision_at"]
```

### 12.8 DocumentAuditAssignment

```yaml
name: DocumentAuditAssignment
module: syn.sop
table: sop_audit_assignment
inherits: [TenantScopedModel]
doc: "Audit form assignment per SOP-001 §7.3"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  document: { type: ForeignKey, to: sop.Document, on_delete: CASCADE, related_name: audit_assignments }
  form_schema: { type: ForeignKey, to: forms.FormSchemaVersion, on_delete: PROTECT }
  audit_type: { type: ForeignKey, to: sop.AuditType, on_delete: PROTECT }
  frequency: { type: CharField, max_length: 32, blank: true }
  next_due: { type: DateField, null: true, blank: true }
  assigned_to: { type: ForeignKey, to: auth.User, on_delete: SET_NULL, null: true, blank: true }
  is_active: { type: BooleanField, default: true }

indexes:
  - fields: [document, is_active]
  - fields: [next_due]

meta:
  ordering: [next_due]
```

### 12.9 ClassificationLevel

```yaml
name: ClassificationLevel
module: syn.sop
table: sop_classification_level
doc: "Document classification registry per SOP-001 §5.2"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  code: { type: CharField, max_length: 32, unique: true }
  label: { type: CharField, max_length: 64 }
  description: { type: TextField, blank: true }
  weight: { type: IntegerField, default: 0 }
  color: { type: CharField, max_length: 7, blank: true }
  is_active: { type: BooleanField, default: true }

meta:
  ordering: [weight, label]
  verbose_name_plural: "Classification Levels"
```

### 12.10 AuditType

```yaml
name: AuditType
module: syn.sop
table: sop_audit_type
doc: "Audit type registry per SOP-001 §7.3"

fields:
  id: { type: UUIDField, primary_key: true, default: uuid4 }
  code: { type: CharField, max_length: 32, unique: true }
  label: { type: CharField, max_length: 128 }
  description: { type: TextField, blank: true }
  default_frequency: { type: CharField, max_length: 32, blank: true }
  is_active: { type: BooleanField, default: true }
  weight: { type: IntegerField, default: 0 }

meta:
  ordering: [weight, label]
  verbose_name_plural: "Audit Types"
```

**Reference:** SOP-001 §4-12 for entity definitions, SOP-002 §3-10 for implementation details

---

## Section 13: RISK Module Models (syn.risk)

### 13.1 Risk Registry Models

Per **SYS-100 §8.7** (Polymorphic Taxonomy Principle), risk taxonomies use registry models for generic FMEA:

```yaml
# standards/models/risk/category_registry.yaml
model:
  name: RiskCategory
  module: syn.risk
  table: risk_category_registry
  doc: "Risk category taxonomy per RISK-001 §5.3 - Generic for system/manufacturing/safety"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 128 }
    description: { type: TextField, blank: true }
    domain: { type: CharField, max_length: 32, choices: [system, manufacturing, safety, compliance, operational], db_index: true }
    color: { type: CharField, max_length: 7, blank: true }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }
    is_system: { type: BooleanField, default: false }

  meta:
    ordering: [domain, weight, label]
    verbose_name_plural: "Risk Categories"

# standards/models/risk/scope_registry.yaml
model:
  name: RiskScope
  module: syn.risk
  table: risk_scope_registry
  doc: "Risk scope taxonomy per RISK-001 §5.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    description: { type: TextField, blank: true }
    requires_approval_level: { type: IntegerField, default: 1 }
    weight: { type: IntegerField, default: 0 }
    is_active: { type: BooleanField, default: true }

# standards/models/risk/level_registry.yaml
model:
  name: RiskLevel
  module: syn.risk
  table: risk_level_registry
  doc: "Risk level thresholds per RISK-001 §6.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    rpn_min: { type: IntegerField }
    rpn_max: { type: IntegerField }
    color: { type: CharField, max_length: 7 }
    requires_escalation: { type: BooleanField, default: false }
    review_frequency_days: { type: IntegerField, default: 365 }
    weight: { type: IntegerField, default: 0 }

# standards/models/risk/status_registry.yaml
model:
  name: RiskStatus
  module: syn.risk
  table: risk_status_registry
  doc: "Risk status taxonomy per RISK-001 §5.4"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    code: { type: CharField, max_length: 32, unique: true }
    label: { type: CharField, max_length: 64 }
    color: { type: CharField, max_length: 7, blank: true }
    is_active: { type: BooleanField, default: true }
    is_terminal: { type: BooleanField, default: false }
    allows_mitigation: { type: BooleanField, default: true }
    weight: { type: IntegerField, default: 0 }
```

### 13.2 Risk Model

```yaml
# standards/models/risk/risk.yaml
model:
  name: Risk
  module: syn.risk
  table: risk_risk
  inherits: [TenantScopedModel, AuditableMixin]
  manager: RiskManager
  doc: "FMEA risk record per RISK-001 §5.4 - Generic for system/manufacturing/safety"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }
    parent_correlation_id: { type: UUIDField, null: true, db_index: true }

    # Risk identification
    risk_id: { type: CharField, max_length: 32, db_index: true }
    title: { type: CharField, max_length: 255 }
    description: { type: TextField, blank: true }

    # Taxonomy references
    category: { type: ForeignKey, to: risk.RiskCategory, on_delete: PROTECT }
    scope: { type: ForeignKey, to: risk.RiskScope, on_delete: PROTECT }
    status: { type: ForeignKey, to: risk.RiskStatus, on_delete: PROTECT }
    level: { type: ForeignKey, to: risk.RiskLevel, on_delete: SET_NULL, null: true }

    # FMEA Scores (1-10 clamped)
    frequency: { type: SmallIntegerField, validators: [MinValueValidator(1), MaxValueValidator(10)], default: 1 }
    severity: { type: SmallIntegerField, validators: [MinValueValidator(1), MaxValueValidator(10)], default: 1 }
    detection: { type: SmallIntegerField, validators: [MinValueValidator(1), MaxValueValidator(10)], default: 1 }
    rpn: { type: IntegerField, db_index: true, default: 1 }

    # Generic FMEA fields (manufacturing/safety)
    failure_mode: { type: TextField, blank: true, help_text: "Potential failure mode description" }
    failure_cause: { type: TextField, blank: true, help_text: "Root cause analysis" }
    failure_effect: { type: TextField, blank: true, help_text: "Effect on system/product/user" }
    current_controls: { type: TextField, blank: true, help_text: "Existing detection/prevention controls" }

    # Risk owner
    owner: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: owned_risks }
    owner_org_unit: { type: ForeignKey, to: org.OrgUnit, on_delete: SET_NULL, null: true }

    # Review tracking
    next_review_date: { type: DateField, null: true }
    last_review_date: { type: DateField, null: true }

    # CTG Integration
    linked_ctg_correlation_id: { type: UUIDField, null: true, db_index: true }

    # Compliance Integration
    linked_control: { type: ForeignKey, to: compliance.Control, on_delete: SET_NULL, null: true }

    # Task Integration (RISK→TASK interop)
    linked_task: { type: ForeignKey, to: task.Task, on_delete: SET_NULL, null: true, related_name: linked_risks }
    auto_create_task: { type: BooleanField, default: false, help_text: "Auto-create task on high RPN" }

    # Source reference (for imported risks)
    source_document: { type: ForeignKey, to: sop.Document, on_delete: SET_NULL, null: true }
    source_reference: { type: CharField, max_length: 255, blank: true }

    is_deleted: { type: BooleanField, default: false }

  indexes:
    - fields: [tenant_id, rpn]
    - fields: [tenant_id, status]
    - fields: [tenant_id, category]
    - fields: [tenant_id, scope]
    - fields: [tenant_id, owner]
    - fields: [rpn, status]
    - fields: [correlation_id]
    - fields: [linked_task]

  constraints:
    - type: UniqueConstraint
      fields: [tenant_id, risk_id]
      name: unique_risk_id_per_tenant

  methods:
    clamp_scores: "Clamp F/S/D to [1,10] per RISK-001 §4.3"
    calculate_rpn: "Compute RPN = F×S×D per RISK-001 §6.1"
    get_risk_level: "Determine level from RPN thresholds"
    to_event_payload: "Convert to Cortex event payload"
```

### 13.3 Mitigation Model

```yaml
# standards/models/risk/mitigation.yaml
model:
  name: Mitigation
  module: syn.risk
  table: risk_mitigation
  inherits: [TenantScopedModel, AuditableMixin]
  doc: "Risk mitigation action per RISK-001 §7.2"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }

    risk: { type: ForeignKey, to: risk.Risk, on_delete: CASCADE, related_name: mitigations }

    # Mitigation details
    action: { type: CharField, max_length: 500 }
    description: { type: TextField, blank: true }
    treatment_type: { type: CharField, max_length: 32, choices: [avoid, reduce, transfer, accept], default: reduce }

    # Ownership
    owner: { type: CharField, max_length: 120, blank: true }
    assigned_to: { type: ForeignKey, to: auth.User, on_delete: SET_NULL, null: true }

    # Timeline
    due_date: { type: DateField, null: true }
    completed_at: { type: DateTimeField, null: true }

    # Effectiveness
    effectiveness: { type: SmallIntegerField, validators: [MinValueValidator(1), MaxValueValidator(10)], default: 5 }
    verified_effectiveness: { type: SmallIntegerField, null: true }

    # Status
    status: { type: CharField, max_length: 32, choices: [planned, in_progress, done, failed, cancelled], default: planned, db_index: true }

    # Task Integration
    linked_task: { type: ForeignKey, to: task.Task, on_delete: SET_NULL, null: true, related_name: linked_mitigations }

  indexes:
    - fields: [risk, status]
    - fields: [tenant_id, status]
    - fields: [tenant_id, due_date]
    - fields: [assigned_to, status]
    - fields: [linked_task]
```

### 13.4 RiskReview Model

```yaml
# standards/models/risk/review.yaml
model:
  name: RiskReview
  module: syn.risk
  table: risk_review
  inherits: [TenantScopedModel]
  immutable: true
  doc: "Append-only risk review per RISK-001 §8.2, AUD-001 §5"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }

    risk: { type: ForeignKey, to: risk.Risk, on_delete: CASCADE, related_name: reviews }

    # Snapshot at review time
    rpn_at_review: { type: IntegerField }
    frequency_at_review: { type: SmallIntegerField }
    severity_at_review: { type: SmallIntegerField }
    detection_at_review: { type: SmallIntegerField }
    status_at_review: { type: CharField, max_length: 32 }

    # Review details
    reviewer: { type: ForeignKey, to: auth.User, on_delete: PROTECT }
    review_type: { type: CharField, max_length: 32, choices: [periodic, ad_hoc, incident, mitigation, closure], default: periodic }
    notes: { type: TextField, blank: true }
    findings: { type: TextField, blank: true }

    # Decision
    approved: { type: BooleanField, default: false, db_index: true }
    recommendation: { type: CharField, max_length: 32, choices: [maintain, escalate, close, mitigate], blank: true }

    # Immutable timestamp
    reviewed_at: { type: DateTimeField, auto_now_add: true, db_index: true }

    # Signature (optional electronic signature)
    signature: { type: ForeignKey, to: binder.Signature, on_delete: SET_NULL, null: true }

  indexes:
    - fields: [risk, reviewed_at]
    - fields: [tenant_id, approved]
    - fields: [reviewer, reviewed_at]

  meta:
    ordering: ["-reviewed_at"]
```

### 13.5 RiskAssessment Model

```yaml
# standards/models/risk/assessment.yaml
model:
  name: RiskAssessment
  module: syn.risk
  table: risk_assessment
  inherits: [TenantScopedModel, AuditableMixin]
  doc: "FMEA assessment session for manufacturing/safety per RISK-001 §4.1"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }
    correlation_id: { type: UUIDField, default: uuid4, db_index: true }

    # Assessment identification
    code: { type: CharField, max_length: 32 }
    title: { type: CharField, max_length: 255 }
    description: { type: TextField, blank: true }

    # Scope
    assessment_type: { type: CharField, max_length: 32, choices: [process_fmea, design_fmea, system_fmea, safety_fmea], default: process_fmea }
    domain: { type: CharField, max_length: 32, choices: [manufacturing, product, system, safety], db_index: true }

    # Target reference
    source_document: { type: ForeignKey, to: sop.Document, on_delete: SET_NULL, null: true }
    target_process: { type: CharField, max_length: 255, blank: true }
    target_product: { type: CharField, max_length: 255, blank: true }

    # Team
    lead: { type: ForeignKey, to: auth.User, on_delete: PROTECT, related_name: led_assessments }
    team_members: { type: ManyToManyField, to: auth.User, blank: true, related_name: team_assessments }

    # Status and dates
    status: { type: CharField, max_length: 32, choices: [draft, in_progress, review, approved, closed], default: draft, db_index: true }
    started_at: { type: DateTimeField, null: true }
    completed_at: { type: DateTimeField, null: true }

    # Summary metrics (computed)
    total_risks: { type: IntegerField, default: 0 }
    critical_risks: { type: IntegerField, default: 0 }
    high_risks: { type: IntegerField, default: 0 }
    avg_rpn: { type: FloatField, default: 0.0 }

  indexes:
    - fields: [tenant_id, status]
    - fields: [tenant_id, domain]
    - fields: [tenant_id, lead]

  constraints:
    - type: UniqueConstraint
      fields: [tenant_id, code]
      name: unique_assessment_code_per_tenant
```

### 13.6 RiskTaskBinding Model

```yaml
# standards/models/risk/task_binding.yaml
model:
  name: RiskTaskBinding
  module: syn.risk
  table: risk_task_binding
  inherits: [TenantScopedModel]
  doc: "Risk-to-Task automatic binding configuration per TASK-001 §18"

  fields:
    id: { type: UUIDField, primary_key: true, default: uuid4 }

    # Trigger conditions
    trigger_level: { type: ForeignKey, to: risk.RiskLevel, on_delete: CASCADE }
    trigger_category: { type: ForeignKey, to: risk.RiskCategory, on_delete: SET_NULL, null: true }

    # Task template
    task_type: { type: ForeignKey, to: task.TaskType, on_delete: PROTECT }
    task_priority: { type: ForeignKey, to: task.TaskPriority, on_delete: PROTECT }
    task_title_template: { type: CharField, max_length: 255, default: "[RISK] {risk_title}" }
    assign_to_owner: { type: BooleanField, default: true }
    due_days_offset: { type: IntegerField, default: 7 }

    is_active: { type: BooleanField, default: true }

  indexes:
    - fields: [tenant_id, trigger_level]
    - fields: [is_active]
```

**Reference:** RISK-001 §4-10 for FMEA methodology, RISK-002 §2-8 for implementation, TASK-001 §18 for task interop

---

## Section 14: Model Summary

### 14.1 Models by Module

| Module | Model | Table | Inherits | Primary Use |
|--------|-------|-------|----------|-------------|
| **syn.synara** | Tenant | synara_tenant | - | Multi-tenant organization |
| | Rule | synara_rule | - | Condition/action rules |
| | EventTrace | synara_eventtrace | - | Event audit trail |
| | GovernanceRule | synara_governancerule | - | Bayesian governance |
| | NeuralLink | synara_neurallink | - | Event reflexes |
| | ReflexBundle | synara_reflexbundle | - | Governance packages |
| | GovernanceJudgement | synara_governancejudgement | IM | Immutable judgment records |
| | ApprovalRequest | synara_approvalrequest | TSM, AM | Multi-level approvals |
| | EscalationConfig | synara_escalationconfig | TSM | Escalation routing |
| | CognitivePolicy | synara_cognitivepolicy | TSM, AM | Policy definitions |
| | PolicyDecision | synara_policydecision | TSM, IM | Immutable policy decisions |
| **syn.ctg** | CausalEdge | ctg_causaledge | - | Correlation graph edges |
| | EvidenceNode | ctg_evidencenode | - | Completion evidence |
| **syn.forms** | FormSchemaVersion | forms_formschemaversion | TAM, AM | Form definitions |
| | FormInstance | forms_forminstance | TAM, AM | Form submissions |
| | FormDraft | forms_formdraft | AM | Autosave drafts |
| | FormChoice | forms_formchoice | TAM | User-defined enums |
| | FormField | forms_formfield | AM | Field library |
| | FormTypeRegistry | forms_formtype_registry | TSM | Form type taxonomy |
| | FormTemplate | forms_formtemplate | SBM | Reusable templates |
| | FormAssignment | forms_formassignment | SBM | User assignments |
| | FormSchedule | forms_formschedule | SBM | Recurring schedules |
| **syn.binder** | BinderDocument | binder_document | TAM, AM, SDM | Controlled documents |
| | BinderSignature | binder_signature | TAM, AM | Electronic signatures |
| | TrainingRecord | binder_trainingrecord | TAM, AM | Training completion |
| | ChangeControlLog | binder_changecontrollog | TAM, AM | Change audit |
| **syn.events** | EventRegistration | events_eventregistration | TAM, AM | Event registry |
| | EventLog | events_eventlog | TAM | Event persistence |
| **syn.audit** | AuditLog | audit_auditlog | TAM | Compliance audit |
| | SysLogEntry | audit_syslogentry | - | System logs |
| | Risk | audit_risk | TAM, AM, SDM | Risk register |
| | Mitigation | audit_mitigation | TAM, AM | Risk mitigations |
| **syn.task** | Task | task_task | TSM, AM | Cognitive tasks |
| | TaskStatus | task_status_registry | - | Task status taxonomy |
| | TaskPriority | task_priority_registry | - | Task priority taxonomy |
| | TaskType | task_type_registry | - | Task type taxonomy |
| | TaskComment | task_comment | TSM, AM, SDM | Task comments |
| | TaskLog | task_log | TSM | Immutable task audit |
| | Project | task_project | TSM, AM | Project entity |
| | ProjectStatus | task_project_status_registry | - | Project status taxonomy |
| | ProjectPriority | task_project_priority_registry | - | Project priority taxonomy |
| | TaskLink | task_link | TSM | Task relationships |
| | TaskLinkType | task_link_type_registry | - | Link type taxonomy |
| | TaskTypeEventBinding | task_type_event_binding | TSM | Type-event bindings |
| **syn.sop** | DocumentType | sop_document_type_registry | - | Document type taxonomy |
| | DocumentStatus | sop_document_status_registry | - | Document status taxonomy |
| | Document | sop_document | TSM, AM | Authored documents |
| | Section | sop_section | TSM, AM | Versioned content blocks |
| | DocumentVersion | sop_document_version | TSM | Immutable version snapshots |
| | DocumentExport | sop_export | TSM | Export records |
| | DocumentApproval | sop_approval | TSM | Approval workflow records |
| | DocumentAuditAssignment | sop_audit_assignment | TSM | Audit form assignments |
| | ClassificationLevel | sop_classification_level | - | Classification registry |
| | AuditType | sop_audit_type | - | Audit type registry |
| **syn.risk** | RiskCategory | risk_category_registry | - | Risk category taxonomy |
| | RiskScope | risk_scope_registry | - | Risk scope taxonomy |
| | RiskLevel | risk_level_registry | - | Risk level thresholds |
| | RiskStatus | risk_status_registry | - | Risk status taxonomy |
| | Risk | risk_risk | TSM, AM | FMEA risk records |
| | Mitigation | risk_mitigation | TSM, AM | Risk mitigations |
| | RiskReview | risk_review | TSM | Immutable risk reviews |
| | RiskAssessment | risk_assessment | TSM, AM | FMEA assessment sessions |
| | RiskTaskBinding | risk_task_binding | TSM | Risk-Task auto-binding |
| **syn.telemetry** | MetricSample | telemetry_metric_sample | TSM | Time-series metrics (MELT) |
| | LogEntry | telemetry_log_entry | TSM, IM | Immutable logs with hash chain |
| | TraceSpan | telemetry_trace_span | TSM | Distributed trace spans |
| | EnergyConsumption | telemetry_energy_consumption | TSM | Energy budget tracking |
| | AlertInstance | telemetry_alert_instance | TSM | Alert lifecycle management |

**Legend:** TAM = TenantAwareModel, AM = AuditableMixin, SDM = SoftDeleteMixin, TSM = TenantScopedModel, SBM = SecureBaseModel, IM = ImmutableMixin

### 14.2 SCG Folder Structure

```
standards/models/
├── _base/
│   └── base.yaml              # TenantAwareModel, AuditableMixin, etc.
├── synara/
│   ├── tenant.yaml
│   ├── rule.yaml
│   ├── event_trace.yaml
│   ├── governance_rule.yaml
│   ├── governance_judgement.yaml
│   ├── approval_request.yaml
│   ├── escalation_config.yaml
│   ├── cognitive_policy.yaml
│   ├── policy_decision.yaml
│   ├── neural_link.yaml
│   └── reflex_bundle.yaml
├── ctg/
│   ├── causal_edge.yaml
│   └── evidence_node.yaml
├── forms/
│   ├── schema_version.yaml
│   ├── instance.yaml
│   ├── draft.yaml
│   ├── choice.yaml
│   ├── field.yaml
│   ├── type_registry.yaml
│   ├── template.yaml
│   ├── assignment.yaml
│   └── schedule.yaml
├── binder/
│   ├── document.yaml
│   ├── signature.yaml
│   ├── training_record.yaml
│   └── change_control_log.yaml
├── events/
│   ├── registration.yaml
│   └── log.yaml
├── audit/
│   ├── audit_log.yaml
│   ├── syslog_entry.yaml
│   ├── risk.yaml
│   └── mitigation.yaml
├── task/
│   ├── task.yaml
│   ├── status_registry.yaml
│   ├── priority_registry.yaml
│   ├── type_registry.yaml
│   ├── comment.yaml
│   ├── log.yaml
│   ├── project.yaml
│   ├── project_status_registry.yaml
│   ├── project_priority_registry.yaml
│   ├── link.yaml
│   ├── link_type_registry.yaml
│   └── type_event_binding.yaml
├── sop/
│   ├── document_type.yaml
│   ├── document_status.yaml
│   ├── document.yaml
│   ├── section.yaml
│   ├── document_version.yaml
│   ├── document_export.yaml
│   ├── document_approval.yaml
│   ├── audit_assignment.yaml
│   ├── classification_level.yaml
│   └── audit_type.yaml
├── risk/
│   ├── category_registry.yaml
│   ├── scope_registry.yaml
│   ├── level_registry.yaml
│   ├── status_registry.yaml
│   ├── risk.yaml
│   ├── mitigation.yaml
│   ├── review.yaml
│   ├── assessment.yaml
│   └── task_binding.yaml
└── telemetry/
    ├── metric_sample.yaml
    ├── log_entry.yaml
    ├── trace_span.yaml
    ├── energy_consumption.yaml
    └── alert_instance.yaml
```

---

## Section 15: Acceptance Criteria

### 15.1 Model Configuration Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-MCF-001 | All models follow YAML specification format | Schema validation |
| ACC-MCF-002 | Field types conform to DAT-001 | Type enumeration check |
| ACC-MCF-003 | Field names follow FLD-001 conventions | Naming pattern validation |
| ACC-MCF-004 | Tenant isolation fields present per SEC-001 | tenant_id field check |
| ACC-MCF-005 | Audit fields present per DAT-001 §4.2 | created_at/updated_at check |
| ACC-MCF-006 | Indexes defined per DAT-003 | Index specification validation |

### 15.2 SCG Integration Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-SCG-001 | YAML files parseable by SCG | SCG parse test |
| ACC-SCG-002 | Generated models match specifications | Diff comparison |
| ACC-SCG-003 | Migrations generate correctly | Migration dry-run |
| ACC-SCG-004 | Relationships resolve between modules | FK validation |
| ACC-SCG-005 | Indexes compile to valid SQL | Index generation test |

### 15.3 Cross-Reference Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-XRF-001 | Model references valid in -002 standards | XRF-001 link check |
| ACC-XRF-002 | Implementation references MCONF-001 models | Inverse reference check |
| ACC-XRF-003 | No orphaned model definitions | Orphan detection |

---

## Section 16: Compliance Mapping

### 16.1 SOC 2 Type II Mapping

| Control | Requirement | MCONF-001 Implementation |
|---------|-------------|--------------------------|
| CC6.1 | Logical access controls | tenant_id on all tenant-scoped models |
| CC6.6 | Security event logging | EventLog, AuditLog models |
| CC7.2 | System monitoring | SysLogEntry model |
| CC8.1 | Change management | ChangeControlLog, version fields |

### 16.2 ISO 27001:2022 Mapping

| Control | Requirement | MCONF-001 Implementation |
|---------|-------------|--------------------------|
| A.5.15 | Access control | TenantAwareModel base class |
| A.8.1 | Asset inventory | Model registry via MCONF-001 |
| A.8.9 | Configuration management | Version fields on schemas |
| A.12.4.1 | Event logging | CausalEdge, EventLog models |

### 16.3 21 CFR Part 11 Mapping

| Requirement | MCONF-001 Implementation |
|-------------|--------------------------|
| §11.10(a) | Validation - JSON Schema in FormSchemaVersion |
| §11.10(b) | Accurate copies - content_hash, integrity_hash |
| §11.10(c) | Record protection - PROTECT on_delete |
| §11.10(d) | Audit trails - AuditLog, ChangeControlLog |
| §11.10(e) | System access - tenant_id isolation |
| §11.50 | Signature manifestations - BinderSignature.meaning |
| §11.70 | Signature linking - signer FK |

### 16.4 Standard Cross-References

| MCONF-001 Section | Related Standards |
|-------------------|-------------------|
| S3 (Base Models) | DAT-001 §18, SEC-001 §5.2 |
| S4 (Synara) | GOV-001, REF-001 |
| S5 (CTG) | CTG-001, CTG-002 |
| S6 (Forms) | FORM-001, FORM-002 |
| S7 (Binder) | BIND-001, BIND-002 |
| S8 (Events) | EVT-001, EVT-002 |
| S9 (Audit) | AUD-001, AUD-002, RISK-002 |
| S10 (ERM) | ERM-001, ERM-002 |
| S11 (Task) | TASK-001, TASK-002 |
| S12 (SOP) | SOP-001, SOP-002 |
| S13 (RISK) | RISK-001, RISK-002 |

---

## Section 17: Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-01-15 | Synara Engineering | Initial model configuration standard |
| 2.0.0 | 2025-11-29 | Claude (Systems Architect) | Add form types, templates, assignments, schedules per FORM-001 v2.0 |
| 2.1.0 | 2025-11-29 | Claude (Systems Architect) | Add Task module models (§11): Task, Project, TaskLink, TaskTypeEventBinding per TASK-001 v1.2 |
| 2.2.0 | 2025-11-29 | Claude (Systems Architect) | Add SOP module models (§12): Document, Section, DocumentVersion, DocumentApproval per SOP-001 v1.0 |
| 2.3.0 | 2025-11-29 | Claude (Systems Architect) | Add RISK module models (§13): Risk, Mitigation, RiskReview, RiskAssessment, RiskTaskBinding + registry models per RISK-001 v1.1 |

### 17.1 Document Metadata

```yaml
document:
  id: MCONF-001
  title: "Model Configuration Standard"
  version: "2.0.0"
  status: approved
  classification: internal

normative_references:
  - DAT-001  # Data Model Design
  - DAT-002  # Relationships
  - DAT-003  # Constraints
  - FMT-001  # Standard Formatting
  - FLD-001  # Field Naming
  - SCG-001  # Code Generator
  - SEC-001  # Security Architecture

model_count:
  synara: 6
  ctg: 2
  forms: 9
  binder: 4
  events: 2
  audit: 4
  erm: 2
  task: 12
  sop: 10
  risk: 9
  total: 60

supersedes:
  - FORM-002 models section
  - BIND-002 models section
  - EVT-002 models section
  - RISK-002 models section
  - AUD-002 models section
```

### 17.2 Implementation Checklist

- [x] Base model classes defined (TenantAwareModel, AuditableMixin, SoftDeleteMixin)
- [x] Synara core models specified (6 models)
- [x] CTG models specified (2 models)
- [x] Forms models specified (9 models)
- [x] Binder models specified (4 models)
- [x] Event models specified (2 models)
- [x] Audit models specified (4 models)
- [x] ERM models specified (2 models)
- [x] Task models specified (12 models)
- [x] SOP models specified (10 models)
- [x] RISK models specified (9 models)
- [x] SCG folder structure defined
- [x] Acceptance criteria documented
- [x] Compliance mapping complete

---

*End of MCONF-001 Model Configuration Standard*

