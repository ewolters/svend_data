⟡ **SPEC-001: SYNARA CAPABILITY SPECIFICATION STANDARD**

**Version:** 1.0
**Status:** DRAFT
**Date:** 2025-11-17
**Supersedes:** None (Foundation Document)
**Author:** Eric Wilson (Founder & CTO) / Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 2.0 (Canonical Documentation Structure §4, §6, §7)
- SYS-100 ≥ 1.0 (System Architecture - Integration Patterns §5)
- SBL-001 ≥ 1.0 (Biological Layering - Component Placement §4)
- PRM-001 ≥ 1.0 (Primitive Architecture - Pure Function Design §6)
- REF-001 ≥ 1.0 (Reflex Orchestration - Event Flow §4)
- EVT-001 ≥ 1.0 (Event Taxonomy - Naming Conventions §4)
- SST-001 ≥ 1.0 (Systems Thinking - Decomposition §2)
- CGS-1001 ≥ 2025-RC3 (Governance Architecture - Compliance Mapping Clause 04.4)
- ISO 9001:2015 §7.5 (Documented Information)
- ISO 27001:2022 A.5.1 (Information Security Policies)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

SPEC-001 defines the **Synara Capability Specification Standard** for Synara—a comprehensive framework for specifying new platform capabilities including cognitive modules, primitive families, integration systems, and infrastructure components that extend the core Synara cognitive OS.

This standard establishes:
- **Mandatory specification structure** for all new Synara capabilities with machine-readable artifacts
- **Model architecture documentation** with complete field definitions, constraints, and indexes
- **Event taxonomy definition** for capability lifecycle and integration events
- **Primitive specification patterns** with InputSchema, OutputSchema, and execution contracts
- **Reflex orchestration blueprints** for event-driven workflows and cascade patterns
- **Testing requirements** with coverage targets, fixture patterns, and validation criteria
- **Implementation roadmaps** with phased delivery, acceptance criteria, and rollout strategies
- **SCG integration** (Synara Code Generator) for automated code generation from specifications

**Core Principle:**

> Capability specifications are executable contracts. They must be precise enough for automated code generation, comprehensive enough for architectural validation, and testable enough for compliance verification.

### **1.2 What is a Synara Capability?**

A **Synara Capability** is a cohesive extension to the Synara cognitive OS that:

1. **Extends Cognition**: Adds reasoning modes, analytical methods, or decision-making capabilities
2. **Provides Primitives**: Introduces pure functions for specific domains (mathematics, file I/O, communications)
3. **Enables Integration**: Connects Synara to external systems (ERP, CRM, data sources, APIs)
4. **Implements Infrastructure**: Provides foundational services (security, caching, queuing, observability)
5. **Complies with Architecture**: Respects SBL-001 layering, PRM-001 purity, REF-001 orchestration, EVT-001 taxonomy

**Examples of Synara Capabilities:**
- COG-001: Cognition Module (reasoning modes, cognitive graphs, evidence chains)
- MAT-001: Mathematical Primitives (statistics, regression, anomaly detection)
- IO-001: File I/O Primitives (Excel, CSV, PDF, XML read/write operations)
- CTG-001: Causal Trace Graph (event lineage, evidence linking, audit trails)
- FED-001: Federation Mesh (cross-instance knowledge sharing, collective learning)

### **1.3 Scope**

**This standard APPLIES TO:**
- New cognitive modules that extend reasoning capabilities
- Primitive families that provide domain-specific computation
- Integration systems connecting Synara to external platforms
- Infrastructure components supporting the cognitive OS
- Reflex families orchestrating complex workflows
- Database schemas extending the Synara data model
- Event taxonomies defining new capability lifecycle events

**This standard DOES NOT APPLY TO:**
- Domain-specific business implementations (covered by SPEC-002)
- Deployment configurations (covered by deployment standards)
- Operational runbooks (covered by operational standards)
- User interface specifications (covered by UI/UX standards)
- API endpoint definitions without underlying capability (covered by API-001)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Foundation Standards**

**SYS-100: System of Systems Architecture ≥ 1.0**
- Defines architectural hierarchy and integration patterns (§5)
- Establishes capability positioning within system architecture
- Required for all specifications to maintain architectural coherence

**SBL-001: Biological Layering ≥ 1.0**
- Defines 10-layer biological pipeline for event processing (§4)
- Establishes layer-specific responsibilities and constraints
- Determines where capability components execute (Cortex, Governance, Limbic, Codex)

**SST-001: Systems Thinking ≥ 1.0**
- Provides methodology for capability decomposition (§2)
- Guides interface design and boundary definition
- Informs architectural decision-making

### **2.2 Component Standards**

**PRM-001: Primitive Architecture ≥ 1.0**
- Defines pure function contract for primitives (§6)
- Establishes InputSchema/OutputSchema patterns
- Specifies primitive registration and discovery

**REF-001: Reflex Orchestration ≥ 1.0**
- Defines reflex model and pattern matching (§4)
- Establishes event-driven workflow orchestration
- Specifies cascade patterns and confidence propagation

**EVT-001: Event Taxonomy ≥ 1.0**
- Defines canonical event naming: domain.entity.action (§4)
- Establishes event payload structure and versioning
- Specifies event lineage and CTG integration

**IO-001: Input/Output Contract ≥ 1.0**
- Defines validation requirements for system boundaries (§3)
- Establishes contract registry for primitives
- Specifies schema validation at Layer 7 (Executor)

### **2.3 Governance Standards**

**CGS-1001: Cognitive Governance Systems ≥ 2025-RC3**
- Clause 04: Governance Architecture - preflight pipeline integration
- Clause 06: Evidence Automation - audit trail requirements
- Clause 07: Cognitive Assurance - compliance validation

**SEC-001: Security Architecture ≥ 1.0**
- Defines tenant isolation patterns (§4)
- Establishes authentication and authorization requirements
- Specifies security controls across all layers

### **2.4 Cross-Cutting Standards**

**DOC-001: Canonical Documentation Structure ≥ 2.0**
- Defines specification structure and formatting (§4, §6, §7)
- Establishes metadata requirements and section templates
- Specifies anti-patterns, acceptance criteria, compliance mapping

**TST-001: Testing Standard ≥ 1.0**
- Defines test coverage requirements (§5)
- Establishes fixture patterns and test organization
- Specifies integration and performance testing

---

## **3. TERMINOLOGY**

### **3.1 Core Definitions**

**Capability**
A cohesive extension to the Synara cognitive OS providing new functionality while maintaining architectural integrity and compliance with canonical standards.

**Specification**
A comprehensive, machine-readable document defining all aspects of a capability including models, events, primitives, reflexes, tests, and implementation roadmap.

**Model Architecture**
The database schema and Django model definitions for persistent state, including field definitions, constraints, indexes, and tenant isolation patterns.

**Primitive**
A pure function executing at SBL-001 Layer 7 (Executor) that transforms inputs to outputs with no side effects, no event emissions, and no database writes (per PRM-001 §6).

**Reflex**
An event-driven workflow component consisting of trigger_event, condition (JSONLogic), action (primitive), payload_schema, next_emission, and confidence (per REF-001 §4).

**Event Taxonomy**
The canonical event naming structure (domain.entity.action) and payload schema definitions for capability lifecycle and integration events (per EVT-001 §4).

**Capability Artifact**
A machine-readable output from a specification including Django models, primitive implementations, reflex definitions, test fixtures, migration files, and documentation.

**SCG (Synara Code Generator)**
An automated code generation tool that iterates over SPEC-compliant specifications to produce implementation artifacts, boilerplate code, and test scaffolding.

**CTG Integration**
The pattern for linking capability events to the Causal Trace Graph via correlation_id for evidence lineage, audit trails, and causality tracking.

**Tenant Isolation**
The security pattern ensuring all capability data includes tenant_id filtering to prevent cross-tenant data leakage in multi-tenant deployments.

