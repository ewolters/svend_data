Document: CGS-1001:2025 | Annex C | Status: Draft | Author: Synara Standards Lab

---

# Annex C — Reference Data Schemas & Event Taxonomy
## (Informative)

## C.1 Purpose

This annex defines **canonical data models** and **event taxonomies** ensuring structural interoperability across Cognitive Governance System subsystems. While Clause 04 establishes architectural layers (Cortex, Governance, Limbic, Binder, Autodoc, Codex, Mesh, TemporalReflex) and Clause 08 specifies integration requirements (CR-08.2.2 schema registry, CR-08.2.3 cryptographic signing), this annex provides concrete schema definitions, versioning conventions, and validation procedures for operational implementation.

### C.1.1 Objectives

**Evidence Consistency:**
Standardized schemas ensure uniform evidence capture across all subsystems. EventTrace records, GovernanceEventLog entries, LimbicTelemetry metrics, Binder signatures, and Autodoc artifacts share common structural elements (correlation IDs, timestamps, hash chains) enabling cross-module queries, causal trace graph construction, and compliance reporting.

**Schema Governance:**
Centralized schema registry (per CR-08.2.2) enforces version synchronization across producers and consumers. Semantic versioning rules prevent breaking changes from cascading across module boundaries. Schema approval workflows integrate with Binder electronic signatures and TemporalReflex review cycles ensuring controlled evolution.

**Validation Automation:**
Machine-readable schemas (JSON Schema Draft 2020-12, OpenAPI 3.1) enable automated validation at compile-time, deployment-time, and runtime. Schema violations detected during preflight evaluation or evidence export prevent data corruption and audit trail gaps. Validation automation reduces manual schema review effort and accelerates development cycles while maintaining compliance rigor.

Organizations implementing CGS shall adopt schemas defined herein as normative reference implementations, customizing only where organizational-specific requirements necessitate extensions. Extensions shall preserve backward compatibility and undergo schema governance approval per §C.6.

## C.2 Schema Governance Model

### C.2.1 Schema Registry Operations

Organizations shall deploy a centralized **Schema Registry** (Confluent Schema Registry, AWS Glue Schema Registry, or custom implementation) managing event schemas, API contracts, and data model definitions:

**Registry Functions:**
- **Schema Publication**: Producers register schemas with unique identifiers (event type + version);
- **Schema Resolution**: Consumers retrieve schemas by identifier for validation;
- **Compatibility Checking**: Registry enforces compatibility rules preventing breaking changes;
- **Version Management**: Multiple schema versions coexist during transition periods.

**Registry Architecture:**
- **Storage Backend**: PostgreSQL, MySQL, or distributed key-value store (etcd, Zookeeper);
- **API Interface**: RESTful API with authentication (API keys, OAuth 2.0);
- **CLI Tools**: Command-line utilities for schema registration, retrieval, and validation;
- **Integration**: Embedded in CI/CD pipelines for automated schema validation on commit.

### C.2.2 Semantic Versioning Rules

Schemas shall adhere to **Semantic Versioning 2.0.0** (semver.org) with CGS-specific interpretations:

**Version Format: MAJOR.MINOR.PATCH**

**MAJOR (Breaking Changes):**
- Removing required fields from schema;
- Changing field data types (string → integer, object → array);
- Renaming fields without backward-compatible aliases;
- Tightening validation constraints (reducing enum values, adding required fields to previously optional).

**Impact:** All consuming subsystems must update code before producers deploy new major version. Requires coordinated rollout per CR-08.2.5.

**MINOR (Additive Changes):**
- Adding optional fields to schema;
- Adding new enum values (append-only);
- Relaxing validation constraints (making required fields optional, expanding numeric ranges);
- Adding backward-compatible field aliases.

**Impact:** Producers can deploy independently; consumers gracefully ignore unknown fields. No coordinated rollout required.

**PATCH (Non-Functional Changes):**
- Documentation updates (field descriptions, examples);
- Correcting typos in field names (without semantic changes);
- Metadata updates (schema author, changelog entries).

**Impact:** No code changes required. Deploy freely.

**Example Progression:**
```
governance.rule.created v1.0.0 (Initial release)
governance.rule.created v1.1.0 (Add optional field: "sunset_date")
governance.rule.created v1.1.1 (Fix documentation typo)
governance.rule.created v2.0.0 (Remove deprecated field: "legacy_priority")
```

