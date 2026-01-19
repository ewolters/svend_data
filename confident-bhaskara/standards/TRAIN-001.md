# TRAIN-001: Training Record System Standard

**Standard ID:** TRAIN-001
**Version:** 1.0.0
**Status:** DRAFT
**Effective Date:** TBD
**Owner:** Claude_doc_mgr
**Last Updated:** 2025-12-17

---

## 1. Scope and Purpose

### 1.1 Purpose

This standard defines the requirements for the Training Record System within Synara QMS. The system provides comprehensive management of training records, certifications, and scheduled recertification to ensure organizational competency compliance.

### 1.2 Scope

This standard applies to:

- Training module creation and management
- Training assignment and completion tracking
- Certification lifecycle management
- E-signature verification for training completion
- Automated recertification scheduling
- Integration with Binder, Tempora, Forms, and Org systems

### 1.3 Core Principles

1. **Training is not complete until it is recorded, signed, and verifiable**
2. **Recertification is not optional; it is scheduled automatically**
3. **Knowledge transfer creates institutional memory in the CTG**
4. **Training records are immutable once certified**

### 1.4 Compliance Frameworks

This standard supports compliance with:

- **21 CFR Part 11** - Electronic records and signatures
- **ISO 9001:2015** - Quality management systems (§7.2, §7.3)
- **ISO 27001:2022** - Information security (A.6.3)
- **GMP** - Good manufacturing practice (§211.25)

---

## 2. Normative References

The following standards are referenced by this document:

| Standard | Title | Sections |
|----------|-------|----------|
| SYS-100 | System Architecture | Layer placement |
| SDK-001 | Entity Patterns | Base model requirements |
| DAT-001 | Data Model Standard | Model design |
| EVT-001 | Event Taxonomy | Event patterns |
| SIG-001 | E-Signature Standard | Signature requirements |
| BIND-001 | Binder Document Control | Document integration |
| SCH-001 | Tempora Scheduler | Scheduling integration |
| ORG-001 | Organization Hierarchy | Domain scoping |
| REF-001 | Reflex Standard | Reflex patterns |
| PRM-001 | Primitive Standard | Primitive patterns |
| RCONF-001 | Reflex Configuration | QMS reflexes |
| ECONF-001 | Event Configuration | Event registration |

---

## 3. Terminology

### 3.1 Definitions

| Term | Definition |
|------|------------|
| **Training Module** | A defined unit of training content that can be assigned to users |
| **Training Assignment** | The assignment of a training module to a specific user |
| **Training Certification** | A record of completed training with verification signatures |
| **Training Record** | A detailed record of individual training sessions |
| **Recertification** | The process of renewing an expired or expiring certification |
| **E-Signature Evidence** | Tamper-evident JSON payload containing signature verification data |
| **Org Domain** | Organizational unit to which training modules and users belong |

### 3.2 Abbreviations

| Abbreviation | Meaning |
|--------------|---------|
| CTG | Causal Trace Graph |
| SBL | Synara Biological Layer |
| TRN | Training |
| CERT | Certification |

---

## 4. Data Model

### 4.1 TrainingModule

Defines a training module that can be assigned to users.

**Required Fields:**

| Field | Type | Description |
|-------|------|-------------|
| id | UUID | Primary key |
| title | CharField(255) | Module title |
| code | CharField(50) | Unique code (e.g., TRN-001) |
| org_domain_id | ForeignKey | Org domain ownership |
| status | CharField(20) | draft, active, retired |
| tenant_id | UUID | Tenant isolation |

**Optional Fields:**

| Field | Type | Description |
|-------|------|-------------|
| description | TextField | Training content description |
| binder_document_id | ForeignKey | Linked training document |
| recert_interval_days | PositiveInteger | Days until recertification |
| is_required | Boolean | Mandatory training flag |
| requires_instructor | Boolean | Instructor signature required |
| passing_score | PositiveInteger | Minimum passing score |
| version | CharField(20) | Semantic version |

**Base Class:** `SynaraEntity` (SDK-001)

### 4.2 TrainingAssignment

Assigns a training module to a specific user.

**Required Fields:**

| Field | Type | Description |
|-------|------|-------------|
| id | UUID | Primary key |
| module_id | ForeignKey | Training module |
| user_id | UUID | Assigned user |
| assigned_by | UUID | Assigning user |
| assigned_at | DateTime | Assignment timestamp |
| status | CharField(20) | assigned, in_progress, completed, expired, revoked |
| assignment_source | CharField(30) | manual, event, recertification, workflow, onboarding |