### **3.2 Domain-Specific Terms**

**Cognitive Module**
A capability that extends Synara's reasoning capabilities by introducing new reasoning modes, analytical methods, or decision-making frameworks (e.g., COG-001 Cognition Module).

**Primitive Family**
A cohesive collection of primitives serving a specific domain (e.g., MAT-001 Mathematical Primitives, IO-001 File I/O Primitives).

**Integration Capability**
A capability that connects Synara to external systems via API clients, data synchronization, or event bridging patterns.

**Infrastructure Capability**
A capability providing foundational services to other capabilities (e.g., caching, queueing, observability, federation mesh).

**Reflex Family**
A coordinated set of reflexes orchestrating multi-step workflows with cascade patterns and confidence propagation (e.g., RCA workflow reflexes in COG-001).

---

## **4. MANDATORY SPECIFICATION SECTIONS**

All Synara capability specifications MUST include the following sections in order:

### **4.1 Mandatory Section Checklist**

- [ ] **§1 PURPOSE & SCOPE**: Capability definition, reasoning modes/domains supported, scope boundaries
- [ ] **§2 STANDARDS INTEGRATION**: Foundation, component, governance, cross-cutting standard references with § citations
- [ ] **§3 MODEL ARCHITECTURE**: Complete Django model definitions with fields, constraints, indexes, tenant isolation
- [ ] **§4 EVENT TAXONOMY**: Domain events for capability lifecycle with EVT-001-compliant naming
- [ ] **§5 PRIMITIVE DEFINITIONS**: Pure function specifications with InputSchema, OutputSchema, execution contracts
- [ ] **§6 REFLEX PATTERNS**: Event-driven workflows with trigger, condition, action, payload, next_emission
- [ ] **§7 TESTING REQUIREMENTS**: Coverage targets, fixture patterns, unit/integration/performance tests
- [ ] **§8 GOVERNANCE RULES**: Preflight validation rules, compliance checks, security controls
- [ ] **§9 INTEGRATION CONTRACTS**: CTG integration, tenant isolation, cross-capability interfaces
- [ ] **§10 DIRECTORY STRUCTURE**: File organization, Django app structure, migration paths
- [ ] **§11 IMPLEMENTATION ROADMAP**: Phased delivery timeline with owners and deliverables
- [ ] **§12 ANTI-PATTERNS**: Forbidden patterns with ✅ CORRECT / ❌ WRONG examples
- [ ] **§13 MIGRATION PATH**: Adoption strategy for existing systems, rollout phases, validation checkpoints
- [ ] **§14 ACCEPTANCE CRITERIA**: Measurable completion criteria, quality gates, validation evidence
- [ ] **§15 COMPLIANCE MAPPING**: ISO 27001, SOC 2, CGS-1001 control mappings with evidence

### **4.2 Strongly Recommended Sections**

- **§N PERFORMANCE CONSIDERATIONS**: Scalability requirements, optimization strategies, benchmark targets
- **§N OBSERVABILITY INTEGRATION**: Logging, metrics, tracing, alerting patterns
- **§N SECURITY REVIEW**: Threat model, security controls, penetration testing requirements
- **§N FUTURE EXTENSIONS**: Roadmap for capability evolution, planned enhancements, research directions

### **4.3 Optional Sections**

- **§N ERROR CATEGORIZATION**: Error taxonomy, recovery strategies, escalation paths
- **§N FEDERATED PATTERNS**: Multi-instance coordination, collective learning, knowledge sharing
- **§N DREAM STATE INTEGRATION**: Nightly self-optimization, performance tuning, drift remediation

---

## **4A. ARCHITECTURAL INVARIANTS**

### **4A.1 Core Invariants**

**Purpose:**
Define immutable design constraints that MUST hold across all capability implementations.

**Invariant 1: Tenant Isolation MUST Be Universal**
```python
# ✅ REQUIRED - Every model includes tenant_id
class CapabilityModel(models.Model):
    tenant_id = models.CharField(max_length=255, db_index=True)
    # ... other fields

    class Meta:
        indexes = [
            models.Index(fields=['tenant_id'], name='idx_model_tenant'),
        ]

# ❌ FORBIDDEN - Model without tenant_id
class BadModel(models.Model):
    # VIOLATION: No tenant isolation
    name = models.CharField(max_length=255)
```

**Enforcement:** SEC-001 §4 tenant isolation, pre-commit hooks validate tenant_id presence

---

**Invariant 2: Primitives MUST Be Pure Functions**
```python
# ✅ CORRECT - Pure function, no side effects
def calculate_score(input_data: ScoreInput) -> ScoreOutput:
    """Pure calculation per PRM-001 §6.2"""
    score = sum(input_data.values) / len(input_data.values)
    return ScoreOutput(score=score, confidence=0.95)

# ❌ FORBIDDEN - Primitive with database write
def bad_primitive(input_data: Input) -> Output:
    # VIOLATION: Side effect in primitive
    Model.objects.create(value=input_data.field)
    return Output(success=True)
```

**Enforcement:** PRM-001 §6.2 pure function contract, code review checklist

---

**Invariant 3: Event Emission MUST Occur at Layer 10 (Cascade)**
```python
# ✅ CORRECT - Event emitted by reflex cascade
Reflex.objects.create(
    action="capability.pure_primitive",
    next_emission="capability.completed"  # Cascade handles emission
)

# ❌ FORBIDDEN - Primitive emitting events
def bad_primitive(input_data: Input) -> Output:
    result = compute(input_data)
    # VIOLATION: Primitive emitting event
    publish_event({"event_name": "capability.completed"})
    return Output(result=result)
```

**Enforcement:** SBL-001 §6.10 cascade layer, REF-001 §4 reflex architecture

---

**Invariant 4: Events MUST Follow EVT-001 Taxonomy**
```python
# ✅ CORRECT - domain.entity.action format
event_name = "cognition.session.created"  # cognition (domain), session (entity), created (action)

# ❌ WRONG - Violates naming convention
event_name = "CreateCognitionSession"  # CamelCase, not dot-notation
event_name = "session_created"  # Missing domain
```

**Enforcement:** EVT-001 §4 taxonomy validation, automated lint checks

---

**Invariant 5: All Models MUST Include Audit Fields**
```python
# ✅ REQUIRED - Complete audit trail
class CapabilityModel(models.Model):
    # ... business fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=255)  # User who created
    updated_by = models.CharField(max_length=255)  # User who last modified

# ❌ FORBIDDEN - Missing audit fields
class BadModel(models.Model):
    # VIOLATION: No audit trail
    data = models.JSONField()
```

**Enforcement:** CGS-1001 Clause 06 evidence automation, FLD-001 §4.1 timestamp naming

---

**Invariant 6: Specifications MUST Be SCG-Ready**
```python
# ✅ SCG-READY - Machine-readable specification
# Model definitions use Django ORM syntax (parseable)
# Primitive schemas use Pydantic V2 (introspectable)
# Reflex definitions follow REF-001 structure (JSON-serializable)

# ❌ NOT SCG-READY - Prose-only specification
# "The model should have a name field and some metadata"
# (Not machine-readable, cannot generate code)
```

**Enforcement:** SPEC-001 §16.3 SCG readiness criteria, validation scripts

---

**Invariant 7: Correlation ID MUST Propagate Through All Layers**
```python
# ✅ CORRECT - correlation_id in all models
class CapabilityModel(models.Model):
    correlation_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)

# Link to CTG
from syn.synara.models import EventTrace
trace = EventTrace.objects.filter(correlation_id=instance.correlation_id)

# ❌ WRONG - No CTG integration
class BadModel(models.Model):
    # VIOLATION: No correlation_id field
    data = models.JSONField()
```

**Enforcement:** SBL-001 §6.1 Layer 1 correlation_id assignment, AUD-001 audit requirements

---

