⟡ **SCHEMA-001: SYNARA UNIVERSAL COGNITIVE SCHEMA FRAMEWORK**

**Version:** 1.2
**Status:** APPROVED
**Date:** 2025-11-27
**Supersedes:** SCHEMA-001 v1.1 (Added Standard Family Disambiguation §1.3)
**Compliance:**
- DOC-001 ≥ 2.2 (Documentation Structure)
- XRF-001 ≥ 1.0 (Cross-Reference Syntax)
- COG-001 ≥ 1.0 (Cognitive Architecture - Confidence & Reasoning)
- PRM-001 ≥ 1.0 (Primitive Architecture - Pure Functions)
- SCH-001 ≥ 1.0 (Scheduler - DAG Integration)
- CGS-1001 ≥ 2025-RC3 (Governance - Change Control)
- SEC-001 ≥ 2.0 (Security Architecture - Multi-Tenant Isolation §5.2, Governance Rules §6)
- SEC-002 ≥ 2.0 (Security Operations - Schema Access Control §4)
- ENC-001 ≥ 1.0 (Encryption Controls - Field-Level Encryption §5)
- DB-001 ≥ 1.1 (Database Patterns - Schema-Driven Indexes §13)
- MOD-001 ≥ 1.0 (Model Lineage - Correlation Tracking)
- POL-001 ≥ 1.0 (Policy Framework - Validation Rules)
- EVT-001 ≥ 1.0 (Event Taxonomy - Schema Events)
- AUD-001 ≥ 1.1 (Audit Logging - Schema Change Audit)
- NIST SP 800-53 Rev. 5 (AC-3 Access Enforcement, AU-2 Event Logging)
**Machine-Readable:** SCHEMA-001.yaml
**Related Standards:**
- DB-001 ≥ 1.1 (Database Patterns - Schema Storage, Index Alignment §13)
- SEC-002 ≥ 2.0 (Security Operations - Runtime Access Control)
- ENC-001 ≥ 1.0 (Encryption Controls - Encrypted Field Patterns)
- AUD-001 ≥ 1.1 (Audit Logging - Schema Operation Audit)

---

## **1. PURPOSE & SCOPE**

### **1.1 Purpose**

<!-- begin: informative -->

**SCHEMA-001** establishes Synara as a **universal cognitive schema engine** capable of ingesting, validating, and reasoning over arbitrary domain models from any industry: QMS, healthcare (HL7/FHIR), manufacturing (OPC-UA), financial (EDI), or custom domains.

**Why Universal Schema?**

1. **Domain Agnostic**: One engine for QMS forms, FHIR resources, OPC-UA tags, EDI segments
2. **Cognitive Integration**: Schemas carry confidence metadata (COG-001 §5)
3. **Auto-Generation**: Forms, workflows, policies, tasks derive from schemas
4. **Governance Native**: Version control, approval workflows, audit trails (CGS-1001)
5. **Multi-Tenant**: Schema isolation and shared libraries (SEC-001 §5.2)

<!-- end: informative -->

<!-- begin: normative -->

**Core Principle**: All Synara data structures MUST be schema-driven. Schemas are versioned cognitive artifacts that define structure, validation rules, behavioral constraints, governance semantics, and reasoning hooks.

<!-- end: normative -->

### **1.2 Scope**

**Applies to**: QMS (forms, NCRs, CAPAs, audits), Healthcare (HL7/FHIR, clinical workflows), Manufacturing (OPC-UA, production orders, quality metrics), Financial (EDI, payment schemas), Custom domains

**Does NOT apply to**: Runtime execution logic (PRM-001, SCH-001), UI components (VML-001), Transport protocols (API-001, IO-001)

### **1.3 Standard Family Disambiguation**

<!-- table: standard-family -->
| Standard Family | Code Pattern | Domain | Module | NOT Related To |
|-----------------|--------------|--------|--------|----------------|
| **Schema Framework** | SCHEMA-* | Data model definitions, validation rules | `syn/schema/` | SCH-* (Scheduler) |
| **Cognitive Scheduler** | SCH-* | Task orchestration, workers, scheduling | `syn/sched/` | SCHEMA-* (Data Schemas) |

**IMPORTANT:** Despite similar prefixes, SCHEMA-001 and SCH-001 are **completely different standard families**:

- **SCHEMA-001**: Universal Cognitive **Schema** Framework—defines *data structures* and *validation rules*
- **SCH-001**: Cognitive **Scheduler** Standard—defines *task execution* and *scheduling patterns*

**DAG Disambiguation:**

Both standards mention "DAG" (Directed Acyclic Graph) but for entirely different purposes:

| Standard | DAG Type | Purpose | Example |
|----------|----------|---------|---------|
| **SCHEMA-001 §5** | Schema Graph Model | Data relationships between entities | NCR → Finding → CorrectiveAction |
| **SCH-003 §8** | Task DAG Execution | Task dependencies for execution order | ValidateData → ProcessData → SendNotification |

**Integration Point:** SCHEMA-001 §8.3 generates SCH-001 tasks from schema workflows—this is a producer-consumer relationship, not overlap:
- SCHEMA-001 **produces** task definitions from schema annotations
- SCH-001 **consumes** and executes those tasks

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

**COG-001: Cognitive Architecture**
- **§5** - Confidence scoring for schema validation
- **§6** - Reasoning workflows for complex validation
- **§8** - Temporal learning from schema violations

**PRM-001: Primitive Architecture**
- **§4** - Pure validation functions
- **§5** - Schema immutability contracts

**SCH-001: Cognitive Scheduler**
- **§18** - DAG generation from schema dependencies

**CGS-1001: Governance Framework**
- **§6** - Schema change management workflow
- **§7** - Schema approval and versioning

**SEC-001: Security Architecture**
- **§5.2** - Multi-tenant schema isolation

**POL-001: Policy Framework**
- **§8** - Auto-generate policies from schema annotations

**MOD-001: Model Lineage**
- **§4** - Schema evolution tracking

**EVT-001: Event Taxonomy**
- **§4** - Schema operation events
- **§23** - Schema Domain Event Registry (canonical event schemas for schema operations)

### **2.2 External Standards**

- JSON Schema Draft 2020-12 (RFC 8927)
- ISO/IEC 11179-3:2013 (Metadata Registries)
- HL7 FHIR R5 (Healthcare schemas)
- OPC UA Part 5 (Information Model)

---

## **3. CORE CONCEPTS**

### **3.1 Schema**

<!-- begin: normative -->

A **Schema** is a versioned, immutable definition of a data structure that includes:
1. **Structure**: Fields, types, relationships
2. **Constraints**: Validation rules (type, range, regex, cross-field)
3. **Semantics**: Governance, policy, cognitive annotations
4. **Behavior**: Event triggers, task generation, reasoning hooks

<!-- end: normative -->

### **3.2 SchemaNode**

Represents one field/entity with: `node_id`, `type` (primitive|complex), `constraints`, `metadata` (display, units, governance tags)

### **3.3 SchemaConstraint**

**Types**: (1) **Static** (type, required, min/max, enum, regex), (2) **Behavioral** (cross-field, composite), (3) **Cognitive** (confidence, anomaly)

### **3.4 SchemaBehavior**

Declarative rules for event emission (`on_create|update|delete`), task generation (SCH-001 DAG), policy invocation (POL-001)

### **3.5 SchemaEvents**

Event taxonomy per EVT-001: `registered` (new schema), `validated` (data OK), `violated` (validation fail), `versioned` (new version)

### **3.6 SchemaBindings**

Links between schemas and Synara systems:
- **Forms**: VML-001 UI generation
- **Policies**: POL-001 rule synthesis
- **Tasks**: SCH-001 DAG nodes
- **Workflows**: State machine generation

---

## **4. SCHEMA DEFINITION LANGUAGE (SDL)**

### **4.1 Format**

<!-- begin: normative -->

Schemas MUST be defined in **YAML** format with the following top-level keys:
- `schema_id`: Unique identifier
- `version`: Semantic versioning (MAJOR.MINOR.PATCH)
- `domain`: Domain namespace (e.g., `qms`, `healthcare`, `manufacturing`)
- `entity`: Entity type (e.g., `ncr`, `patient`, `workorder`)
- `fields`: List of field definitions
- `constraints`: Cross-field validation rules
- `governance`: Change control, approval workflow
- `cognitive`: Confidence rules, reasoning hooks
- `bindings`: Event, policy, task generation rules

<!-- end: normative -->

### **4.2 Field Definition**