**Status Transitions:**

```
ASSIGNED → IN_PROGRESS → COMPLETED
    ↓           ↓
  REVOKED    EXPIRED
```

### 4.3 TrainingCertification

Records completed training with certification details.

**Required Fields:**

| Field | Type | Description |
|-------|------|-------------|
| id | UUID | Primary key |
| assignment_id | OneToOneField | Completed assignment |
| module_id | ForeignKey | Training module (denormalized) |
| user_id | UUID | Certified user |
| certified_at | DateTime | Certification timestamp |
| signature_evidence | JSONField | E-signature evidence |

**Optional Fields:**

| Field | Type | Description |
|-------|------|-------------|
| expires_at | DateTime | Expiration date |
| trainee_signature_id | ForeignKey | Trainee signature record |
| instructor_signature_id | ForeignKey | Instructor signature record |
| certificate_number | CharField(50) | Certificate identifier |
| score | PositiveInteger | Score achieved |

### 4.4 TrainingRecord

Records individual training session details.

**Required Fields:**

| Field | Type | Description |
|-------|------|-------------|
| certification_id | ForeignKey | Parent certification |
| session_date | DateTime | Session date/time |
| duration_minutes | PositiveInteger | Session duration |
| session_type | CharField(30) | classroom, online, on_the_job, self_study, practical |

---

## 5. E-Signature Evidence

### 5.1 Schema

E-signature evidence is stored as a tamper-evident JSON payload in `TrainingCertification.signature_evidence`.

```json
{
  "schema_version": "1.0.0",
  "trainee_signature": {
    "signature_record_id": "uuid",
    "signer_user_id": "uuid",
    "signed_at": "ISO-8601 datetime",
    "signature_meaning": "completion",
    "signature_hash": "sha256:...",
    "ip_address": "string",
    "user_agent": "string"
  },
  "instructor_signature": {
    "signature_record_id": "uuid",
    "signer_user_id": "uuid",
    "signed_at": "ISO-8601 datetime",
    "signature_meaning": "acknowledgment",
    "signature_hash": "sha256:..."
  },
  "content_hash": "sha256:...",
  "verification_chain": [...]
}
```

### 5.2 Signature Requirements

| Signature Type | Required | Role | Meaning |
|----------------|----------|------|---------|
| Trainee | Always | TRAINEE | COMPLETION |
| Instructor | Configurable | INSTRUCTOR | ACKNOWLEDGMENT |

### 5.3 Verification

Signature evidence MUST:

1. Include SHA-256 hash of signed content
2. Include timestamp of signature
3. Reference SignatureRecord via ID
4. Be immutable once created
5. Be verifiable via `verify_signature_evidence()` function

---

## 6. Certification Lifecycle

### 6.1 State Machine

```
┌─────────────────┐
│   ASSIGNED      │ ─── User receives training assignment
└────────┬────────┘
         │ start_training()
         ▼
┌─────────────────┐
│  IN_PROGRESS    │ ─── User begins training
└────────┬────────┘
         │ complete_training(signatures)
         ▼
┌─────────────────┐
│   COMPLETED     │ ─── Training completed with signatures
└────────┬────────┘
         │ (automatic)
         ▼
┌─────────────────┐        ┌─────────────────┐
│   CERTIFIED     │ ──────►│    EXPIRED      │
└────────┬────────┘  time  └────────┬────────┘
         │                          │
         │ recert_due               │ recert_due
         ▼                          ▼
┌─────────────────────────────────────────────┐
│             RECERT_NEEDED                    │
│     (triggers new assignment creation)       │
└─────────────────────────────────────────────┘
```

### 6.2 Lifecycle Events

| Transition | Event Emitted |
|------------|---------------|
| → ASSIGNED | `workflow.training.assignment.assigned` |
| → IN_PROGRESS | `workflow.training.assignment.started` |
| → COMPLETED | `compliance.training.assignment.completed` |
| → CERTIFIED | `compliance.training.certification.created` |
| → EXPIRED | `compliance.training.certification.expired` |
| → RECERT_NEEDED | `workflow.training.recertification.due` |

---

## 7. Recertification Scheduling

### 7.1 Tempora Integration