### **4A.2 Invariant Validation**

**Automated Checks:**
```python
# Pre-commit hook: scripts/validate_spec_invariants.py
def validate_capability_spec(spec_path):
    """Validate SPEC-001 architectural invariants"""
    errors = []

    # Check Invariant 1: All models have tenant_id
    if not has_tenant_id_field(spec_path):
        errors.append("VIOLATION Invariant 1: Model missing tenant_id")

    # Check Invariant 4: Events follow EVT-001 taxonomy
    for event in extract_events(spec_path):
        if not matches_evt_001_pattern(event):
            errors.append(f"VIOLATION Invariant 4: Event '{event}' violates EVT-001")

    # Check Invariant 5: All models have audit fields
    if not has_audit_fields(spec_path):
        errors.append("VIOLATION Invariant 5: Model missing created_at/updated_at")

    return errors
```

**Manual Review Checklist:**
- [ ] All models include tenant_id with index
- [ ] All primitives are pure functions (no DB writes, no event emissions)
- [ ] All events follow domain.entity.action format
- [ ] All models include created_at, updated_at, correlation_id
- [ ] Specification is machine-readable (Django/Pydantic syntax)
- [ ] CTG integration via correlation_id documented

---

## **5. MODEL ARCHITECTURE SPECIFICATION**

### **5.1 Overview and Design Principles**

**Purpose:**
Define the complete database schema for capability persistent state including Django model classes, field definitions, constraints, indexes, and relationships.

**Requirements:**
1. **Tenant Isolation**: Every model MUST include `tenant_id = models.CharField(max_length=255, db_index=True)` with filtered querysets
2. **CTG Integration**: Every model SHOULD include `correlation_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)` linking to EventTrace
3. **Audit Fields**: Every model MUST include `created_at = models.DateTimeField(auto_now_add=True)` and `updated_at = models.DateTimeField(auto_now=True)`
4. **Django Conventions**: Follow Django model conventions with verbose_name, ordering, indexes, and Meta class
5. **No Foreign Keys to Operational Modules**: Use correlation_id for event-driven references, not ForeignKey constraints

### **5.2 Model Specification Template**

For each model, provide:

```markdown
### **§5.X ModelName - Description**

**Purpose**: [Single sentence describing model's role]

**Fields:**

| Field | Type | Constraints | Purpose | Compliance |
|-------|------|-------------|---------|------------|
| `id` | UUID | PK, auto-generated | Primary key | SBL-001 §6.9 |
| `tenant_id` | CharField(255) | NOT NULL, indexed | Multi-tenant isolation | SEC-001 §4 |
| `correlation_id` | CharField(255) | NULL, indexed | CTG event lineage | SBL-001 §6.9 |
| `field_name` | Type(params) | Constraints | Field purpose | Standard §N |
| `created_at` | DateTimeField | auto_now_add | Audit timestamp | CGS-1001 Clause 06 |
| `updated_at` | DateTimeField | auto_now | Audit timestamp | CGS-1001 Clause 06 |

**Indexes:**
- `idx_modelname_tenant`: (tenant_id)
- `idx_modelname_correlation`: (correlation_id)
- `idx_modelname_composite`: (tenant_id, field_name)

**Constraints:**
- `CHECK (field_name >= min_value AND field_name <= max_value)`
- `UNIQUE (tenant_id, unique_field)`

**Django Model:**
```python
class ModelName(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.CharField(max_length=255, db_index=True)
    correlation_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)
    field_name = models.FieldType(...)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'app_modelname'
        verbose_name = "Model Name"
        verbose_name_plural = "Model Names"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['tenant_id'], name='idx_modelname_tenant'),
            models.Index(fields=['correlation_id'], name='idx_modelname_correlation'),
        ]
        constraints = [
            models.CheckConstraint(
                check=Q(field_name__gte=min_value) & Q(field_name__lte=max_value),
                name='chk_modelname_field_range'
            ),
        ]
```

**Tenant Isolation:**
```python
# Custom Manager enforcing tenant isolation
class TenantAwareManager(models.Manager):
    def for_tenant(self, tenant_id):
        return self.filter(tenant_id=tenant_id)
```

**CTG Integration:**
```python
# Link to EventTrace via correlation_id
from syn.synara.models import EventTrace
trace = EventTrace.objects.filter(correlation_id=instance.correlation_id).first()
```
```

### **5.3 Relationship Documentation**

Document all relationships between models:
- **Logical relationships** via correlation_id (preferred for event-driven architecture)
- **Foreign keys** only within the same Django app (avoid cross-app FKs)
- **Many-to-many** relationships with explicit through models
- **Hierarchical** structures with self-referential FKs (e.g., parent/child nodes)

### **5.4 Migration Strategy**

Provide Django migration code:
```python
# migrations/0001_initial.py
from django.db import migrations, models
import uuid

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    
    operations = [
        migrations.CreateModel(
            name='ModelName',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('tenant_id', models.CharField(db_index=True, max_length=255)),
                # ... all fields
            ],
            options={
                'db_table': 'app_modelname',
                'verbose_name': 'Model Name',
                'verbose_name_plural': 'Model Names',
                'ordering': ['-created_at'],
            },
        ),
        migrations.AddIndex(
            model_name='modelname',
            index=models.Index(fields=['tenant_id'], name='idx_modelname_tenant'),
        ),
    ]
```

---

## **6. EVENT TAXONOMY SPECIFICATION**

### **6.1 Event Naming Convention**

All capability events MUST follow EVT-001 §4 taxonomy:

**Format:** `domain.entity.action`

**Components:**
- **domain**: Capability namespace (e.g., `cognition`, `math`, `fileio`, `federation`)
- **entity**: Primary model or concept (e.g., `session`, `primitive`, `file`, `mesh`)
- **action**: Lifecycle verb (e.g., `created`, `updated`, `executed`, `failed`, `completed`)

**Examples:**
- `cognition.session.created` - New cognitive session instantiated
- `math.regression.executed` - Regression primitive executed
- `fileio.excel.read_requested` - Excel read operation requested
- `federation.mesh.sync_completed` - Federation mesh synchronization completed

### **6.2 Event Taxonomy Template**

For each event, provide:

```markdown
### **§6.X domain.entity.action**

**Purpose**: [Single sentence describing when this event is emitted]

**Trigger**: [What causes this event to be published]

**Payload Schema:**
```python
{
    "correlation_id": "string (UUID)",      # Required: CTG lineage
    "tenant_id": "string",                  # Required: Multi-tenant isolation
    "event_name": "domain.entity.action",   # Required: Event identifier
    "event_version": "1.0",                 # Required: Schema version
    "timestamp": "ISO8601 datetime",        # Required: Event timestamp
    "entity_id": "string (UUID)",           # Required: Primary entity ID
    "actor_id": "string (UUID)",            # Optional: User/system triggering event
    
    # Entity-specific fields
    "field_name": "data type",
    "nested_object": {
        "field": "value"
    }
}
```

**Consumers**: [Which reflexes/systems subscribe to this event]

**Cascade**: [Which events are typically emitted after this event]

**Compliance**: [EVT-001 §4, SBL-001 §6.1, relevant standards]

**Example Event:**
```json
{
    "correlation_id": "01234567-89ab-cdef-0123-456789abcdef",
    "tenant_id": "tenant_001",
    "event_name": "cognition.session.created",
    "event_version": "1.0",
    "timestamp": "2025-11-17T10:30:00Z",
    "entity_id": "session_123",
    "actor_id": "user_456",
    "reasoning_mode": "root_cause_analysis",
    "initial_confidence": 0.5
}
```
```

### **6.3 Event Lifecycle States**

Define state transitions for entity lifecycle:

```
[Created] → [In Progress] → [Completed]
    ↓            ↓              ↓
[Failed]    [Suspended]    [Archived]
```