### C.2.3 Retention Periods for Deprecated Schemas

Deprecated schemas shall remain accessible in registry with documented sunset dates:

**Deprecation Timeline:**
- **T+0 (Deprecation Announced)**: Schema marked deprecated, sunset date set (minimum 6 months future);
- **T+3 months**: Warning logs emitted when producers/consumers use deprecated schema;
- **T+6 months (Sunset Date)**: Deprecated schema removed from active registry, archived for audit retention;
- **T+7 years**: Archived schema retained per Tier 1 evidence requirements (CR-06.2.5).

**Archived Schema Access:**
- Archived schemas queryable via Codex API `/api/v1/schemas/archived/{schema_id}`;
- Read-only access (no new events may use archived schemas);
- Retained for forensic analysis, incident investigation, regulatory inquiries.

### C.2.4 Cryptographic Hash Anchoring (CR-08.2.2 Compliance)

Each schema version shall include cryptographic hash for integrity verification:

**Hash Computation:**
```python
import hashlib
import json

def compute_schema_hash(schema_dict):
    """Compute SHA256 hash of schema (canonical JSON serialization)."""
    canonical_json = json.dumps(schema_dict, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(canonical_json.encode('utf-8')).hexdigest()
```

**Hash Storage:**
- Schema registry stores hash alongside schema definition;
- Hash referenced in inter-system events (CR-08.2.3 cryptographic signing);
- Periodic hash verification detects schema tampering or corruption.

**Hash Chain (Blockchain-Inspired):**
- Each schema version includes hash of prior version (v1.1.0 includes hash of v1.0.0);
- Enables verification of schema lineage and change history;
- Breaks detected during auditor validation trigger schema integrity investigation.

## C.3 Event Taxonomy

### C.3.1 Event Naming Convention

Events shall follow hierarchical naming convention: `{tier}.{subsystem}.{operation}.{version}`

**Examples:**
- `tier1.cortex.event.published.v1`
- `tier2.governance.rule.evaluated.v2`
- `tier4.limbic.primitive.executed.v1`
- `tier9.binder.signature.captured.v1`
- `tier9.autodoc.documentation.generated.v1`

### C.3.2 Event Classification by Tier

Events categorized by Synara Cognitive Architecture tier (1-11):

#### Tier 1 Events (Immutable Event Capture)

**Event Types:**
- `tier1.cortex.event.published` — Event ingress into CGS
- `tier1.cortex.event.deduplicated` — Idempotency key match detected
- `tier1.cortex.dlq.event.queued` — Event failed processing, moved to Dead Letter Queue

**Data Sensitivity:** Internal (correlation IDs, event types) to Restricted (event payloads containing business data)

**Retention:** 7 years (Tier 1 evidence per CR-06.2.5)

#### Tier 2 Events (Governance Evaluation)

**Event Types:**
- `tier2.governance.preflight.invoked` — Governance evaluation requested
- `tier2.governance.rule.evaluated` — Individual rule execution
- `tier2.governance.judgment.rendered` — Final ALLOW/BLOCK/ESCALATE decision
- `tier2.governance.confidence.updated` — Bayesian confidence recalculation

**Data Sensitivity:** Restricted (rule logic, confidence scores, judgment rationale)

**Retention:** 7 years (Tier 1 evidence per CR-06.2.5)

#### Tier 3 Events (Cortex Orchestration)

**Event Types:**
- `tier3.cortex.reflex.dispatched` — Reflex invocation after ALLOW judgment
- `tier3.cortex.correlation.assigned` — Correlation ID assigned/inherited
- `tier3.cortex.circuit.opened` — Circuit breaker activated (dependency failure)
- `tier3.cortex.circuit.closed` — Circuit breaker recovered

**Data Sensitivity:** Internal (orchestration metadata, performance metrics)

**Retention:** 3 years (Tier 2 evidence per CR-06.2.5)

#### Tier 4 Events (Primitive Execution)

**Event Types:**
- `tier4.limbic.primitive.registered` — New primitive added to whitelist
- `tier4.limbic.primitive.executed` — Primitive execution completed
- `tier4.limbic.primitive.failed` — Primitive execution error
- `tier4.limbic.telemetry.emitted` — Performance metrics captured