Recertification is scheduled via Tempora (SCH-001) when a certification is created.

**Task Type:** `training_recertification`

**Temporal Behavior:**
- **Anticipation warnings:** 30, 14, 7, 1 day(s) before expiry
- **Due trigger:** On expiration date

### 7.2 Scheduling Process

1. Certification created with `expires_at` date
2. `schedule_recertification` reflex triggers
3. Tempora task created with anticipation pattern
4. Warnings emitted at 30, 14, 7, 1 day(s)
5. On due date, `training.recertification.due` event emitted
6. Reflex triggers `AssignTrainingPrimitive` for recertification

### 7.3 Configuration

| Parameter | Default | Description |
|-----------|---------|-------------|
| anticipation_days | [30, 14, 7, 1] | Warning schedule |
| auto_reassign | true | Auto-assign on expiry |
| grace_period_days | 0 | Grace period after expiry |

---

## 8. Event Catalog

### 8.1 Module Events

| Event | Category | Description |
|-------|----------|-------------|
| `compliance.training.module.created` | compliance | Module created |
| `compliance.training.module.updated` | compliance | Module updated |
| `compliance.training.module.activated` | compliance | Module activated |
| `compliance.training.module.retired` | compliance | Module retired |

### 8.2 Assignment Events

| Event | Category | Description |
|-------|----------|-------------|
| `workflow.training.assignment.assigned` | workflow | Training assigned |
| `workflow.training.assignment.started` | workflow | Training started |
| `compliance.training.assignment.completed` | compliance | Training completed |
| `compliance.training.assignment.expired` | compliance | Assignment expired |
| `compliance.training.assignment.revoked` | compliance | Assignment revoked |

### 8.3 Certification Events

| Event | Category | Description |
|-------|----------|-------------|
| `compliance.training.certification.created` | compliance | Certification created |
| `compliance.training.certification.expired` | compliance | Certification expired |

### 8.4 Recertification Events

| Event | Category | Description |
|-------|----------|-------------|
| `workflow.training.recertification.warning` | workflow | Expiry warning |
| `workflow.training.recertification.due` | workflow | Recertification due |
| `workflow.training.recertification.scheduled` | workflow | Recertification scheduled |

---

## 9. Primitives and Reflexes

### 9.1 AssignTrainingPrimitive

**Purpose:** Assign training module to users

**Inputs:**
- `module_id` (UUID)
- `user_ids` (List[UUID])
- `due_date` (Optional[DateTime])
- `assigned_by` (UUID)

**Outputs:**
- `assignment_ids` (List[UUID])
- `events_emitted` (int)

**Location:** `cognition/primitives/training/assign_training.py`

### 9.2 CompleteTrainingPrimitive

**Purpose:** Complete training with signature evidence

**Inputs:**
- `assignment_id` (UUID)
- `trainee_signature` (SignatureData)
- `instructor_signature` (Optional[SignatureData])

**Outputs:**
- `certification_id` (UUID)
- `expires_at` (Optional[DateTime])
- `recert_scheduled` (bool)

**Location:** `cognition/primitives/training/complete_training.py`

### 9.3 CheckRecertificationPrimitive

**Purpose:** Check for expiring certifications

**Inputs:**
- `days_ahead` (int, default: 30)
- `tenant_id` (UUID)

**Outputs:**
- `expiring_count` (int)
- `warnings_sent` (int)
- `reassignments_triggered` (int)

**Location:** `cognition/primitives/training/check_recertification.py`

### 9.4 Reflex Registrations

| Reflex ID | Trigger Event | Primitive |
|-----------|---------------|-----------|
| TRAIN-REF-001 | assignment.assigned | notify_user |
| TRAIN-REF-002 | recertification.due | AssignTrainingPrimitive |
| TRAIN-REF-003 | certification.created | schedule_tempora_task |
| TRAIN-REF-004 | certification.expired | escalate_compliance_issue |
| TRAIN-REF-005 | recertification.warning | notify_user |
| TRAIN-REF-006 | binder.document.approved | identify_training_needs |

---

## 10. CTG Integration

### 10.1 Edge Types

| Edge Type | Source | Target | Description |
|-----------|--------|--------|-------------|
| trained_on | Certification | Document | User trained on document |
| certified_by | Certification | Signature | Certification signed |
| recertification_for | Certification | Certification | Recertification chain |
| assigned_to | Assignment | User | Training assigned |