Map events to state transitions:
- `domain.entity.created` → Created state
- `domain.entity.started` → In Progress state
- `domain.entity.completed` → Completed state
- `domain.entity.failed` → Failed state

---

## **7. PRIMITIVE DEFINITIONS SPECIFICATION**

### **7.1 Primitive Architecture Overview**

**Core Principle:**
All primitives MUST comply with PRM-001 §6 Pure Function Contract:
- **NO event emissions** (reflexes handle event publishing)
- **NO database writes** (return data, don't persist)
- **NO side effects** (deterministic, referentially transparent)
- **Input validation** via InputSchema (Pydantic V2)
- **Output contract** via OutputSchema (Pydantic V2)

### **7.2 Primitive Categories**

Organize primitives by function:
- **Session Management**: Create, read, update, close capability sessions
- **Graph Manipulation**: Add, remove, query graph structures
- **Computation**: Domain-specific calculations (math, statistics, transformations)
- **Analysis**: Higher-order reasoning (inference, detection, scoring)
- **I/O Operations**: Read/write operations for external data sources
- **Communication**: Email, notifications, API calls
- **Validation**: Schema validation, business rule checking

### **7.3 Primitive Specification Template**

For each primitive, provide:

```markdown
### **§7.X capability.primitive_name**

**Category**: [Session Management | Computation | Analysis | etc.]

**Purpose**: [Single sentence describing what this primitive does]

**PRM-001 Compliance**: ✅ Pure function, no side effects, no event emissions

**InputSchema:**
```python
from pydantic import BaseModel, Field
from typing import Optional, List

class PrimitiveNameInput(BaseModel):
    tenant_id: str = Field(..., description="Multi-tenant isolation")
    correlation_id: Optional[str] = Field(None, description="CTG event lineage")
    required_field: str = Field(..., description="Field purpose")
    optional_field: Optional[int] = Field(None, ge=0, le=100, description="Field purpose")
    
    class Config:
        json_schema_extra = {
            "example": {
                "tenant_id": "tenant_001",
                "correlation_id": "01234567-89ab-cdef-0123-456789abcdef",
                "required_field": "example_value",
                "optional_field": 42
            }
        }
```

**OutputSchema:**
```python
class PrimitiveNameOutput(BaseModel):
    success: bool = Field(..., description="Execution status")
    result: dict = Field(..., description="Computation result")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Bayesian confidence")
    metadata: dict = Field(default_factory=dict, description="Additional context")
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "result": {"computed_value": 123.45},
                "confidence": 0.85,
                "metadata": {"execution_time_ms": 12}
            }
        }
```

**Execution Contract:**
```python
def primitive_name(input_data: PrimitiveNameInput) -> PrimitiveNameOutput:
    """
    [Docstring describing primitive behavior]
    
    Compliance: PRM-001 §6.2 Pure function contract
    
    Args:
        input_data: Validated input schema
        
    Returns:
        OutputSchema with success, result, confidence, metadata
        
    Raises:
        ValidationError: If input validation fails
        ValueError: If computation cannot be performed
    """
    # Validation
    if not input_data.required_field:
        raise ValueError("required_field cannot be empty")
    
    # Computation (pure function, no side effects)
    result = perform_calculation(input_data)
    
    # Confidence calculation (Bayesian)
    confidence = calculate_confidence(result)
    
    return PrimitiveNameOutput(
        success=True,
        result=result,
        confidence=confidence,
        metadata={"execution_time_ms": 12}
    )
```

**Usage Example:**
```python
# Invocation
input_data = PrimitiveNameInput(
    tenant_id="tenant_001",
    correlation_id="01234567-89ab-cdef-0123-456789abcdef",
    required_field="example_value",
    optional_field=42
)

output = primitive_name(input_data)

if output.success:
    print(f"Result: {output.result}")
    print(f"Confidence: {output.confidence}")
```

**Test Coverage**: [Reference to test section with coverage target]

**Compliance**: PRM-001 §6, SBL-001 §6.7, IO-001 §3
```

### **7.4 Primitive Registration**

Document how primitives are registered for discovery:

```python
# primitives/registry.py
from typing import Dict, Callable
from pydantic import BaseModel

class PrimitiveRegistry:
    _primitives: Dict[str, Callable] = {}
    
    @classmethod
    def register(cls, name: str, input_schema: BaseModel, output_schema: BaseModel):
        def decorator(func: Callable):
            cls._primitives[name] = {
                "function": func,
                "input_schema": input_schema,
                "output_schema": output_schema
            }
            return func
        return decorator
    
    @classmethod
    def get(cls, name: str) -> dict:
        return cls._primitives.get(name)

# Usage
@PrimitiveRegistry.register(
    name="capability.primitive_name",
    input_schema=PrimitiveNameInput,
    output_schema=PrimitiveNameOutput
)
def primitive_name(input_data: PrimitiveNameInput) -> PrimitiveNameOutput:
    ...
```

---

## **8. REFLEX PATTERNS SPECIFICATION**

### **8.1 Reflex Architecture Overview**

**Purpose:**
Define event-driven workflows orchestrating primitives via trigger-condition-action-cascade patterns.

**REF-001 Compliance:**
All reflexes MUST follow REF-001 §4 canonical reflex architecture:
- `trigger_event`: EVT-001-compliant event name
- `condition`: JSONLogic expression (§7)
- `action`: PRM-001-compliant primitive name
- `payload_schema`: Field mapping from event to primitive input
- `next_emission`: Downstream event for cascade (optional)
- `confidence`: Bayesian confidence [0.0, 1.0]

### **8.2 Reflex Lifecycle**

Document how reflexes flow through SBL-001 layers:

1. **Layer 1 (Hypothalamus)**: Event ingested from EventBus
2. **Layer 2 (Governance)**: Preflight validation via CGS-1001 rules
3. **Layer 3 (Sensory)**: Payload schema validation
4. **Layer 4 (ReflexMatcher)**: Pattern match on `trigger_event`
5. **Layer 5 (Condition)**: JSONLogic evaluation → BLOCK/PASS/ESCALATE
6. **Layer 6 (Mapping)**: Map event fields to primitive inputs
7. **Layer 7 (Executor)**: Execute primitive (pure function)
8. **Layer 8 (Learning)**: Update reflex confidence (Bayesian)
9. **Layer 9 (Memory)**: Log execution in CTG (EventTrace)
10. **Layer 10 (Cascade)**: Emit `next_emission` event (if defined)

### **8.3 Reflex Specification Template**

For each reflex, provide:

```markdown
### **§8.X Reflex: Descriptive Name**

**Purpose**: [Single sentence describing workflow this reflex orchestrates]

**Trigger Event**: `domain.entity.action`

**Condition (JSONLogic):**
```json
{
    "and": [
        {">=": [{"var": "payload.field_name"}, 10]},
        {"<": [{"var": "payload.field_name"}, 100]},
        {"==": [{"var": "payload.status"}, "active"]}
    ]
}
```

**Action**: `capability.primitive_name`

**Payload Schema (Event → Primitive Mapping):**
```python
{
    "tenant_id": "{{ event.tenant_id }}",
    "correlation_id": "{{ event.correlation_id }}",
    "required_field": "{{ event.entity_id }}",
    "optional_field": "{{ event.payload.field_name }}"
}
```

**Next Emission**: `domain.entity.next_action` (or `null` for terminal reflexes)

**Confidence**: 0.75 (initial), updated via Bayesian learning

**Django Model:**
```python
Reflex.objects.create(
    name="capability.descriptive_name",
    trigger_event="domain.entity.action",
    condition={
        "and": [
            {">=": [{"var": "payload.field_name"}, 10]},
            {"<": [{"var": "payload.field_name"}, 100]}
        ]
    },
    action="capability.primitive_name",
    payload_schema={
        "tenant_id": "{{ event.tenant_id }}",
        "correlation_id": "{{ event.correlation_id }}",
        "required_field": "{{ event.entity_id }}"
    },
    next_emission="domain.entity.next_action",
    confidence=0.75,
    enabled=True
)
```

**Workflow Context**: [Describe multi-reflex workflow this belongs to]

**Cascade Pattern**: [Describe event chain this reflex participates in]

**Compliance**: REF-001 §4, SBL-001 §6, EVT-001 §4
```