**Data Sensitivity:** Internal (execution status, duration) to Restricted (primitive results containing sensitive data)

**Retention:** 90 days raw telemetry, 3 years aggregates (Tier 2/3 per CR-06.2.5)

#### Tier 5 Events (Reflexes)

**Event Types:**
- `tier5.reflex.triggered` — Conditional logic activated
- `tier5.reflex.ctg.edge.created` — Causal trace graph edge added
- `tier5.reflex.pattern.detected` — Motif detection identified recurring pattern

**Data Sensitivity:** Internal (reflex identifiers, trigger conditions)

**Retention:** 90 days routine, 7 years incident-related (Tier 1/3 per CR-06.2.5)

#### Tier 6 Events (Mesh Coordination)

**Event Types:**
- `tier6.mesh.node.registered` — New mesh node joined cluster
- `tier6.mesh.energy.distributed` — Energy packets allocated
- `tier6.mesh.link.latency.measured` — Inter-node latency updated

**Data Sensitivity:** Internal (node metadata, resource allocation)

**Retention:** 90 days (Tier 3 evidence per CR-06.2.5)

#### Tier 7 Events (Codex Introspection)

**Event Types:**
- `tier7.codex.api.query.executed` — Evidence query via Codex API
- `tier7.codex.schema.retrieved` — Schema registry lookup
- `tier7.codex.health.checked` — Health endpoint polled

**Data Sensitivity:** Confidential (auditor queries reveal investigation focus, sensitive evidence accessed)

**Retention:** 7 years (Tier 1 audit trail per CR-06.2.13)

#### Tier 8 Events (Dream State Simulation)

**Event Types:**
- `tier8.dream.scenario.generated` — Synthetic event created
- `tier8.dream.rule.validated` — Rule tested in Dream State
- `tier8.dream.shadow.evaluated` — Shadow mode comparison executed

**Data Sensitivity:** Public (synthetic data, no PII per GDPR Article 4(1) exclusion)

**Retention:** Ephemeral (purged after analysis per CR-06.2.5 Tier 4)

#### Tier 9 Events (Knowledge Fabric: Binder + Autodoc)

**Binder Events:**
- `tier9.binder.signature.captured` — Electronic signature recorded
- `tier9.binder.training.completed` — Training certification issued
- `tier9.binder.approval.dual.validated` — Dual authorization verified

**Autodoc Events:**
- `tier9.autodoc.documentation.generated` — Rule documentation auto-created
- `tier9.autodoc.changelog.updated` — Version diff documented

**Data Sensitivity:** Restricted (signatures bind personnel identity to governance actions)

**Retention:** 7 years (Tier 1 evidence per CR-06.2.5)

#### Tier 10 Events (Reflex LLM Interface)

**Event Types:**
- `tier10.llm.prompt.submitted` — LLM query for evidence summarization
- `tier10.llm.response.validated` — Output validation completed
- `tier10.llm.toxicity.detected` — Content filter triggered

**Data Sensitivity:** Confidential (LLM prompts may contain sensitive evidence excerpts)

**Retention:** 3 years (Tier 2 evidence per CR-06.2.10)

#### Tier 11 Events (TemporalReflex Scheduling)

**Event Types:**
- `tier11.temporal.review.scheduled` — Future governance action queued
- `tier11.temporal.review.due` — Scheduled review deadline reached
- `tier11.temporal.review.overdue` — Review deadline missed (escalation)

**Data Sensitivity:** Internal (review schedules, deadline status)

**Retention:** 5 years (Tier 2 evidence per CR-06.2.14)

### C.3.3 Data Sensitivity Levels

All events classified by sensitivity (aligned with ISO/IEC 27001 A.8.2.1):

**Public:**
- Dream State synthetic data (no PII, no business secrets);
- Published API documentation, schema definitions;
- Anonymized aggregate telemetry for transparency reports.

**Internal:**
- System health metrics, resource utilization;
- Correlation IDs, event type frequencies;
- Non-sensitive operational logs.

**Restricted:**
- Governance rule logic, confidence scores;
- Primitive execution results (may contain business data);
- Training records, personnel identities (Binder).

**Confidential:**
- Auditor evidence queries (investigation-sensitive);
- LLM prompts containing evidence excerpts;
- Incident reports, root cause analyses;
- Cryptographic key material, signatures.