### 10.2 Lineage Tracking

All training events create CTG edges for complete auditability:

```
TrainingModule
  ← assigned_as → TrainingAssignment
  ← completed_as → TrainingCertification
  ← signed_by → SignatureRecord
  ← trained_on → BinderDocument
```

---

## 11. Governance Rules

### 11.1 Training Governance

| Rule | Description | Enforcement |
|------|-------------|-------------|
| TRN-GOV-001 | Required training must be completed by due date | Warning + escalation |
| TRN-GOV-002 | Expired certifications prevent certain actions | Policy enforcement |
| TRN-GOV-003 | Instructor signature required for certain modules | Form validation |

### 11.2 Permission Model

| Permission | Description |
|------------|-------------|
| training.view_module | View training modules |
| training.add_module | Create training modules |
| training.change_module | Modify training modules |
| training.assign_training | Assign training to users |
| training.complete_training | Complete own training |
| training.view_certifications | View certifications |
| training.manage_certifications | Manage certifications |

---

## 12. Anti-Patterns

### 12.1 TRAIN-AP-001: Unsigned Completion

**Description:** Completing training without proper signature evidence.

**Detection:** Certification with empty `signature_evidence`.

**Prevention:** `CompleteTrainingPrimitive` validates signatures before creating certification.

### 12.2 TRAIN-AP-002: Manual Expiry Override

**Description:** Manually extending certification expiry without recertification.

**Detection:** `expires_at` modified without new certification.

**Prevention:** Certification records are immutable; new certification required for extension.

### 12.3 TRAIN-AP-003: Cross-Tenant Assignment

**Description:** Assigning training from one tenant to user in another.

**Detection:** `module.tenant_id != assignment.tenant_id`.

**Prevention:** Tenant isolation enforced in `AssignTrainingPrimitive`.

### 12.4 TRAIN-AP-004: Direct Database Modification

**Description:** Modifying training records directly instead of via primitives.

**Detection:** Records without corresponding events.

**Prevention:** Use V2 primitives with persistence intents.

---

## 13. Acceptance Criteria

### 13.1 Functional Requirements

| ID | Requirement | Verification |
|----|-------------|--------------|
| TRAIN-AC-001 | Training modules can be created and assigned | Integration test |
| TRAIN-AC-002 | Training completion captures e-signatures | Integration test |
| TRAIN-AC-003 | Certifications track expiration correctly | Unit test |
| TRAIN-AC-004 | Recertification schedules via Tempora | Integration test |
| TRAIN-AC-005 | Events emit for all state transitions | Unit test |
| TRAIN-AC-006 | Reflexes trigger on appropriate events | Integration test |

### 13.2 Performance Requirements

| ID | Requirement | Target |
|----|-------------|--------|
| TRAIN-PERF-001 | Training assignment | < 100ms |
| TRAIN-PERF-002 | Certification lookup | < 50ms |
| TRAIN-PERF-003 | Recertification batch (1000 records) | < 5s |

### 13.3 Security Requirements

| ID | Requirement | Verification |
|----|-------------|--------------|
| TRAIN-SEC-001 | All queries scoped by tenant_id | Code review |
| TRAIN-SEC-002 | E-signatures verified per SIG-001 | Integration test |
| TRAIN-SEC-003 | CTG edges created for training events | Integration test |

---

## 14. Compliance Mapping

### 14.1 21 CFR Part 11

| Control | Implementation |
|---------|----------------|
| §11.10(e) | Training record authority via permissions |
| §11.50 | Signature meaning stored in evidence |
| §11.70 | Signature/record linkage via correlation_id |

### 14.2 ISO 9001:2015

| Clause | Implementation |
|--------|----------------|
| §7.2 Competence | Certification tracking |
| §7.3 Awareness | Required training modules |

### 14.3 ISO 27001:2022

| Control | Implementation |
|---------|----------------|
| A.6.3 | Information security training modules |

### 14.4 GMP

| Section | Implementation |
|---------|----------------|
| §211.25 | Personnel qualification records |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-12-17 | Claude | Initial draft |

---

## Appendix A: JSON Schema Reference

See `data_model.yaml` for complete JSON schema definitions.

## Appendix B: Event Payload Reference

See `event_definitions.yaml` for complete event payload schemas.

## Appendix C: API Reference

See `integration_points.yaml` for complete API endpoint reference.