### **8.4 Reflex Families**

Group related reflexes into families:

**Example: Root Cause Analysis Workflow**
1. `RCA_InitializeSession`: cognition.session.created → cognition.initialize_session → cognition.session.initialized
2. `RCA_GenerateHypotheses`: cognition.session.initialized → cognition.generate_hypotheses → cognition.hypotheses.generated
3. `RCA_EvaluateEvidence`: cognition.hypotheses.generated → cognition.evaluate_evidence → cognition.evidence.evaluated
4. `RCA_RankHypotheses`: cognition.evidence.evaluated → cognition.rank_hypotheses → cognition.session.completed

Document reflex family coordination:
```markdown
### **§8.X Reflex Family: Workflow Name**

**Purpose**: [Multi-step workflow description]

**Workflow Diagram:**
```
Event: domain.entity.created
    ↓ (Reflex 1)
Event: domain.entity.initialized
    ↓ (Reflex 2)
Event: domain.entity.processed
    ↓ (Reflex 3)
Event: domain.entity.completed
```

**Reflexes in Family:**
1. Reflex Name 1 (§8.X)
2. Reflex Name 2 (§8.Y)
3. Reflex Name 3 (§8.Z)

**Confidence Propagation**: [How confidence flows through workflow]

**Error Handling**: [Failure modes and recovery strategies]
```

---

## **9. TESTING REQUIREMENTS SPECIFICATION**

### **9.1 Test Coverage Targets**

**TST-001 Compliance:**

| Component | Minimum Coverage | Critical Coverage | Tools |
|-----------|------------------|-------------------|-------|
| **Models** | 95% | 100% for tenant isolation | pytest, pytest-django |
| **Primitives** | 100% | 100% | pytest, hypothesis (property-based) |
| **Reflexes** | 90% | 95% for critical workflows | pytest, pytest-django |
| **Migrations** | 100% | 100% (reversibility) | pytest-django migrations |
| **Integration** | 85% | 90% for cross-capability | pytest integration markers |

### **9.2 Test Organization**

**Directory Structure:**
```
app_name/
├── tests/
│   ├── __init__.py
│   ├── conftest.py                # Fixtures
│   ├── test_models.py             # Model tests
│   ├── test_primitives.py         # Primitive tests
│   ├── test_reflexes.py           # Reflex integration tests
│   ├── test_governance.py         # Governance rule tests
│   ├── test_integration.py        # Cross-capability tests
│   └── test_performance.py        # Performance benchmarks
```

### **9.3 Test Fixture Patterns**

**Required Fixtures:**
```python
# tests/conftest.py
import pytest
from uuid import uuid4

@pytest.fixture
def tenant_id():
    """Generate unique tenant ID for test isolation"""
    return f"test_tenant_{uuid4().hex[:8]}"

@pytest.fixture
def correlation_id():
    """Generate correlation ID for CTG tracking"""
    return str(uuid4())

@pytest.fixture
def sample_model(tenant_id, correlation_id):
    """Create sample model instance for testing"""
    return ModelName.objects.create(
        tenant_id=tenant_id,
        correlation_id=correlation_id,
        field_name="test_value"
    )

@pytest.fixture
def primitive_input(tenant_id, correlation_id):
    """Generate valid primitive input"""
    return PrimitiveNameInput(
        tenant_id=tenant_id,
        correlation_id=correlation_id,
        required_field="test_value"
    )
```

### **9.4 Test Specification Template**

For each test category, provide:

```markdown
### **§9.X Test Category: Description**

**Purpose**: [What aspect of capability is tested]

**Coverage Target**: [Percentage and components]

**Test Patterns:**

**Unit Tests:**
```python
import pytest
from app_name.models import ModelName
from app_name.primitives import primitive_name

class TestModelName:
    """Test ModelName model and tenant isolation"""
    
    def test_create_model(self, tenant_id, correlation_id):
        """Test model creation with required fields"""
        instance = ModelName.objects.create(
            tenant_id=tenant_id,
            correlation_id=correlation_id,
            field_name="test_value"
        )
        assert instance.tenant_id == tenant_id
        assert instance.correlation_id == correlation_id
        assert instance.field_name == "test_value"
    
    def test_tenant_isolation(self, tenant_id):
        """Test tenant_id filtering prevents cross-tenant leakage"""
        other_tenant = "other_tenant"
        
        # Create instances for different tenants
        ModelName.objects.create(tenant_id=tenant_id, field_name="tenant1")
        ModelName.objects.create(tenant_id=other_tenant, field_name="tenant2")
        
        # Query should return only matching tenant
        results = ModelName.objects.filter(tenant_id=tenant_id)
        assert results.count() == 1
        assert results.first().field_name == "tenant1"

class TestPrimitiveName:
    """Test primitive_name pure function"""
    
    def test_valid_input(self, primitive_input):
        """Test primitive with valid input"""
        output = primitive_name(primitive_input)
        assert output.success is True
        assert output.confidence >= 0.0
        assert output.confidence <= 1.0
    
    def test_invalid_input(self, tenant_id):
        """Test primitive with invalid input"""
        with pytest.raises(ValidationError):
            PrimitiveNameInput(
                tenant_id=tenant_id,
                required_field=""  # Invalid: empty string
            )
```

**Integration Tests:**
```python
@pytest.mark.integration
class TestReflexIntegration:
    """Test reflex orchestration and event cascades"""
    
    def test_reflex_cascade(self, tenant_id, correlation_id):
        """Test multi-reflex workflow cascade"""
        # Emit trigger event
        publish_event({
            "event_name": "domain.entity.created",
            "tenant_id": tenant_id,
            "correlation_id": correlation_id,
            "entity_id": "test_entity"
        })
        
        # Wait for cascade completion
        time.sleep(2)
        
        # Verify final state
        traces = EventTrace.objects.filter(correlation_id=correlation_id)
        assert traces.count() >= 3  # Trigger + intermediate + completion
        assert traces.filter(event_name="domain.entity.completed").exists()
```

**Performance Tests:**
```python
@pytest.mark.performance
class TestPerformance:
    """Test performance benchmarks"""
    
    def test_primitive_latency(self, primitive_input, benchmark):
        """Test primitive execution time < 100ms"""
        result = benchmark(primitive_name, primitive_input)
        assert result.success is True
        assert benchmark.stats.median < 0.1  # 100ms
```
```

### **9.5 Test Validation Criteria**

**Acceptance Criteria:**
- [ ] All models tested for tenant isolation
- [ ] All primitives tested with valid/invalid inputs
- [ ] All primitives tested for purity (no side effects)
- [ ] All reflexes tested for event cascade correctness
- [ ] All migrations tested for reversibility
- [ ] Integration tests validate cross-capability interfaces
- [ ] Performance tests validate latency targets
- [ ] Coverage reports generated and reviewed

---

## **10. GOVERNANCE RULES SPECIFICATION**

### **10.1 Preflight Validation Rules**

**Purpose:**
Define CGS-1001 Clause 04.4 preflight rules enforcing architectural integrity before capability execution.

**Governance Integration:**
```python
# governance/rules.py
from syn.governance.models import GovernanceRule

GovernanceRule.objects.create(
    name="capability.validate_tenant_isolation",
    condition={
        "and": [
            {"var": "event.tenant_id"},
            {"!=": [{"var": "event.tenant_id"}, ""]}
        ]
    },
    action="BLOCK",
    message="tenant_id is required for all capability events",
    severity="CRITICAL"
)
```