```yaml
fields:
  - name: field_name
    type: string|integer|float|boolean|datetime|object|array|reference
    required: true|false
    default: <value>
    constraints:
      min: <number>
      max: <number>
      regex: <pattern>
      enum: [<values>]
    metadata:
      display_name: "Human-readable name"
      description: "Field description"
      units: "kg|m|USD"
      governance_tag: "PII|PHI|PROPRIETARY"
    cognitive:
      confidence_threshold: 0.85
      reasoning_workflow: "syn.reasoning.{workflow_id}"
```

---

## **5. SCHEMA GRAPH MODEL**

### **5.1 Graph Structure**

<!-- begin: normative -->

Schemas form a directed acyclic graph (DAG) where:
- **Nodes**: SchemaNodes (fields, entities)
- **Edges**: Relationships (parent/child, reference, composition)
- **Roots**: Top-level entities (NCR, Patient, WorkOrder)

<!-- end: normative -->

### **5.2 Relationships**

**Types**:
1. **Composition** (`1:N`): Parent owns children (NCR owns Findings)
2. **Reference** (`N:1`): Foreign key (NCR references Product)
3. **Many-to-Many** (`N:M`): Join table (Task to Users)
4. **Inheritance**: Schema extends another schema

### **5.3 Schema Versioning**

<!-- begin: normative -->

Schemas MUST follow semantic versioning (`MAJOR.MINOR.PATCH`) per CGS-1001 §6.

**Version Increment Rules**:

| Change Type | Version | Examples | Migration Required | Approval Required |
|-------------|---------|----------|-------------------|-------------------|
| **MAJOR** (Breaking) | X.0.0 | Remove field, change field type, rename field, change constraint (tighten), remove enum value | YES (MIG-001) | YES (CGS-1001) |
| **MINOR** (Compatible) | 0.X.0 | Add optional field, add enum value, relax constraint, add index, add reasoning hook | NO | Conditional† |
| **PATCH** (Non-functional) | 0.0.X | Update description, fix typo, update display_name, add comment, reformat | NO | NO |

† Minor changes with governance tags (PII, PHI, SAFETY, FINANCIAL) REQUIRE approval per §7.2.

**Breaking Change Detection Algorithm**:
```python
is_breaking(old_schema, new_schema):
  # Field removals
  if field in old_schema.fields and field not in new_schema.fields: return MAJOR

  # Type changes
  if old_schema.field.type != new_schema.field.type: return MAJOR

  # Required changes (optional → required)
  if not old_schema.field.required and new_schema.field.required: return MAJOR

  # Constraint tightening
  if new_schema.constraint.min > old_schema.constraint.min: return MAJOR
  if new_schema.constraint.max < old_schema.constraint.max: return MAJOR
  if new_schema.constraint.regex != old_schema.constraint.regex: return MAJOR

  # Enum removals
  if enum_value in old_schema.enum and enum_value not in new_schema.enum: return MAJOR

  # Foreign key changes
  if old_schema.foreign_key != new_schema.foreign_key: return MAJOR

  return MINOR_OR_PATCH
```

**Version Compatibility Matrix**:
- `1.x.x` → `1.y.z` (y>x): Forward compatible (old clients work)
- `1.x.x` → `2.0.0`: NOT compatible (migration required, old clients break)
- `1.x.x` → `1.x.y` (y>x): Fully compatible (transparent upgrade)

**Deprecation Lifecycle** (per CGS-1001 §6.7):
1. **Active** (current): Fully supported, default version
2. **Deprecated** (sunset notice): Supported, warnings emitted, migration path published
3. **End-of-Life** (sunset date reached): Read-only, no new instances, 90-day grace period
4. **Retired** (archived): Moved to archive, accessible for audit only

**Schema Diff Output**:
```yaml
diff:
  version_change: MAJOR  # or MINOR or PATCH
  added_fields: [field_name, ...]
  removed_fields: [field_name, ...]  # triggers MAJOR
  modified_fields:
    - field: field_name
      change: type_changed  # string → integer (MAJOR)
      old_value: string
      new_value: integer
  compatibility: BREAKING  # or COMPATIBLE or TRANSPARENT
  migration_required: true
  estimated_impact: "1,234 records require migration"
```

**Rollback Procedure**:
1. Schemas are immutable (rollback = reactivate previous version)
2. Set `active_version` pointer to previous version ID
3. Emit `schema.{domain}.rolled_back` event (EVT-001)
4. Validate no data exists that requires new version (safety check)
5. Mark current version as DEPRECATED with immediate sunset