**Access Controls:**
- Public: No authentication required (read-only public documentation endpoints);
- Internal: Authenticated users within organization;
- Restricted: Role-based access (governance administrators, rule authors);
- Confidential: Elevated privileges (security administrators, auditors, executives).

## C.4 Reference Schemas

### C.4.1 EventTrace Schema

**Purpose:** Immutable audit log of all events (Tier 1 evidence per CR-06.2.1).

```yaml
$schema: "http://json-schema.org/draft-07/schema#"
$id: "https://schemas.cgs-1001.org/event_trace/v1.0.0"
title: "EventTrace Record"
type: object
required: [id, name, timestamp, correlation_id, idempotency_key, payload]
properties:
  id:
    type: string
    format: uuid
    description: "Unique identifier for this event (UUIDv4)"
  name:
    type: string
    pattern: "^tier[0-9]+\\.[a-z]+\\.[a-z.]+\\.v[0-9]+$"
    description: "Event type following naming convention (tier.subsystem.operation.version)"
    examples:
      - "tier2.governance.judgment.rendered.v1"
  timestamp:
    type: string
    format: date-time
    description: "ISO 8601 UTC timestamp (microsecond precision)"
    examples:
      - "2025-10-27T14:32:15.123456Z"
  parent_id:
    type: [string, "null"]
    format: uuid
    description: "Parent event ID if this event caused by another (null for root events)"
  correlation_id:
    type: string
    format: uuid
    description: "Correlation ID linking causally related events (assigned by Cortex)"
  idempotency_key:
    type: string
    minLength: 64
    maxLength: 64
    description: "SHA256 hash for duplicate detection (computed from event content)"
    pattern: "^[a-f0-9]{64}$"
  payload:
    type: object
    description: "Event-specific data (structure defined by event type schema)"
  metadata:
    type: object
    properties:
      source_subsystem:
        type: string
        enum: [cortex, governance, limbic, binder, autodoc, codex, mesh, temporal]
      organizational_domain:
        type: string
        description: "Organizational domain scope (resolved from ProcessBinding)"
      sensitivity:
        type: string
        enum: [public, internal, restricted, confidential]
      tier:
        type: integer
        minimum: 1
        maximum: 11
        description: "Synara Cognitive Architecture tier (1-11)"
  hash:
    type: string
    minLength: 64
    maxLength: 64
    pattern: "^[a-f0-9]{64}$"
    description: "SHA256 hash of this record (computed after all fields populated)"
  previous_hash:
    type: [string, "null"]
    minLength: 64
    maxLength: 64
    pattern: "^[a-f0-9]{64}$"
    description: "SHA256 hash of prior EventTrace record (blockchain-style hash chain)"
  signature:
    type: [string, "null"]
    description: "Optional cryptographic signature for high-value events (Base64-encoded)"
additionalProperties: false
```

### C.4.2 GovernanceRule Schema

**Purpose:** Governance rule definition with lifecycle state tracking (Tier 2 per CR-05.2.1).