### **10.2 Governance Rule Template**

For each governance rule, provide:

```markdown
### **§10.X Governance Rule: Rule Name**

**Purpose**: [What this rule enforces]

**Trigger**: [When this rule is evaluated]

**Condition (JSONLogic):**
```json
{
    "and": [
        {"var": "event.tenant_id"},
        {">=": [{"var": "payload.confidence"}, 0.0]},
        {"<=": [{"var": "payload.confidence"}, 1.0]}
    ]
}
```

**Action**: [BLOCK | PASS | ESCALATE | LOG]

**Message**: [Human-readable explanation of rule violation]

**Severity**: [CRITICAL | HIGH | MEDIUM | LOW | INFO]

**Compliance**: [CGS-1001 Clause, ISO control, SOC 2 criterion]

**Test Validation:**
```python
def test_governance_rule(self, tenant_id):
    """Test rule correctly blocks/passes events"""
    # Test BLOCK case
    event = {"tenant_id": ""}
    result = evaluate_rule("capability.validate_tenant_isolation", event)
    assert result.action == "BLOCK"
    
    # Test PASS case
    event = {"tenant_id": tenant_id}
    result = evaluate_rule("capability.validate_tenant_isolation", event)
    assert result.action == "PASS"
```
```

---

## **11. INTEGRATION CONTRACTS SPECIFICATION**

### **11.1 CTG Integration**

**Pattern:**
Every capability model SHOULD include `correlation_id` for event lineage tracking via EventTrace.

**Implementation:**
```python
# Link capability events to CTG
from syn.synara.models import EventTrace

def link_to_ctg(instance, event_name):
    """Link model instance to CTG via correlation_id"""
    EventTrace.objects.create(
        correlation_id=instance.correlation_id,
        event_name=event_name,
        tenant_id=instance.tenant_id,
        payload={"entity_id": str(instance.id)},
        timestamp=timezone.now()
    )
```

### **11.2 Tenant Isolation**

**Pattern:**
Every capability query MUST filter by `tenant_id` to prevent cross-tenant data leakage.

**Implementation:**
```python
# Custom Manager enforcing tenant isolation
class TenantAwareManager(models.Manager):
    def for_tenant(self, tenant_id):
        """Filter queryset by tenant_id"""
        return self.filter(tenant_id=tenant_id)
    
    def create(self, **kwargs):
        """Require tenant_id on creation"""
        if 'tenant_id' not in kwargs:
            raise ValueError("tenant_id is required")
        return super().create(**kwargs)
```

### **11.3 Cross-Capability Interfaces**

**Pattern:**
Capabilities communicate via events (loose coupling), not direct function calls (tight coupling).

**✅ CORRECT: Event-based integration**
```python
# capability_a emits event
publish_event({
    "event_name": "capability_a.entity.completed",
    "correlation_id": correlation_id,
    "result": {"data": "value"}
})

# capability_b subscribes via reflex
Reflex.objects.create(
    trigger_event="capability_a.entity.completed",
    action="capability_b.process_result",
    payload_schema={"result": "{{ event.result }}"}
)
```

**❌ WRONG: Direct function calls**
```python
# DON'T DO THIS - tight coupling between capabilities
from capability_a.primitives import some_function
result = some_function(input_data)
```

---

## **12. DIRECTORY STRUCTURE SPECIFICATION**

### **12.1 Django App Structure**

**Standard Capability Layout:**
```
syn/
├── capability_name/                # Django app for capability
│   ├── __init__.py
│   ├── apps.py                     # Django app config
│   ├── models.py                   # Model definitions
│   ├── admin.py                    # Django admin registration
│   ├── migrations/                 # Database migrations
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── primitives/                 # Primitive implementations
│   │   ├── __init__.py
│   │   ├── registry.py             # Primitive registration
│   │   ├── session.py              # Session management primitives
│   │   ├── compute.py              # Computation primitives
│   │   └── analysis.py             # Analysis primitives
│   ├── reflexes/                   # Reflex definitions
│   │   ├── __init__.py
│   │   └── workflows.py            # Reflex family definitions
│   ├── governance/                 # Governance rules
│   │   ├── __init__.py
│   │   └── rules.py                # CGS-1001 rule definitions
│   ├── tests/                      # Test suite
│   │   ├── __init__.py
│   │   ├── conftest.py             # Fixtures
│   │   ├── test_models.py
│   │   ├── test_primitives.py
│   │   ├── test_reflexes.py
│   │   └── test_integration.py
│   └── schemas/                    # Pydantic schemas
│       ├── __init__.py
│       ├── inputs.py               # InputSchema definitions
│       └── outputs.py              # OutputSchema definitions
```

### **12.2 Django Settings Integration**

**Add to INSTALLED_APPS:**
```python
# synara_core/settings.py

INSTALLED_APPS = [
    # ... existing apps
    'syn.synara',              # Core models (EventTrace, CTG)
    'syn.forms',               # Schema-driven forms
    'syn.org',                 # Organizational hierarchy
    'syn.cognition',           # Cognitive reasoning
    'syn.capability_name',     # New capability ← ADD HERE
    'syn.limbic',              # Reflexes
    'syn.governance',          # Governance rules
    # ... remaining apps
]
```

---

## **13. IMPLEMENTATION ROADMAP SPECIFICATION**

### **13.1 Phased Delivery Timeline**

**Phase Structure:**
Each capability implementation should follow a structured phasing:

| Phase | Duration | Deliverables | Owner | Validation |
|-------|----------|--------------|-------|------------|
| **Phase 1: Foundation** | Week 1 | Models, migrations, basic tests, admin | Lead Developer | Model tests pass, migrations reversible |
| **Phase 2: Primitives** | Week 2 | Core primitives, input/output schemas, unit tests | Developer Team | Primitive tests pass, 100% coverage |
| **Phase 3: Reflexes** | Week 3 | Reflex definitions, integration tests, workflow validation | Developer Team | Integration tests pass, cascade verified |
| **Phase 4: Governance** | Week 4 | Governance rules, compliance tests, security review | Governance Team | Governance tests pass, audit evidence |
| **Phase 5: Polish** | Week 5 | Documentation, performance optimization, deployment | QA Team | All acceptance criteria met, production-ready |

### **13.2 Phase Specification Template**

For each phase, provide:

```markdown
### **§13.X Phase N: Phase Name**

**Duration**: [Time estimate]

**Objectives**: [What this phase accomplishes]

**Deliverables:**
- [ ] Deliverable 1 with acceptance criteria
- [ ] Deliverable 2 with acceptance criteria
- [ ] Deliverable 3 with acceptance criteria

**Dependencies**: [What must be completed before this phase]

**Owner**: [Individual or team responsible]

**Acceptance Criteria:**
- [ ] All tests passing
- [ ] Code review completed
- [ ] Documentation updated
- [ ] Compliance validation passed

**Risks**:
| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Risk description | Low/Med/High | Low/Med/High | Mitigation strategy |

**Validation**: [How phase completion is verified]
```

### **13.3 Rollout Strategy**

**Development → Staging → Production:**
```markdown
### **§13.X Rollout Strategy**

**Environment Progression:**

**Development (Week 1-4):**
- Local development and unit testing
- Feature branch development
- CI/CD validation on PR

**Staging (Week 5):**
- Deploy to staging environment
- Integration testing with existing capabilities
- Performance benchmarking
- Security penetration testing
- UAT (User Acceptance Testing)

**Production (Week 6):**
- Feature flag rollout (10% → 50% → 100%)
- Monitoring and alerting configuration
- Rollback plan documentation
- Post-deployment validation
- Production smoke tests

**Rollback Criteria:**
- Critical bug discovered (P0 severity)
- Performance degradation >20%
- Security vulnerability identified
- Data integrity issues detected

**Success Metrics:**
- Zero production incidents in first 7 days
- Latency <100ms for p95
- Test coverage maintained >95%
- User adoption >50% in first month
```