<!-- end: normative -->

---

## **6. VALIDATION ENGINE**

### **6.1 Three-Layer Validation**

<!-- begin: normative -->

Validation MUST occur in three layers:

**Layer 1: Static Validation**
- Type checking
- Required field validation
- Range, enum, regex constraints
- Foreign key integrity

**Layer 2: Behavioral Validation**
- Cross-field constraints (if A then B)
- Composite rules (sum of fields <= max)
- State transition rules

**Layer 3: Cognitive Validation**
- Confidence scoring (COG-001 §5)
- Anomaly detection (historical comparison)
- Reasoning workflow invocation

<!-- end: normative -->

### **6.2 Validation Output**

```python
ValidationResult:
  valid: bool
  confidence: float  # 0.0-1.0
  errors: List[ValidationError]
  warnings: List[ValidationWarning]
  cognitive_metadata:
    reasoning_trace: str
    confidence_breakdown: Dict[str, float]
```

---

## **7. GOVERNANCE INTEGRATION**

### **7.1 Schema Lifecycle (CGS-1001)**

<!-- begin: normative -->

Schema changes MUST follow CGS-1001 §6 governance workflow:

1. **Draft**: Schema defined, not active
2. **Review**: Approval workflow triggered
3. **Approved**: Schema ready for deployment
4. **Active**: Schema in production use
5. **Deprecated**: Schema marked for sunset
6. **Retired**: Schema archived, no longer valid

<!-- end: normative -->

### **7.2 Approval Workflow**

Schemas with governance tags REQUIRE approval:
- `PII`, `PHI`: Data privacy officer approval
- `FINANCIAL`: Compliance officer approval
- `SAFETY`: QA manager approval

### **7.3 Change Control**

Breaking changes (MAJOR version) trigger:
- Migration planning (MIG-001)
- Backward compatibility testing
- Notification to dependent systems

---

## **8. EVENT & POLICY BINDINGS**

### **8.1 Auto-Generated Events**

<!-- begin: normative -->

Schemas MUST auto-generate EVT-001 events for:
- `schema.{domain}.{entity}.created`
- `schema.{domain}.{entity}.updated`
- `schema.{domain}.{entity}.deleted`
- `schema.{domain}.{entity}.validated`

<!-- end: normative -->

### **8.2 Auto-Generated Policies**

Schemas with constraints auto-generate POL-001 policies:

```yaml
constraints:
  - rule: "if severity == 'CRITICAL' then approval_required == true"
    policy_namespace: "qms.ncr.critical_approval"
    confidence_threshold: 0.95
```

### **8.3 Auto-Generated Tasks**

Schemas with workflows auto-generate SCH-001 DAG tasks:

```yaml
workflows:
  - on_event: created
    tasks:
      - task_id: notify_manager
        reflex: "syn.qms.notify_assignee"
        depends_on: []
```

---

## **9. SCHEMA-DRIVEN WORKFLOW GENERATION**

### **9.1 Forms Generation**

Schemas MUST auto-generate VML-001 forms:
- Input fields from `fields` definition
- Validation rules from `constraints`
- Layout hints from `metadata.display_order`

### **9.2 Workflows**

State machines derive from: States (enum values), Transitions (behavioral constraints), Actions (event bindings)

---

## **10. MULTI-TENANT MODEL**

### **10.1 Tenant Isolation (SEC-001 §5.2)**

<!-- begin: normative -->

Schemas MUST be tenant-isolated:
- Each schema has `tenant_id` field
- Schema registry enforces tenant boundaries
- Shared schemas stored in `tenant_id = 0` (global)

<!-- end: normative -->

### **10.2 Shared Schema Libraries**

Tenants can: (1) Use global schemas (read-only), (2) Fork global schemas (tenant-specific), (3) Create private schemas (tenant-only)

---

## **11. SCHEMA RUNTIME**

### **11.1 Hot Reload**

<!-- begin: normative -->

Schema changes MUST support hot reload without system restart.

<!-- end: normative -->

### **11.2 Snapshotting**

Every schema version stored immutably with: schema definition, timestamp, author, change summary

### **11.3 Temporal Constraints**

Schemas support: Valid-from/valid-to dates, Historical validation (validate against schema version at time T)

---