```yaml
$schema: "http://json-schema.org/draft-07/schema#"
$id: "https://schemas.cgs-1001.org/governance_rule/v2.0.0"
title: "Governance Rule Definition"
type: object
required: [rule_id, name, state, confidence, owner, created_at, updated_at]
properties:
  rule_id:
    type: string
    format: uuid
    description: "Unique rule identifier (UUIDv4)"
  name:
    type: string
    minLength: 3
    maxLength: 100
    description: "Human-readable rule name"
  version:
    type: string
    pattern: "^[0-9]+\\.[0-9]+\\.[0-9]+$"
    description: "Semantic version (MAJOR.MINOR.PATCH)"
    examples:
      - "2.1.3"
  state:
    type: string
    enum: [draft, testing, enabled, disabled, deprecated, archived]
    description: "Lifecycle state per CR-05.2.1"
  confidence:
    type: object
    required: [floor, ceiling, current]
    properties:
      floor:
        type: number
        minimum: 0.10
        maximum: 0.90
        description: "Minimum confidence for Enabled state (default 0.60)"
      ceiling:
        type: number
        minimum: 0.10
        maximum: 0.90
        description: "Maximum confidence cap (Bayesian update clamp)"
      current:
        type: number
        minimum: 0.00
        maximum: 1.00
        description: "Current confidence score (Bayesian posterior)"
  owner:
    type: string
    description: "Rule author user ID"
  approvers:
    type: array
    items:
      type: object
      required: [approver_id, approved_at, signature_id]
      properties:
        approver_id:
          type: string
          description: "Governance administrator who approved state transition"
        approved_at:
          type: string
          format: date-time
        signature_id:
          type: string
          format: uuid
          description: "Binder electronic signature reference"
  validation_status:
    type: object
    properties:
      dream_state_scenarios:
        type: integer
        minimum: 0
        description: "Count of Dream State scenarios executed (CR-05.2.2 requires 100+)"
      shadow_concordance:
        type: number
        minimum: 0.0
        maximum: 1.0
        description: "Shadow evaluation concordance percentage (CR-05.2.2 requires 0.95+)"
      last_tested_at:
        type: string
        format: date-time
  classification_tags:
    type: array
    items:
      type: string
      enum: [safety, ethics, integrity, compliance, system]
    description: "Rule classification per governance domains"
  created_at:
    type: string
    format: date-time
  updated_at:
    type: string
    format: date-time
  sunset_date:
    type: [string, "null"]
    format: date-time
    description: "Deprecation sunset date (null if not deprecated)"
additionalProperties: false
```

### C.4.3 BinderRecord Schema

**Purpose:** Electronic signature and training record (Tier 9 per CR-05.2.4).

```yaml
$schema: "http://json-schema.org/draft-07/schema#"
$id: "https://schemas.cgs-1001.org/binder_record/v1.0.0"
title: "Binder Electronic Signature Record"
type: object
required: [record_id, artifact_type, artifact_hash, signatories, timestamp]
properties:
  record_id:
    type: string
    format: uuid
    description: "Unique Binder record identifier"
  artifact_type:
    type: string
    enum: [rule_approval, training_completion, incident_report, schema_change, dual_authorization]
    description: "Type of artifact being signed"
  artifact_id:
    type: string
    format: uuid
    description: "Reference to artifact (e.g., rule_id, training_module_id)"
  artifact_hash:
    type: string
    minLength: 64
    maxLength: 64
    pattern: "^[a-f0-9]{64}$"
    description: "SHA256 hash of artifact at time of signature (tamper detection)"
  signatories:
    type: array
    minItems: 1
    items:
      type: object
      required: [user_id, full_name, role, signature, signed_at]
      properties:
        user_id:
          type: string
        full_name:
          type: string
        email:
          type: string
          format: email
        role:
          type: string
          enum: [governance_administrator, rule_author, ethics_board_member, security_administrator]
        signature:
          type: string
          description: "Base64-encoded cryptographic signature (RSA-2048 or ECDSA-P256)"
        signed_at:
          type: string
          format: date-time
        conditions:
          type: string
          description: "Approval conditions or caveats (optional)"
  timestamp:
    type: string
    format: date-time
    description: "Record creation timestamp (earliest signatory timestamp)"
  hash_chain_previous:
    type: [string, "null"]
    minLength: 64
    maxLength: 64
    pattern: "^[a-f0-9]{64}$"
    description: "Hash of prior Binder record (blockchain-style integrity)"
additionalProperties: false
```

### C.4.4 EvidencePackage Schema

**Purpose:** Compliance evidence export metadata (Tier 1 per CR-06.2.6, CR-06.2.10).