---

## **14. ANTI-PATTERNS**

### **14.1 Model Anti-Patterns**

**❌ WRONG: Missing tenant_id**
```python
class BadModel(models.Model):
    # FORBIDDEN: No tenant_id field
    name = models.CharField(max_length=255)
```

**✅ CORRECT: Tenant isolation enforced**
```python
class GoodModel(models.Model):
    tenant_id = models.CharField(max_length=255, db_index=True)
    name = models.CharField(max_length=255)
    
    class Meta:
        indexes = [
            models.Index(fields=['tenant_id'], name='idx_good_tenant'),
        ]
```

---

**❌ WRONG: Foreign key to operational module**
```python
class BadModel(models.Model):
    # FORBIDDEN: Tight coupling via ForeignKey
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
```

**✅ CORRECT: Event-driven reference via correlation_id**
```python
class GoodModel(models.Model):
    correlation_id = models.CharField(max_length=255, db_index=True)
    # Reference User via correlation_id, not ForeignKey
```

---

### **14.2 Primitive Anti-Patterns**

**❌ WRONG: Primitive emits events**
```python
def bad_primitive(input_data: Input) -> Output:
    result = compute(input_data)
    # FORBIDDEN: Event emission from primitive
    publish_event({"event_name": "capability.completed"})
    return Output(result=result)
```

**✅ CORRECT: Reflex handles event emission**
```python
def good_primitive(input_data: Input) -> Output:
    # Pure function, no event emission
    result = compute(input_data)
    return Output(result=result)

# Reflex emits event via next_emission
Reflex.objects.create(
    action="capability.good_primitive",
    next_emission="capability.completed"  # Event emission here
)
```

---

**❌ WRONG: Primitive writes to database**
```python
def bad_primitive(input_data: Input) -> Output:
    result = compute(input_data)
    # FORBIDDEN: Database write from primitive
    Model.objects.create(tenant_id=input_data.tenant_id, value=result)
    return Output(result=result)
```

**✅ CORRECT: Primitive returns data, caller persists**
```python
def good_primitive(input_data: Input) -> Output:
    # Pure function, return data only
    result = compute(input_data)
    return Output(result=result)

# Caller persists result
output = good_primitive(input_data)
Model.objects.create(tenant_id=input_data.tenant_id, value=output.result)
```

---

### **14.3 Reflex Anti-Patterns**

**❌ WRONG: Direct primitive calls without reflexes**
```python
def handle_event(event):
    # FORBIDDEN: Bypassing reflex orchestration
    result = primitive_function(event.payload)
    publish_event({"result": result})
```

**✅ CORRECT: Event-driven reflex orchestration**
```python
Reflex.objects.create(
    trigger_event="domain.entity.action",
    action="capability.primitive_function",
    payload_schema={"field": "{{ event.payload.field }}"},
    next_emission="domain.entity.completed"
)
```

---

### **14.4 Integration Anti-Patterns**

**❌ WRONG: Synchronous blocking calls**
```python
def bad_integration():
    # FORBIDDEN: Synchronous external API call
    response = requests.get("https://external-api.com/data")
    return response.json()
```

**✅ CORRECT: Asynchronous event-driven integration**
```python
# Emit event for async processing
publish_event({
    "event_name": "integration.fetch.requested",
    "url": "https://external-api.com/data"
})

# Reflex handles async fetch
Reflex.objects.create(
    trigger_event="integration.fetch.requested",
    action="integration.async_fetch",
    next_emission="integration.fetch.completed"
)
```

---

## **15. MIGRATION PATH**

### **15.1 Adoption Strategy**

**For Greenfield Capabilities:**
1. Follow SPEC-001 structure from day one
2. Use SCG (Synara Code Generator) to bootstrap code
3. Complete all mandatory sections before implementation
4. Validate compliance with pre-commit hooks

**For Existing Capabilities:**
1. Assess current implementation against SPEC-001
2. Identify gaps in models, events, primitives, reflexes, tests
3. Create backfill specification documenting existing state
4. Incrementally refactor to meet SPEC-001 requirements
5. Maintain backward compatibility during migration

### **15.2 Validation Checkpoints**

| Checkpoint | Validation Criteria | Evidence |
|------------|---------------------|----------|
| **Specification Complete** | All mandatory sections present | SPEC-001 compliance checklist |
| **Models Defined** | All models include tenant_id, correlation_id, audit fields | Model review, migration files |
| **Primitives Implemented** | 100% pure functions, InputSchema/OutputSchema defined | Primitive test coverage 100% |
| **Reflexes Configured** | All workflows defined with trigger-condition-action-cascade | Reflex integration tests pass |
| **Tests Passing** | Coverage targets met (95%+ models, 100% primitives) | pytest coverage report |
| **Governance Rules Active** | Preflight validation rules enforced | Governance test suite pass |
| **Documentation Complete** | All sections reviewed and approved | Peer review sign-offs |

### **15.3 Rollout Phases**

**Phase 1: Specification Review (Week 1)**
- [ ] All mandatory sections complete
- [ ] Peer review by ≥2 architects
- [ ] Standards compliance validated
- [ ] SCG artifact generation tested

**Phase 2: Foundation Implementation (Week 2-3)**
- [ ] Models and migrations
- [ ] Basic primitives
- [ ] Unit tests passing

**Phase 3: Integration (Week 4-5)**
- [ ] Reflexes configured
- [ ] Event taxonomy implemented
- [ ] Integration tests passing

**Phase 4: Production Readiness (Week 6)**
- [ ] Governance rules active
- [ ] Performance benchmarks met
- [ ] Security review completed
- [ ] Deployment automation configured

---

## **16. ACCEPTANCE CRITERIA**

### **16.1 Specification Completeness**

**Capability specification is considered COMPLETE when:**
- [ ] All 15 mandatory sections present and detailed
- [ ] All models fully defined with fields, constraints, indexes
- [ ] All events comply with EVT-001 taxonomy
- [ ] All primitives include InputSchema, OutputSchema, execution contract
- [ ] All reflexes include trigger, condition, action, payload, next_emission
- [ ] All tests defined with coverage targets and fixture patterns
- [ ] All governance rules documented with condition, action, severity
- [ ] Implementation roadmap includes phases, owners, acceptance criteria
- [ ] Anti-patterns documented with ✅/❌ examples
- [ ] Compliance mapping includes ISO 27001, SOC 2, CGS-1001 controls

### **16.2 Implementation Quality Gates**

**Implementation is considered PRODUCTION-READY when:**
- [ ] Test coverage ≥95% for models, 100% for primitives
- [ ] All models include tenant_id and correlation_id
- [ ] All primitives are pure functions (no side effects, no event emissions)
- [ ] All reflexes flow through SBL-001 10-layer pipeline
- [ ] All events follow EVT-001 naming: domain.entity.action
- [ ] All governance rules enforced in preflight pipeline
- [ ] Django migrations reversible and tested
- [ ] Admin interface configured for all models
- [ ] Performance benchmarks met (<100ms p95 for primitives)
- [ ] Security review completed (tenant isolation, input validation)
- [ ] Documentation reviewed and approved (≥2 peer reviewers)

### **16.3 SCG Readiness**

**Specification is SCG-READY when:**
- [ ] Model definitions include complete field specifications
- [ ] Primitive schemas use Pydantic V2 BaseModel
- [ ] Reflex definitions follow REF-001 §4 structure
- [ ] Event schemas follow EVT-001 §4 structure
- [ ] Directory structure documented with file-level detail
- [ ] Test fixtures follow canonical patterns
- [ ] Governance rules use JSONLogic syntax
- [ ] All artifacts are machine-readable (JSON/Python/Django ORM)

---

## **17. COMPLIANCE MAPPING**

### **17.1 ISO 27001:2022 Information Security**