## **12. ADVANCED SEMANTICS**

### **12.1 Reasoning Hooks (COG-001 §6)**

Schemas can invoke reasoning workflows:

```yaml
cognitive:
  reasoning_hooks:
    - trigger: on_validation_failure
      workflow: "syn.reasoning.root_cause_analysis"
      confidence_threshold: 0.80
```

### **12.2 Confidence Propagation**

`entity_confidence = min(required_field_confidences) * avg(optional_field_confidences)`

### **12.3 Uncertainty Modeling**

Fields express uncertainty via: `value_range: [min, max, confidence]` or `probability_distribution: bayesian_prior`

---

## **13. TESTING REQUIREMENTS**

<!-- begin: normative -->

Every schema MUST have: (1) Positive tests (valid data passes), (2) Negative tests (invalid fails), (3) Boundary tests (edge cases), (4) Cognitive tests (confidence correctness)

Schema version changes MUST verify: Backward compatibility (MINOR/PATCH), Breaking change detection (MAJOR), Migration path validation

<!-- end: normative -->

---

## **14. COMPLIANCE MAPPING**

**ISO 9001:2015**: §7.5.3 (Schema versioning), §8.5.1 (Schema workflows), §10.2 (NCR validation)
**ISO 27001:2022**: A.8.1 (Governance tags), A.8.3 (Retention rules)
**SOC 2 (2023)**: CC6.1 (Schema permissions), CC7.2 (Validation events)
**HIPAA**: §164.312(a)(1) (PHI schema tags for access control)

---

## **15. MIGRATION PATH**

### **15.1 JSON Schema Migration**

Import JSON Schema Draft 2020-12:
```bash
synara schema import --format json-schema --file schema.json
```

### **15.2 FHIR Resource Migration**

Import FHIR R5 StructureDefinition:
```bash
synara schema import --format fhir --resource Patient
```

### **15.3 OPA Policy Migration**

Convert OPA policies to schema constraints:
```bash
synara schema import --format opa --policy policy.rego
```

---

## **16. REFERENCE IMPLEMENTATIONS & PATTERNS**

<!-- begin: informative -->

Production-ready schema examples demonstrating SCHEMA-001 across three domains.

<!-- end: informative -->

### **16.1 QMS NCR** (`syn.qms.ncr.v1`) — 11 fields
```yaml
severity: {type: string, enum: [MINOR, MAJOR, CRITICAL], governance_tag: SAFETY, cognitive: {threshold: 0.95}}
behavioral_constraints: ["CRITICAL → approval_required", "TRANSITIONS: OPEN → ... → CLOSED"]
governance: {SAFETY → qa_manager approval, retention: 7_YEARS ISO9001}
bindings: {events: 2, policies: auto_gen(3), tasks: [notify_qa(SLA:4h|24h), assign_capa]}
```
**Demonstrates**: State machine, approval workflow, cognitive classification, ISO 9001, auto-gen (3 policies, 2 tasks, 2 events).

### **16.2 FHIR Patient** (`syn.healthcare.patient.v1`) — 8 fields
```yaml
medical_record_number: {governance_tag: PHI, encryption_required: true}
gender: {fhir_binding: "http://hl7.org/fhir/ValueSet/administrative-gender"}
cognitive: {reasoning_hooks: [{trigger: on_create, workflow: duplicate_patient_detection}]}
governance: {PHI → data_privacy_officer, compliance: HIPAA, retention: INDEFINITE, deletion: SOFT_DELETE}
bindings: {events: [created{FULL}, updated{FIELD}, accessed{ACCESS}] HIPAA logged, encryption: AES-256-GCM}
```
**Demonstrates**: PHI/PII tags, FHIR R5 interop, HIPAA audit, role-based access, field masking, encryption, soft delete.

### **16.3 Manufacturing Work Order** (`syn.manufacturing.work_order.v1`) — 12 fields
```yaml
yield_percentage: {calculated: "(produced - rejected) / produced * 100"}
oee_score: {cognitive: {threshold: 0.85, workflow: calculate_oee}}
behavioral_constraints: ["produced <= ordered * 1.05", "COMPLETED → (start AND end AND yield)"]
cognitive: {reasoning_hooks: [{trigger: yield<95%, workflow: root_cause}], anomaly_detection: {metrics: 2, baseline: 30d}}
bindings: {policies: [quality_gate: "BLOCK IF yield<90%"], tasks: [monitor, investigate(SLA:2h)]}
```
**Demonstrates**: Calculated fields, cognitive OEE, conditional reasoning, anomaly detection, quality gates, SLA tasks.