```yaml
$schema: "http://json-schema.org/draft-07/schema#"
$id: "https://schemas.cgs-1001.org/evidence_package/v1.0.0"
title: "Evidence Export Package"
type: object
required: [package_id, export_type, period, artifact_ids, checksum, exporter]
properties:
  package_id:
    type: string
    format: uuid
  export_type:
    type: string
    enum: [weekly, monthly, quarterly, annual, adhoc]
  period:
    type: object
    required: [start_date, end_date]
    properties:
      start_date:
        type: string
        format: date-time
      end_date:
        type: string
        format: date-time
  artifact_ids:
    type: array
    items:
      type: object
      required: [artifact_id, artifact_type, tier]
      properties:
        artifact_id:
          type: string
          description: "EVD-01, EVD-02, RLC-01, etc. per Clause 06/05 evidence artifacts"
        artifact_type:
          type: string
          enum: [event_trace, governance_log, telemetry, signature, training, documentation]
        tier:
          type: integer
          minimum: 1
          maximum: 4
          description: "Evidence retention tier (1=7yrs, 2=3-5yrs, 3=90d-1yr, 4=ephemeral)"
  retention_class:
    type: string
    enum: [tier1_7yr, tier2_3to5yr, tier3_90dto1yr, tier4_ephemeral]
  checksum:
    type: object
    required: [algorithm, manifest_hash, signature]
    properties:
      algorithm:
        type: string
        enum: [SHA256]
      manifest_hash:
        type: string
        minLength: 64
        maxLength: 64
        pattern: "^[a-f0-9]{64}$"
        description: "SHA256 hash of all artifact files concatenated"
      signature:
        type: string
        description: "Organizational key signature binding manifest to exporter"
  exporter:
    type: object
    required: [user_id, role, timestamp]
    properties:
      user_id:
        type: string
      full_name:
        type: string
      role:
        type: string
        enum: [auditor, governance_administrator, compliance_officer]
      timestamp:
        type: string
        format: date-time
  compliance_frameworks:
    type: array
    items:
      type: string
      enum: [ISO27001, SOC2, GDPR, NIST_SP_800_53, ISO42001]
    description: "Target compliance frameworks for this export"
additionalProperties: false
```

### C.4.5 AuditReport Schema

**Purpose:** Certification audit report metadata (Annex B per certification methodology).

```yaml
$schema: "http://json-schema.org/draft-07/schema#"
$id: "https://schemas.cgs-1001.org/audit_report/v1.0.0"
title: "CGS-1001 Audit Report"
type: object
required: [report_id, audit_stage, organization, findings, scorecard, auditor_signatures]
properties:
  report_id:
    type: string
    format: uuid
  audit_stage:
    type: string
    enum: [stage1_documentation, stage2_operational, stage3_cognitive_assurance, stage4_continuous]
    description: "Certification methodology stage per Annex B.3"
  audit_date_range:
    type: object
    required: [start_date, end_date]
    properties:
      start_date:
        type: string
        format: date
      end_date:
        type: string
        format: date
  organization:
    type: object
    required: [name, certification_scope]
    properties:
      name:
        type: string
      certification_scope:
        type: string
        enum: [tiers_1to5, tiers_1to9, tiers_1to11_full]
  findings:
    type: array
    items:
      type: object
      required: [finding_id, clause, severity, description, status]
      properties:
        finding_id:
          type: string
        clause:
          type: string
          pattern: "^CR-[0-9]{2}\\.[0-9]\\.[0-9]+$"
          description: "Control requirement reference (e.g., CR-05.2.2)"
        severity:
          type: string
          enum: [critical, major, minor, observation]
        description:
          type: string
        status:
          type: string
          enum: [open, verified, closed]
        remediation_due_date:
          type: string
          format: date
  scorecard:
    type: object
    required: [clause_scores, overall_score, maturity_level]
    properties:
      clause_scores:
        type: object
        properties:
          clause01:
            type: integer
            minimum: 0
            maximum: 100
          clause04:
            type: integer
            minimum: 0
            maximum: 100
          clause05:
            type: integer
            minimum: 0
            maximum: 100
          clause06:
            type: integer
            minimum: 0
            maximum: 100
          clause07:
            type: integer
            minimum: 0
            maximum: 100
          clause08:
            type: integer
            minimum: 0
            maximum: 100
      overall_score:
        type: integer
        minimum: 0
        maximum: 100
        description: "Weighted average per Annex B.4.2"
      maturity_level:
        type: integer
        minimum: 1
        maximum: 5
        description: "Maturity level (1=Initial, 2=Managed, 3=Assured, 4=Adaptive, 5=Autonomous)"
  auditor_signatures:
    type: array
    items:
      type: object
      required: [auditor_name, credential, signature, signed_at]
      properties:
        auditor_name:
          type: string
        credential:
          type: string
          description: "CGS Certified Auditor credential (e.g., CGS-CA-12345)"
        audit_firm:
          type: string
        signature:
          type: string
        signed_at:
          type: string
          format: date-time
additionalProperties: false
```

## C.5 Validation and Testing Procedures

### C.5.1 Schema Validation CLI