| ISO 27001 Control | SPEC-001 Section | Implementation | Evidence |
|-------------------|------------------|----------------|----------|
| **A.5.1 Policies** | §1 Purpose & Scope | Capability specifications define security requirements | All specs include security considerations |
| **A.8.2 Information Classification** | §5 Model Architecture | Model field definitions include sensitivity classification | Models document PII/confidential data |
| **A.8.3 Media Handling** | §10 Governance Rules | Governance rules enforce data handling policies | Preflight rules validate data classification |
| **A.12.4.1 Event Logging** | §6 Event Taxonomy | All capability events logged in CTG | EventTrace captures all events |
| **A.12.4.3 Administrator Logs** | §5.3 Audit Fields | created_at/updated_at track all changes | Models include audit timestamps |
| **A.14.2.5 Secure Development** | §14 Anti-Patterns | Anti-patterns prevent security vulnerabilities | Anti-patterns include security examples |

### **17.2 SOC 2 Trust Services Criteria**

| SOC 2 Criterion | SPEC-001 Section | Implementation | Evidence |
|-----------------|------------------|----------------|----------|
| **CC7.2 System Monitoring** | §9 Testing Requirements | Performance and integration testing | Test suites validate monitoring |
| **CC7.3 Change Management** | §13 Implementation Roadmap | Phased delivery with validation checkpoints | Rollout phases documented |
| **CC8.1 Data Classification** | §5 Model Architecture | Models document data sensitivity | Field definitions include classification |
| **CC6.1 Logical Access** | §11.2 Tenant Isolation | tenant_id enforces multi-tenant isolation | TenantAwareManager enforces filtering |
| **CC6.6 Audit Logging** | §6 Event Taxonomy | All events logged with correlation_id | EventTrace provides immutable audit trail |

### **17.3 CGS-1001 Cognitive Governance Systems**

| CGS-1001 Clause | SPEC-001 Section | Implementation | Evidence |
|-----------------|------------------|----------------|----------|
| **Clause 04 Architecture** | §1 Purpose & Scope | Capability positioning in system architecture | Scope defines capability boundaries |
| **Clause 04.4 Preflight** | §10 Governance Rules | Preflight validation rules | Governance tests validate rules |
| **Clause 05 Rule Lifecycle** | §10 Governance Rules | Governance rule versioning and deployment | Rules include version metadata |
| **Clause 06 Evidence Automation** | §11.1 CTG Integration | correlation_id links events to evidence | EventTrace captures evidence chain |
| **Clause 07 Assurance** | §16 Acceptance Criteria | Quality gates and compliance validation | Acceptance criteria enforced |

### **17.4 Canonical Standards Compliance**

| Synara Standard | Requirement | SPEC-001 Implementation | Validation |
|-----------------|-------------|-------------------------|------------|
| **SYS-100 §5** | Integration patterns | §11 Integration Contracts | Event-driven integration enforced |
| **SBL-001 §4** | 10-layer pipeline | §8 Reflex Patterns | Reflexes flow through all layers |
| **PRM-001 §6** | Pure function contract | §7 Primitive Definitions | Primitives have no side effects |
| **REF-001 §4** | Reflex architecture | §8 Reflex Patterns | Reflexes follow canonical structure |
| **EVT-001 §4** | Event taxonomy | §6 Event Taxonomy | Events follow domain.entity.action |
| **IO-001 §3** | Input validation | §7.3 Primitive Specification | InputSchema validates all inputs |
| **SEC-001 §4** | Tenant isolation | §11.2 Tenant Isolation | tenant_id enforced on all models |
| **TST-001 §5** | Test coverage | §9 Testing Requirements | Coverage targets documented and enforced |
| **DOC-001 §4** | Documentation structure | All sections | SPEC-001 inherits DOC-001 structure |

---

## **18. AUTOMATED ENFORCEMENT**

### **18.1 Pre-Commit Hooks**

**Validate SPEC-001 compliance before commits:**

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: spec-001-compliance-check
        name: Validate SPEC-001 Compliance
        entry: python scripts/validate_spec_001.py
        language: system
        files: '^specs/.*\.md$'
        pass_filenames: true
```

**Validation Script:**
```python
# scripts/validate_spec_001.py
import sys
import re

def validate_spec_001(filepath):
    """Validate specification complies with SPEC-001 structure"""
    with open(filepath, 'r') as f:
        content = f.read()
    
    required_sections = [
        r'## \*\*1\. PURPOSE & SCOPE\*\*',
        r'## \*\*2\. STANDARDS INTEGRATION\*\*',
        r'## \*\*3\. MODEL ARCHITECTURE\*\*',
        r'## \*\*4\. EVENT TAXONOMY\*\*',
        r'## \*\*5\. PRIMITIVE DEFINITIONS\*\*',
        r'## \*\*6\. REFLEX PATTERNS\*\*',
        r'## \*\*7\. TESTING REQUIREMENTS\*\*',
        r'## \*\*8\. GOVERNANCE RULES\*\*',
        r'## \*\*9\. INTEGRATION CONTRACTS\*\*',
        r'## \*\*10\. DIRECTORY STRUCTURE\*\*',
        r'## \*\*11\. IMPLEMENTATION ROADMAP\*\*',
        r'## \*\*12\. ANTI-PATTERNS\*\*',
        r'## \*\*13\. MIGRATION PATH\*\*',
        r'## \*\*14\. ACCEPTANCE CRITERIA\*\*',
        r'## \*\*15\. COMPLIANCE MAPPING\*\*',
    ]
    
    missing = []
    for section in required_sections:
        if not re.search(section, content):
            missing.append(section)
    
    if missing:
        print(f"❌ {filepath} missing required sections:")
        for section in missing:
            print(f"  - {section}")
        return False
    
    print(f"✅ {filepath} SPEC-001 compliant")
    return True

if __name__ == "__main__":
    if not validate_spec_001(sys.argv[1]):
        sys.exit(1)
```

### **18.2 CI/CD Validation**

**GitHub Actions workflow:**
```yaml
# .github/workflows/spec-validation.yml
name: Specification Validation

on: [pull_request]

jobs:
  validate-specs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Validate SPEC-001 Compliance
        run: |
          python scripts/validate_spec_001.py specs/*.md
      - name: Validate SCG Artifacts
        run: |
          python scripts/generate_scg_artifacts.py --validate specs/*.md
```

---

## **19. FUTURE EXTENSIONS**

### **19.1 SCG Enhancement Roadmap**

**Phase 1: Code Generation (Q1 2026)**
- Generate Django models from model architecture specifications
- Generate Pydantic schemas from primitive InputSchema/OutputSchema
- Generate test fixtures from test specification patterns
- Generate Django migrations from model definitions

**Phase 2: Validation Automation (Q2 2026)**
- Automated compliance checking against canonical standards
- Real-time specification linting in VS Code
- CI/CD integration for specification validation
- Specification health dashboard with compliance scores

**Phase 3: AI-Assisted Authoring (Q3 2026)**
- LLM-powered specification generation from natural language
- Automated anti-pattern detection and correction
- Specification completeness suggestions
- Cross-reference validation and auto-linking

### **19.2 Federation Mesh Integration**

**Cross-Instance Specification Sharing:**
- Federated specification registry for capability discovery
- Specification versioning and compatibility tracking
- Collective learning from specification implementations
- Automated specification synchronization across instances

---

## **END OF STANDARD**

**Status:** DRAFT - Ready for Review
**Next Steps:**
1. Peer review by ≥3 architects
2. Pilot SPEC-001 with new capability (e.g., IO-001 File I/O Primitives)
3. Validate SCG artifact generation
4. Iterate based on feedback
5. Mark as APPROVED and publish to standards repository

**Document Version:** 1.0
**Total Sections:** 19
**Total Pages:** ~25 (estimated)
**Compliance Validation:** Pending

⟡ S Y N A R A / capability specification excellence