### **16.4 Reusable Schema Patterns**

| Pattern | Syntax | Effect |
|---------|--------|--------|
| **State Machine** | `enum` + `behavioral_constraints: TRANSITIONS` | Auto-gen POL-001 policy |
| **Approval Workflow** | `governance_tag` or field condition | Triggers CGS-1001, validates `approved_by` |
| **Conditional Fields** | `required_when: 'expression'` | Behavioral constraint enforcement |
| **Calculated Fields** | `calculated: 'expression'` | Computed on save, stored |
| **Foreign Keys** | `foreign_key: schema.entity.field` | Layer 1 static validation |
| **Governance Tags** | `SAFETY\|PII\|PHI\|FINANCIAL` | Triggers approval, encryption, access control, retention |
| **Reasoning Hooks** | `trigger` + `workflow` + `confidence_threshold` | Invokes COG-001 reasoning |
| **Anomaly Detection** | `metrics` + `baseline_window` + `alert_threshold` | Statistical monitoring |

---

## **17. ACCEPTANCE CRITERIA**

<!-- begin: normative -->

**REQ-1**: Schema registry stores versioned schema definitions
**REQ-2**: Three-layer validation engine (static, behavioral, cognitive)
**REQ-3**: Tenant-isolated schema storage per SEC-001 §5.2
**REQ-4**: Auto-generate EVT-001 events for schema operations
**REQ-5**: Auto-generate POL-001 policies from schema constraints
**REQ-6**: Auto-generate SCH-001 tasks from schema workflows
**REQ-7**: Hot reload schema changes without restart
**REQ-8**: Schema versioning follows semantic versioning (MAJOR.MINOR.PATCH)
**REQ-9**: Breaking changes trigger CGS-1001 approval workflow
**REQ-10**: Schemas support COG-001 confidence scoring
**REQ-11**: Import JSON Schema, FHIR, OPA schemas
**REQ-12**: Export schemas to JSON Schema format
**REQ-13**: Schema diff tool shows version changes
**REQ-14**: Reasoning hooks invoke COG-001 workflows
**REQ-15**: Field-level governance tags (PII, PHI, PROPRIETARY)
**REQ-16**: Temporal constraints (valid-from, valid-to)
**REQ-17**: Schema-driven form generation (VML-001)
**REQ-18**: Schema inheritance and composition
**REQ-19**: Cross-schema references with foreign key validation
**REQ-20**: Historical validation (validate against past schema version)
**REQ-21**: Schema-driven index generation per DB-001 §13
**REQ-22**: Field-level encryption support per ENC-001 §5
**REQ-23**: Schema change audit logging per AUD-001 §5

<!-- end: normative -->

---

## **18. DB-001 DATABASE INTEGRATION**

### **18.1 Schema-Driven Index Generation**

<!-- begin: normative -->

**Schemas MUST define indexable fields for DB-001 §13 compliance:**

```yaml
fields:
  - name: tenant_id
    type: uuid
    indexed: true  # REQUIRED per SEC-001 §9.3
  - name: status
    type: string
    indexed: true
    enum: [OPEN, IN_PROGRESS, CLOSED]
  - name: created_at
    type: datetime
    indexed: true
```

**Index Generation Rules:**
1. All fields with `indexed: true` generate composite indexes
2. `tenant_id` ALWAYS first in composite index (DB-001 §4.2)
3. Descending sort fields use `-` prefix (`-created_at`)
4. GIN indexes auto-generated for JSONB fields with `containment_query: true`

**Cross-Reference:** DB-001 §13.1 - Schema-driven index creation

<!-- end: normative -->

### **18.2 Schema Storage Optimization**

<!-- begin: normative -->

**Schema registry tables MUST follow DB-001 patterns:**