Organizations shall implement command-line utilities for schema validation:

```bash
# Validate all schemas in registry
python manage.py validate_schema --all

# Validate specific schema by ID
python manage.py validate_schema --schema-id "governance_rule/v2.0.0"

# Validate event payload against schema
python manage.py validate_event --event-file event.json --schema "event_trace/v1.0.0"

# Check schema compatibility (new version vs. old)
python manage.py check_compatibility \
  --base "governance_rule/v1.0.0" \
  --new "governance_rule/v2.0.0" \
  --mode backward
```

**Validation Rules:**
- JSON Schema Draft 2020-12 compliance (structural validation);
- Semantic versioning consistency (version field matches schema $id);
- Cryptographic hash verification (schema hash matches stored value);
- Cross-reference resolution (foreign keys reference valid schemas).

### C.5.2 Automated Unit Tests

**Coverage Target:** ≥95% schema coverage (all required fields tested, all enum values validated).

**Test Categories:**

**1. Positive Tests (Valid Instances):**
```python
def test_event_trace_valid_instance():
    """Valid EventTrace record should pass validation."""
    event = {
        "id": "550e8400-e29b-41d4-a716-446655440000",
        "name": "tier2.governance.judgment.rendered.v1",
        "timestamp": "2025-10-27T14:32:15.123456Z",
        "parent_id": None,
        "correlation_id": "660e8400-e29b-41d4-a716-446655440001",
        "idempotency_key": "a" * 64,
        "payload": {"judgment": "ALLOW"},
        "metadata": {"source_subsystem": "governance", "tier": 2},
        "hash": "b" * 64,
        "previous_hash": "c" * 64,
        "signature": None
    }
    validate(instance=event, schema=event_trace_schema)  # Should not raise
```

**2. Negative Tests (Invalid Instances):**
```python
def test_event_trace_missing_required_field():
    """EventTrace without required 'id' should fail validation."""
    event = {
        "name": "tier2.governance.judgment.rendered.v1",
        "timestamp": "2025-10-27T14:32:15.123456Z",
        # Missing 'id' field
    }
    with pytest.raises(ValidationError):
        validate(instance=event, schema=event_trace_schema)
```

**3. Boundary Tests (Edge Cases):**
```python
def test_governance_rule_confidence_boundary():
    """Confidence floor/ceiling must be within [0.10, 0.90] range."""
    rule = {
        "rule_id": "...",
        "confidence": {"floor": 0.05, "ceiling": 0.95, "current": 0.70}  # Invalid bounds
    }
    with pytest.raises(ValidationError):
        validate(instance=rule, schema=governance_rule_schema)
```

### C.5.3 Integration Tests with Codex OpenAPI

**Test Objective:** Validate Codex API endpoints conform to OpenAPI 3.x specifications.

**Test Procedure:**
1. Retrieve OpenAPI spec from `/api/v1/openapi.json`;
2. Generate test client from spec (using Swagger Codegen, Schemathesis);
3. Execute contract tests validating request/response payloads:
   - All required query parameters present;
   - Response status codes match spec (200, 400, 401, 404, 500);
   - Response payloads validate against schema definitions;
4. Property-based testing with Hypothesis: Generate random valid requests, verify responses.

**Example (Schemathesis):**
```python
import schemathesis

schema = schemathesis.from_uri("https://codex.example.com/api/v1/openapi.json")

@schema.parametrize()
def test_codex_api_contract(case):
    """All Codex API endpoints must conform to OpenAPI spec."""
    case.call_and_validate()  # Executes request, validates response
```

## C.6 Change Control and Deprecation Workflow

### C.6.1 Schema Change Proposal Process

**Step 1: Proposal Submission**
- Author drafts schema change with rationale, impact analysis, migration plan;
- Proposal submitted via pull request to schema registry repository;
- Automated validation checks execute (syntax, compatibility, hash computation).

**Step 2: Stakeholder Review (7-Day Period)**
- All consuming subsystems notified via Autodoc Fabric event;
- Stakeholders comment on proposal (compatibility concerns, implementation effort);
- Schema governance committee meets weekly to review proposals.

**Step 3: Approval (Binder Signature)**
- If breaking change (major version): Requires Binder dual authorization;
- If additive change (minor version): Requires single governance administrator approval;
- If non-functional (patch version): Automatic approval after automated validation.

**Step 4: Release**
- Approved schema published to registry with new version identifier;
- Changelog updated documenting change rationale and affected subsystems;
- Migration guide published for breaking changes (code examples, rollout timeline).

**Step 5: Deprecation (When Superseding Old Schema)**
- Old schema marked deprecated with sunset date annotation;
- TemporalReflex schedules sunset notification 30 days, 7 days, 1 day before removal;
- Post-sunset: Schema archived, moved to read-only status.

### C.6.2 TemporalReflex Review Cycles

Organizations shall configure TemporalReflex instances for periodic schema governance:

**Every 6 Months (Mandatory Schema Review):**
```python
temporal_reflex.schedule(
    name="schema_governance_review",
    cron="0 0 1 */6 *",  # First day of month, every 6 months
    action="review_all_schemas",
    alert_if_overdue=True,
    escalate_after_days=14
)
```

**Review Checklist:**
- [ ] Identify deprecated schemas approaching sunset (within 60 days);
- [ ] Validate schema usage metrics (schemas with zero events in 90 days → deprecation candidates);
- [ ] Review schema compatibility matrix (detect version skew across subsystems);
- [ ] Update schema documentation (broken links, outdated examples);
- [ ] Plan major version migrations (coordinate with roadmap, release planning).

### C.6.3 Schema Metadata Fields

All schemas shall include metadata section documenting lifecycle:

```yaml
metadata:
  status:
    type: string
    enum: [active, deprecated, archived]
    description: "Schema lifecycle status"
  introduced_in:
    type: string
    description: "CGS version when schema first published (e.g., 'CGS-1001:2025')"
  sunset_in:
    type: [string, "null"]
    format: date
    description: "Sunset date if deprecated (null if active)"
  successor_schema:
    type: [string, "null"]
    description: "Schema ID replacing this one (null if no successor)"
    examples:
      - "governance_rule/v3.0.0"
  changelog_url:
    type: string
    format: uri
    description: "URL to detailed changelog documenting schema evolution"
```

## C.7 Cross-References

### C.7.1 Schema Definition Languages

**ISO/IEC 19757-3:2016 (RELAX NG):**
While CGS schemas use JSON Schema for practical tooling, RELAX NG principles inform validation rigor and grammar specification.

**JSON Schema Draft 2020-12:**
Normative reference for schema syntax, validation keywords, and composition rules (allOf, anyOf, oneOf).

**OpenAPI 3.1.0:**
Codex API specifications extend JSON Schema with HTTP-specific metadata (endpoints, authentication, response codes).

### C.7.2 ISO/IEC 27001:2022 Mapping

**A.12.4 Event Logging:**
- EventTrace schema implements A.12.4.1 (comprehensive logging);
- Hash chaining satisfies A.12.4.2 (log protection);
- Sensitivity classification aligns with A.8.2.1 (information classification).

**A.18.1.3 Protection of Records:**
- EvidencePackage schema documents chain-of-custody per record protection requirements;
- Cryptographic signatures ensure authenticity and integrity.

### C.7.3 SOC 2 Trust Service Criteria

**CC7.2 System Monitoring:**
- Telemetry event taxonomy enables comprehensive monitoring evidence;
- Structured schemas facilitate automated compliance reporting.

**CC7.3 Communication of Results:**
- AuditReport schema standardizes audit findings communication;
- Scorecard provides quantitative maturity assessment.

### C.7.4 CGS Clause References

**Clause 04 (Governance Architecture):**
- EventTrace schema operationalizes Cortex event orchestration requirements;
- GovernanceRule schema implements CR-04.2.5 component versioning.

**Clause 06 (Evidence and Audit Automation):**
- EvidencePackage schema supports CR-06.2.6 automated export workflows;
- Retention tier classification aligns with CR-06.2.5 evidence classification.

**Clause 08 (System-of-Systems Integration):**
- Schema governance model implements CR-08.2.2 schema registry requirements;
- Cryptographic hash anchoring satisfies CR-08.2.3 inter-system event signing.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2025-10-27 | Synara Standards Lab | Initial draft — canonical schemas (EventTrace, GovernanceRule, BinderRecord, EvidencePackage, AuditReport), event taxonomy (Tiers 1-11), schema governance model, validation procedures |