```python
class SynaraSchema(models.Model):
    """
    Schema registry with optimized indexes.

    Cross-references:
    - SCHEMA-001 §18.2 - Schema storage optimization
    - DB-001 §4.2 - Composite index patterns
    - DB-001 §4.3 - GIN indexes for JSONB
    """
    tenant_id = models.UUIDField(db_index=True)
    schema_id = models.UUIDField(primary_key=True)
    domain = models.CharField(max_length=255)
    entity = models.CharField(max_length=255)
    version = models.CharField(max_length=50)
    definition = models.JSONField()

    class Meta:
        indexes = [
            # Tenant-scoped lookups (most common)
            models.Index(fields=['tenant_id', 'domain', 'entity']),
            # Version history queries
            models.Index(fields=['tenant_id', 'schema_id', 'version']),
            # GIN for definition search (DB-001 §4.3)
            GinIndex(fields=['definition']),
        ]
```

<!-- end: normative -->

---

## **19. ENC-001 ENCRYPTION INTEGRATION**

### **19.1 Field-Level Encryption Metadata**

<!-- begin: normative -->

**Fields with `encryption_required: true` MUST comply with ENC-001 §5:**

```yaml
fields:
  - name: ssn
    type: string
    encryption_required: true
    governance_tag: PII
    constraints:
      regex: "^\\d{3}-\\d{2}-\\d{4}$"
    encryption:
      algorithm: AES-256-GCM  # ENC-001 §4.2
      key_scope: tenant       # ENC-001 §5.2
      indexed: false          # DB-001 §12.1
```

**Encryption Field Properties:**

<!-- table: type-enumeration -->
| Property | Value | Reference |
|----------|-------|-----------|
| `algorithm` | AES-256-GCM | ENC-001 §4.2 |
| `key_scope` | tenant \| global | ENC-001 §5.2 |
| `indexed` | false (ALWAYS) | DB-001 §12.1 |
| `searchable_alias` | Optional non-sensitive alias | DB-001 §12.3 |

<!-- end: normative -->

### **19.2 Governance Tag Encryption Triggers**

<!-- begin: normative -->

**Governance tags automatically enable encryption:**

<!-- table: type-enumeration -->
| Governance Tag | Encryption Required | Key Scope | Retention |
|----------------|--------------------:|-----------|-----------|
| `PII` | YES | tenant | 7 years |
| `PHI` | YES | tenant | HIPAA (indefinite) |
| `FINANCIAL` | YES | tenant | SOX (7 years) |
| `SAFETY` | OPTIONAL | tenant | ISO 9001 (7 years) |

**Cross-Reference:** ENC-001 §5.3 - Automatic encryption for sensitive data

<!-- end: normative -->

### **19.3 Searchable Encrypted Fields Pattern**

<!-- begin: normative -->

**Encrypted fields with search requirements use blind index pattern:**

```yaml
fields:
  - name: email
    type: string
    encryption_required: true
    governance_tag: PII
    searchable:
      method: blind_index  # ENC-001 §5.5
      hash_algorithm: HMAC-SHA256
      indexed: true
```

**Blind Index Pattern:**
1. Store encrypted value in `email_encrypted` (not indexable)
2. Store HMAC hash in `email_blind_index` (indexable)
3. Search by computing HMAC of search term
4. Per-tenant HMAC keys prevent cross-tenant correlation

**Cross-Reference:** DB-001 §12.3 - JSONB encryption patterns, ENC-001 §5.5

<!-- end: normative -->

---

## **20. AUD-001 AUDIT INTEGRATION**

### **20.1 Schema Change Audit Trail**

<!-- begin: normative -->

**All schema operations MUST generate audit events per AUD-001 §5:**

<!-- table: type-enumeration -->
| Operation | Event Name | Audit Fields |
|-----------|------------|--------------|
| Create | `schema.{domain}.created` | schema_id, version, created_by |
| Update | `schema.{domain}.versioned` | old_version, new_version, change_summary |
| Deprecate | `schema.{domain}.deprecated` | sunset_date, migration_path |
| Retire | `schema.{domain}.retired` | archive_location, final_instance_count |

**Audit Event Integration:**

```python
# Schema operation audit per AUD-001 §5
{
    "correlation_id": "{{event.correlation_id}}",
    "tenant_id": "{{schema.tenant_id}}",
    "event_name": "schema.qms.ncr.versioned",
    "payload": {
        "schema_id": "syn.qms.ncr",
        "old_version": "1.0.0",
        "new_version": "2.0.0",
        "change_type": "MAJOR",
        "changed_by": "{{user.id}}",
        "approval_id": "{{governance.approval_id}}"
    }
}
```

<!-- end: normative -->

---

**END OF SCHEMA-001**
