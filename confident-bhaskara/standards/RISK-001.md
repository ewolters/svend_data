⟡ **RISK-001: RISK MANAGEMENT STANDARD**

**Version:** 1.1
**Status:** APPROVED
**Date:** 2025-11-27
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 2.2 (Canonical Documentation Structure - Mandatory Sections §4, Cross-Reference Syntax §8)
- XRF-001 ≥ 1.0 (Cross-Reference Engine - Reference Validation §§1.1, 3.2)
- SBL-001 ≥ 1.0 (Biological Layering - Layer 2 Governance §6.2)
- GOV-001 ≥ 1.1 (Governance Patterns - Preflight Validation §8)
- AUD-001 ≥ 1.1 (Audit Logging - Risk Decision Trail)
- CTG-001 ≥ 2.0 (Causal Trace Graph - Risk Evidence Lineage §10)
- EVT-001 ≥ 1.0 (Event Taxonomy - Risk Events §4)
- DAT-001 ≥ 1.0 (Data Model Design - Risk Entity Fields §4)
- SEC-001 ≥ 2.0 (Security Architecture - Tenant Isolation §5.2)
- CGS-1001 ≥ 2025-RC3 (Cognitive Governance - Risk-Based Decision Making)
- ISO 14971:2019 (Medical Devices - Application of Risk Management)
- ISO 31000:2018 (Risk Management - Guidelines)
- ISO 27001:2022 A.6.1.2 (Risk Assessment)
- ISO 9001:2015 §6.1 (Actions to Address Risks and Opportunities)
- SOC 2 (2023 TSC) CC3.1, CC3.2 (Risk Assessment and Mitigation)
**Machine-Readable:** RISK-001.yaml
**Related Standards:**
- RISK-002 ≥ 1.0 (Risk Implementation - Models, Primitives, Reflexes, Events §2-9)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

<!-- begin: informative -->

RISK-001 defines the **Risk Management Standard** for Synara—a comprehensive framework for identifying, assessing, treating, and monitoring risks using Failure Mode and Effects Analysis (FMEA) methodology. This standard also establishes a universal Risk Registry pattern applicable to any risk-like object requiring systematic management.

<!-- end: informative -->

<!-- begin: normative -->

This standard establishes:
- **FMEA Methodology** for quantitative risk assessment (§4)
- **Risk Registry Architecture** for universal risk-like object management (§5)
- **Risk Priority Number (RPN)** calculation and thresholds (§6)
- **Risk Treatment Patterns** for mitigation, acceptance, transfer, avoidance (§7)
- **Risk Review Workflow** for approval and audit compliance (§8)
- **Evidence Integration** with CTG-001 and compliance systems (§9)
- **Internal Risk Management** for Synara's organizational risks (§10)

**Split Architecture (RISK Dyad):**

<!-- table: integration-mapping -->
| Standard | Role | Scope |
|----------|------|-------|
| **RISK-001** | Conceptual Standard | FMEA methodology, RPN thresholds, risk registry patterns |
| **RISK-002** | Implementation Standard | Django models, primitives, reflexes, events |

**Dual Purpose:**

> RISK-001 serves two complementary functions:
> 1. **Product Risk Management** - FMEA for customer-facing risk assessment
> 2. **Internal Risk Management** - Synara's organizational risk register

**Core Principle:**

> Risk management is not about eliminating all risk—it is about making informed decisions under uncertainty. Every risk must be quantified, prioritized, and either treated or consciously accepted with documented rationale.

<!-- end: normative -->

### **1.2 What is Risk Management?**

<!-- begin: informative -->

**Risk** is the effect of uncertainty on objectives—the combination of the probability of an event occurring and the magnitude of its consequences. In Synara's context, risk management encompasses:

1. **Safety Risks** - Potential harm to users, patients, or systems
2. **Quality Risks** - Defects, non-conformances, process failures
3. **Operational Risks** - Business continuity, supply chain, staffing
4. **Compliance Risks** - Regulatory violations, audit findings
5. **Security Risks** - Data breaches, unauthorized access (see SEC-001)
6. **Product Development Risks** - Technical debt, feature delays, scope creep

**FMEA (Failure Mode and Effects Analysis)** is a systematic, proactive method for evaluating a process to identify where and how it might fail and to assess the relative impact of different failures. Originally developed for aerospace engineering, FMEA has become the gold standard for risk assessment in healthcare, automotive, and quality management systems.

<!-- end: informative -->

### **1.3 Scope**

**Applies to:**
<!-- rule: mandatory -->
- All product and operational risks managed within Synara
- Safety-critical risk assessments (ISO 14971 compliance)
- Quality management system risks (ISO 9001 §6.1)
- Information security risks (ISO 27001 A.6.1.2)
- Internal organizational risks (operational, financial, strategic)
- Any entity requiring systematic risk-like management via the Risk Registry

**Does NOT apply to:**
<!-- rule: prohibited -->
- Security-specific threat modeling (see SEC-001 §7)
- Governance rule evaluation (see GOV-001 §5)
- Financial risk calculations (see dedicated Finance module)
- Project management risk tracking (use Task Management for scheduling risks)

### **1.4 Risk Management in the Synara Architecture**

<!-- begin: informative -->

Risk management operates as a cross-cutting concern integrated at multiple architectural layers:

```
┌─────────────────────────────────────────────────────────────────┐
│ Layer 2: Governance (SBL-001 §6.2)                              │
│   └── Risk-based governance rules evaluate RPN thresholds       │
├─────────────────────────────────────────────────────────────────┤
│ Layer 7: Execution (SBL-001 §6.7)                               │
│   └── Risk primitives: normalize, recalculate, flag, adjust     │
├─────────────────────────────────────────────────────────────────┤
│ Layer 9: Memory (SBL-001 §6.9)                                  │
│   └── Risk evidence persisted to CTG with causal lineage        │
├─────────────────────────────────────────────────────────────────┤
│ Compliance Module                                                │
│   └── EvidenceLink records connect risks to control objectives  │
├─────────────────────────────────────────────────────────────────┤
│ Risk Registry (syn/risk)                                         │
│   └── Risk, Mitigation, RiskReview models with FMEA scores      │
└─────────────────────────────────────────────────────────────────┘
```

**Integration Points:**
- **GOV-001**: High-RPN risks trigger governance escalation
- **CTG-001**: Risk assessments create evidence nodes in causal trace
- **AUD-001**: All risk changes generate audit log entries
- **SEC-001**: Security risks integrate with threat assessment

<!-- end: informative -->

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Foundation Standards**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Standard | Section | Requirement | RISK-001 Implementation |
|----------|---------|-------------|-------------------------|
| **SBL-001** | §6.2 | Governance layer | Risk-based governance rules |
| **SBL-001** | §6.7 | Execution layer | Risk primitives (normalize, recalc) |
| **SBL-001** | §6.9 | Memory layer | Risk evidence to CTG |
| **GOV-001** | §5 | Judgment semantics | RPN threshold escalation |
| **GOV-001** | §7 | Escalation patterns | High-risk escalation workflow |
| **CTG-001** | §10 | Integration patterns | Risk evidence nodes |
| **AUD-001** | §5.3 | Governance events | Risk decision audit trail |
| **EVT-001** | §4.1 | Event naming | risk.* event taxonomy |
| **DAT-001** | §4 | Field standards | Risk model fields |
| **SEC-001** | §5.2 | Tenant isolation | Risk tenant_id isolation |

<!-- end: normative -->

### **2.2 External Standards**

<!-- begin: normative -->

**ISO 14971:2019 - Medical Devices Risk Management**
- §4.1 Risk management process
- §5 Risk analysis (hazard identification, severity, probability)
- §6 Risk evaluation (acceptability criteria)
- §7 Risk control (mitigation measures)
- §8 Evaluation of residual risk

**ISO 31000:2018 - Risk Management Guidelines**
- §5 Framework principles
- §6 Risk assessment process
- §7 Risk treatment options

**ISO 27001:2022 - Information Security Management**
- A.6.1.2 Risk assessment methodology
- A.6.1.3 Risk treatment planning

**ISO 9001:2015 - Quality Management Systems**
- §6.1 Actions to address risks and opportunities
- §6.1.2 Risk-based thinking

**SOC 2 (2023 TSC) - Trust Service Criteria**
- CC3.1 Risk assessment frequency
- CC3.2 Risk mitigation strategies
- CC3.3 Risk acceptance documentation

<!-- end: normative -->

---

## **3. TERMINOLOGY**

### **3.1 Core Risk Concepts**

<!-- begin: normative -->

**Risk**
- The combination of the probability of occurrence of harm and the severity of that harm (ISO 14971 §3.18). In FMEA context: the product of Frequency, Severity, and Detection scores.

**Risk Priority Number (RPN)**
- Quantitative risk score calculated as: `RPN = Frequency × Severity × Detection`. Range: [1, 1000]. Used to prioritize risks for treatment.

**FMEA (Failure Mode and Effects Analysis)**
- Systematic methodology for identifying potential failure modes, their causes and effects, and quantifying risk using standardized scoring criteria.

**Failure Mode**
- The manner in which a process, product, or system could potentially fail to meet design intent or specified requirements.

**Risk Registry**
- Centralized repository of identified risks with their assessments, treatments, and status. Applicable to any risk-like object requiring systematic management.

**Risk Treatment**
- Process to modify risk. Options: Avoid, Reduce (Mitigate), Transfer, Accept.

<!-- end: normative -->

### **3.2 FMEA Score Components**

<!-- begin: normative -->

**Frequency (F)**
- Probability of the failure mode occurring. Scale: 1 (rare) to 10 (very frequent). Also called "Occurrence" in traditional FMEA.

**Severity (S)**
- Impact magnitude if the failure mode occurs. Scale: 1 (negligible) to 10 (catastrophic). Reflects harm potential.

**Detection (D)**
- Difficulty of detecting the failure mode before it causes harm. Scale: 1 (easily detected) to 10 (undetectable). Higher values indicate harder detection.

**Risk Level**
- Categorical classification based on RPN thresholds:
  - **CRITICAL**: RPN ≥ 200
  - **HIGH**: RPN ≥ 100
  - **MEDIUM**: RPN ≥ 50
  - **LOW**: RPN < 50

<!-- end: normative -->

### **3.3 Risk Treatment Terms**

<!-- begin: normative -->

**Mitigation**
- Action taken to reduce either frequency, severity, or detection score. A mitigation with verified effectiveness reduces RPN.

**Residual Risk**
- Risk remaining after all planned mitigations are applied. Must be evaluated against acceptability criteria.

**Risk Acceptance**
- Formal decision to accept a risk at its current level, documented with rationale and approver signature.

**Risk Owner**
- Individual accountable for managing and monitoring a specific risk. Responsible for treatment implementation.

**Risk Review**
- Periodic assessment of risk status, RPN accuracy, and mitigation effectiveness. Creates immutable audit record.

<!-- end: normative -->

---

## **4. FMEA METHODOLOGY**

### **4.1 FMEA Process Overview**

<!-- begin: normative -->
<!-- rule: mandatory -->

**All risk assessments MUST follow the FMEA process:**

<!-- diagram: architecture | standards: RISK-001, ISO-14971 -->
```
┌─────────────────────────────────────────────────────────────────┐
│ 1. IDENTIFICATION                                                │
│    └── Identify potential failure modes, hazards, or risks      │
├─────────────────────────────────────────────────────────────────┤
│ 2. ANALYSIS                                                      │
│    └── Determine causes, effects, and current controls          │
├─────────────────────────────────────────────────────────────────┤
│ 3. SCORING                                                       │
│    └── Assign Frequency, Severity, Detection scores (1-10)      │
├─────────────────────────────────────────────────────────────────┤
│ 4. PRIORITIZATION                                                │
│    └── Calculate RPN = F × S × D, rank by priority              │
├─────────────────────────────────────────────────────────────────┤
│ 5. TREATMENT                                                     │
│    └── Define mitigations for high-priority risks               │
├─────────────────────────────────────────────────────────────────┤
│ 6. VERIFICATION                                                  │
│    └── Re-score after mitigation, verify RPN reduction          │
├─────────────────────────────────────────────────────────────────┤
│ 7. MONITORING                                                    │
│    └── Ongoing review, residual risk acceptance                 │
└─────────────────────────────────────────────────────────────────┘
```

<!-- end: normative -->

### **4.2 Score Definitions**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Frequency (Occurrence) Scale:**

<!-- table: type-enumeration -->
| Score | Rating | Description | Probability |
|-------|--------|-------------|-------------|
| 1 | Remote | Failure unlikely | < 1 in 1,000,000 |
| 2-3 | Low | Few failures | 1 in 100,000 |
| 4-5 | Moderate | Occasional failures | 1 in 10,000 |
| 6-7 | High | Repeated failures | 1 in 1,000 |
| 8-9 | Very High | Failures almost inevitable | 1 in 100 |
| 10 | Certain | Failure certain | > 1 in 10 |

**Severity Scale:**

<!-- table: type-enumeration -->
| Score | Rating | Description | Impact |
|-------|--------|-------------|--------|
| 1 | None | No effect | No impact |
| 2-3 | Minor | Slight inconvenience | Minor rework |
| 4-5 | Moderate | Customer dissatisfaction | Significant rework |
| 6-7 | Major | Serious impact | Process failure |
| 8-9 | Severe | Safety/regulatory concern | Critical failure |
| 10 | Catastrophic | Life-threatening or total failure | System shutdown |

**Detection Scale:**

<!-- table: type-enumeration -->
| Score | Rating | Description | Detection Method |
|-------|--------|-------------|------------------|
| 1 | Almost Certain | Controls will detect | Automated prevention |
| 2-3 | High | Good chance of detection | Multiple checkpoints |
| 4-5 | Moderate | May detect | Manual inspection |
| 6-7 | Low | Unlikely to detect | Limited controls |
| 8-9 | Very Low | Remote chance | Post-occurrence only |
| 10 | Undetectable | No known detection method | Customer discovers |

<!-- end: normative -->

### **4.3 Score Clamping**

<!-- begin: normative -->
<!-- rule: mandatory -->

**All FMEA scores MUST be clamped to [1, 10] range:**

```python
# Score clamping algorithm per RISK-001 §4.3
def clamp_score(value: int) -> int:
    return max(1, min(10, value))

# Applied to: frequency, severity, detection
frequency = clamp_score(raw_frequency)
severity = clamp_score(raw_severity)
detection = clamp_score(raw_detection)
```

**Rationale:**
- Scores of 0 would eliminate the component from RPN calculation
- Scores > 10 would distort the standardized scale
- Clamping ensures consistent RPN range [1, 1000]

<!-- end: normative -->

---

## **5. RISK REGISTRY ARCHITECTURE**

### **5.1 Universal Risk Registry Concept**

<!-- begin: normative -->

The Risk Registry is a **universal pattern** for managing any object that requires:
- Quantified assessment (likelihood × impact)
- Prioritization for treatment
- Documented acceptance or mitigation
- Periodic review and audit trail

**Risk-Like Objects:**

<!-- table: type-enumeration -->
| Object Type | Example | Registry Application |
|-------------|---------|---------------------|
| **Safety Risk** | Patient harm potential | Medical device FMEA |
| **Quality Risk** | Process defect | QMS non-conformance |
| **Security Risk** | Data breach vector | Threat assessment |
| **Operational Risk** | Vendor dependency | Business continuity |
| **Compliance Risk** | Regulatory gap | Audit finding |
| **Development Risk** | Technical debt | Sprint planning |

<!-- end: normative -->

### **5.2 Risk Scope Classification**

<!-- begin: normative -->
<!-- rule: mandatory -->

**All risks MUST be classified by scope:**

<!-- table: type-enumeration -->
| Scope | Code | Description | Examples |
|-------|------|-------------|----------|
| **INTERNAL** | `internal` | Organizational/internal risks | Staffing, process, training |
| **OPERATIONAL** | `operational` | External/operational risks | Supply chain, market, regulatory |

**Scope Separation Rationale:**
- Different approval workflows per scope
- Distinct reporting requirements
- Separate risk appetite thresholds
- Domain-specific mitigation strategies

<!-- end: normative -->

### **5.3 Risk Categories**

<!-- begin: normative -->

**Standard risk categories (extensible per tenant):**

<!-- table: type-enumeration -->
| Category | Description | Typical Severity |
|----------|-------------|------------------|
| **Security** | Data protection, access control | High-Critical |
| **Compliance** | Regulatory, audit, legal | Medium-Critical |
| **Operational** | Process, infrastructure | Medium-High |
| **Financial** | Cost, revenue, budget | Medium-High |
| **Quality** | Product, service defects | Low-High |
| **Strategic** | Market, competitive | Medium-High |
| **Reputational** | Brand, customer trust | Medium-Critical |

**Category Extension:**
Categories are registry-based per REG-001 patterns. Tenants MAY define custom categories while inheriting standard categories.

<!-- end: normative -->

### **5.4 Risk Entity Structure**

<!-- begin: normative -->

**Risk entities MUST include:**

<!-- table: metadata-fields -->
| Field | Type | Requirement | Description |
|-------|------|-------------|-------------|
| `id` | UUID | Mandatory | Unique identifier |
| `tenant_id` | UUID | Mandatory | Multi-tenant isolation (SEC-001 §5.2) |
| `title` | string | Mandatory | Brief risk description |
| `description` | text | Recommended | Detailed risk narrative |
| `scope` | enum | Mandatory | INTERNAL or OPERATIONAL |
| `category` | string | Mandatory | Risk category classification |
| `frequency` | int[1-10] | Mandatory | FMEA frequency score |
| `severity` | int[1-10] | Mandatory | FMEA severity score |
| `detection` | int[1-10] | Mandatory | FMEA detection score |
| `rpn` | int[1-1000] | Computed | Risk Priority Number |
| `status` | enum | Mandatory | Workflow state |
| `linked_control` | FK | Optional | Compliance control link |
| `linked_ctg_correlation_id` | UUID | Optional | CTG evidence link |
| `created_at` | datetime | Auto | Creation timestamp |
| `updated_at` | datetime | Auto | Last modification |

**Status Workflow:**

```
OPEN → MITIGATING → ACCEPTED
  │         │           │
  │         ↓           ↓
  │      RETIRED     CLOSED
  │         │
  ↓         ↓
CLOSED ← ← ←
```

<!-- end: normative -->

---

## **6. RISK PRIORITY NUMBER (RPN)**

### **6.1 RPN Calculation**

<!-- begin: normative -->
<!-- rule: mandatory -->

**RPN MUST be calculated as:**

```
RPN = Frequency × Severity × Detection

Where:
- Frequency ∈ [1, 10] (clamped)
- Severity ∈ [1, 10] (clamped)
- Detection ∈ [1, 10] (clamped)
- RPN ∈ [1, 1000]
```

**Calculation Properties:**
- **Deterministic**: Same inputs always produce same RPN
- **Automatic**: Recalculated on any score change
- **Immutable History**: Previous RPNs preserved in audit log

<!-- end: normative -->

### **6.2 RPN Thresholds**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk levels based on RPN thresholds:**

<!-- table: type-enumeration -->
| Risk Level | RPN Range | Required Action | Governance |
|------------|-----------|-----------------|------------|
| **CRITICAL** | ≥ 200 | Immediate mitigation | GOV-001 ESCALATE |
| **HIGH** | 100-199 | Priority mitigation | GOV-001 ESCALATE (optional) |
| **MEDIUM** | 50-99 | Planned mitigation | Standard workflow |
| **LOW** | 1-49 | Monitor/Accept | Risk owner discretion |

**Governance Integration:**
- CRITICAL risks (RPN ≥ 200) automatically trigger `governance.risk_alerted` event
- GOV-001 §7 escalation patterns route to appropriate approvers
- Only risks with status OPEN or MITIGATING trigger alerts

<!-- end: normative -->

### **6.3 RPN Interpretation Guidelines**

<!-- begin: informative -->

**Understanding RPN Composition:**

| RPN | F×S×D Example | Interpretation |
|-----|---------------|----------------|
| 1 | 1×1×1 | Ideal: rare, negligible, detectable |
| 100 | 10×10×1 | High F×S but easily detected |
| 100 | 5×5×4 | Balanced moderate risk |
| 200 | 10×10×2 | Critical: frequent + severe |
| 500 | 10×10×5 | Very high: limited detection |
| 1000 | 10×10×10 | Maximum: certain + catastrophic + undetectable |

**RPN Limitations:**
- RPN treats all components equally (some contexts weight severity higher)
- Same RPN can represent different risk profiles (10×10×1 vs 5×5×4)
- RPN is a prioritization tool, not absolute risk measure

<!-- end: informative -->

---

## **7. RISK TREATMENT PATTERNS**

### **7.1 Treatment Options**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Four standard risk treatment options per ISO 31000:**

<!-- table: type-enumeration -->
| Treatment | Code | Description | RPN Effect |
|-----------|------|-------------|------------|
| **Avoid** | `AVOID` | Eliminate the activity causing risk | Risk removed |
| **Reduce** | `REDUCE` | Mitigate frequency, severity, or detection | RPN decreases |
| **Transfer** | `TRANSFER` | Share risk with third party (insurance, outsource) | Severity/frequency shared |
| **Accept** | `ACCEPT` | Acknowledge and monitor without action | RPN unchanged |

**Treatment Selection Criteria:**
- Cost-benefit analysis of mitigation vs. risk impact
- Regulatory requirements (some risks cannot be accepted)
- Risk appetite defined at organizational level
- Residual risk acceptability after treatment

<!-- end: normative -->

### **7.2 Mitigation Entity Structure**

<!-- begin: normative -->

**Mitigations MUST include:**

<!-- table: metadata-fields -->
| Field | Type | Requirement | Description |
|-------|------|-------------|-------------|
| `id` | UUID | Mandatory | Unique identifier |
| `tenant_id` | UUID | Mandatory | Matches parent Risk |
| `risk_id` | FK | Mandatory | Associated risk |
| `action` | text | Mandatory | Mitigation description |
| `owner` | string | Mandatory | Responsible party |
| `due_date` | date | Recommended | Target completion |
| `effectiveness` | int[1-10] | Mandatory | Expected effectiveness |
| `status` | enum | Mandatory | PLANNED/IN_PROGRESS/DONE/FAILED |
| `created_at` | datetime | Auto | Creation timestamp |
| `updated_at` | datetime | Auto | Last modification |

**Mitigation Status Flow:**

```
PLANNED → IN_PROGRESS → DONE
              │           │
              ↓           ↓
           FAILED      (RPN re-evaluated)
```

<!-- end: normative -->

### **7.3 Mitigation Effectiveness**

<!-- begin: normative -->

**Effectiveness scoring guides detection adjustment:**

<!-- table: type-enumeration -->
| Effectiveness | Rating | Detection Adjustment |
|---------------|--------|---------------------|
| 1-3 | Low | -1 to detection score |
| 4-6 | Moderate | -2 to detection score |
| 7-10 | High | -3 to detection score |

**Post-Mitigation Workflow:**
1. Mitigation marked DONE
2. Effectiveness score recorded
3. Detection score adjusted (clamped to [1,10])
4. RPN recalculated
5. Risk re-evaluated against thresholds

**Failed Mitigation:**
- Detection score increased by +1
- RPN recalculated
- Risk re-evaluated for additional treatment

<!-- end: normative -->

---

## **8. RISK REVIEW WORKFLOW**

### **8.1 Review Requirements**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk reviews MUST be conducted:**

<!-- table: type-enumeration -->
| Risk Level | Review Frequency | Approver Level |
|------------|------------------|----------------|
| **CRITICAL** | Monthly minimum | Director/Executive |
| **HIGH** | Quarterly minimum | Manager |
| **MEDIUM** | Semi-annually | Risk Owner |
| **LOW** | Annually | Risk Owner |

**Review Triggers (ad-hoc):**
- Material change in risk environment
- Incident or near-miss related to risk
- Regulatory or audit finding
- Mitigation completion

<!-- end: normative -->

### **8.2 Review Entity Structure**

<!-- begin: normative -->

**Risk reviews create immutable audit records:**

<!-- table: metadata-fields -->
| Field | Type | Requirement | Description |
|-------|------|-------------|-------------|
| `id` | UUID | Mandatory | Unique identifier |
| `tenant_id` | UUID | Mandatory | Matches parent Risk |
| `risk_id` | FK | Mandatory | Reviewed risk |
| `reviewer` | string | Mandatory | Reviewer identity |
| `notes` | text | Mandatory | Review findings |
| `approved` | boolean | Mandatory | Approval status |
| `reviewed_at` | datetime | Auto | Immutable timestamp |

**Immutability Requirement:**
- Reviews are **append-only** (no update or delete)
- Satisfies 21 CFR Part 11, ISO 27001 A.12.4.2
- Complete audit trail preserved

<!-- end: normative -->

### **8.3 Approval Workflow**

<!-- begin: normative -->

**Risk acceptance requires documented approval:**

```python
# Approval requirements per RISK-001 §8.3
APPROVAL_REQUIREMENTS = {
    'CRITICAL': {
        'approvers': ['director', 'risk_committee'],
        'documentation': ['risk_assessment', 'mitigation_plan', 'residual_analysis'],
        'review_period': 30,  # days
    },
    'HIGH': {
        'approvers': ['manager'],
        'documentation': ['risk_assessment', 'mitigation_plan'],
        'review_period': 90,
    },
    'MEDIUM': {
        'approvers': ['risk_owner'],
        'documentation': ['risk_assessment'],
        'review_period': 180,
    },
    'LOW': {
        'approvers': ['risk_owner'],
        'documentation': [],
        'review_period': 365,
    },
}
```

**GOV-001 Integration:**
- ESCALATE judgment triggers approval workflow
- Binder signatures per GOV-001 §9
- Domain-scoped governance per GOV-001 §10

<!-- end: normative -->

---

## **9. EVIDENCE INTEGRATION**

### **9.1 CTG Integration**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk assessments MUST create evidence in the Causal Trace Graph:**

**CTG Node Types:**
- `evidence` - Risk assessment record
- `judgment` - Risk acceptance decision

**Required Fields:**
- `linked_ctg_correlation_id` - Links risk to causal chain
- Enables lineage queries: "What caused this risk to be identified?"
- Supports impact analysis: "What decisions were affected by this risk?"

**Evidence Flow:**
```
Risk Created → CTG Evidence Node
    ↓
Mitigation Added → CTG Edge (material)
    ↓
Review Completed → CTG Evidence Node
    ↓
Risk Accepted → CTG Judgment Node
```

<!-- end: normative -->

### **9.2 Compliance Integration**

<!-- begin: normative -->

**Risks MAY be linked to compliance controls:**

**EvidenceLink Creation:**
- Triggered when `linked_control` is set
- Evidence type: "CTG" if correlation_id present, else "Audit"
- Evidence reference: `"risk:{risk_id}"`
- Status: COLLECTED

**Metadata Captured:**
- risk_id, title, rpn, scope, status
- auto_linked flag for traceability
- last_verified_at timestamp

**Compliance Mapping:**
- ISO 27001 A.6.1.2 → Risk assessment records
- SOC 2 CC3.1 → Risk identification evidence
- SOC 2 CC3.2 → Mitigation documentation

<!-- end: normative -->

### **9.3 Audit Trail Requirements**

<!-- begin: normative -->

**Per AUD-001, all risk operations generate audit events:**

<!-- table: type-enumeration -->
| Event | Trigger | Payload |
|-------|---------|---------|
| `risk.created` | Risk record created | Full risk data |
| `risk.updated` | Risk record modified | Changed fields |
| `risk.rpn.recalculated` | RPN recalculation | Old/new RPN |
| `risk.high_rpn_detected` | RPN ≥ 200 | Risk details, alert |
| `risk.mitigation.completed` | Mitigation DONE | Effectiveness score |
| `risk.mitigation.failed` | Mitigation FAILED | Failure details |
| `risk.accepted` | Risk accepted | Approver, rationale |
| `risk.retired` | Risk retired | Retirement reason |
| `risk.closed` | Risk closed | Final status |

<!-- end: normative -->

---

## **10. INTERNAL RISK MANAGEMENT**

### **10.1 Synara Internal Risk Register**

<!-- begin: normative -->

**Synara uses the Risk Registry for internal organizational risk management:**

**Internal Risk Categories:**
- **Technology** - Infrastructure, technical debt, vendor dependencies
- **Operations** - Process failures, capacity, business continuity
- **People** - Staffing, training, key person dependencies
- **Compliance** - Regulatory gaps, certification maintenance
- **Financial** - Budget, cash flow, pricing

**Scope:** All internal risks use `scope = INTERNAL`

<!-- end: normative -->

### **10.2 Internal Risk Governance**

<!-- begin: normative -->

**Internal risk management follows organizational hierarchy:**

<!-- table: type-enumeration -->
| Risk Level | Escalation Path | Decision Authority |
|------------|-----------------|-------------------|
| **CRITICAL** | Executive Team | CEO/Board |
| **HIGH** | Department Head | VP/Director |
| **MEDIUM** | Team Lead | Manager |
| **LOW** | Individual | Risk Owner |

**Review Cadence:**
- Executive risk review: Monthly
- Department risk review: Quarterly
- Team risk review: Sprint retrospective

<!-- end: normative -->

### **10.3 Risk Appetite Statement**

<!-- begin: informative -->

**Synara's organizational risk appetite:**

> Synara accepts moderate operational risks in pursuit of product innovation while maintaining zero tolerance for security risks affecting customer data or compliance risks affecting regulatory standing.

**Risk Appetite by Category:**
- **Security**: Low appetite (CRITICAL/HIGH requires immediate action)
- **Compliance**: Low appetite (regulatory risks prioritized)
- **Operational**: Moderate appetite (business continuity focus)
- **Financial**: Moderate appetite (ROI-driven decisions)
- **Strategic**: Higher appetite (innovation tolerance)

<!-- end: informative -->

---

## **11. EVENT TAXONOMY**

### **11.1 Risk Events**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk events follow EVT-001 naming conventions:**

<!-- table: type-enumeration -->
| Event Name | Trigger | Payload Fields |
|------------|---------|----------------|
| `risk.created` | Risk record created | risk_id, tenant_id, title, rpn, scope |
| `risk.updated` | Risk record modified | risk_id, changed_fields, old_values |
| `risk.rpn.recalculate_requested` | Score change detected | risk_id, trigger_field |
| `risk.rpn.recalculated` | RPN computation complete | risk_id, old_rpn, new_rpn |
| `risk.high_rpn_detected` | RPN ≥ 200 | risk_id, rpn, risk_level |
| `risk.mitigation.created` | Mitigation added | mitigation_id, risk_id, action |
| `risk.mitigation.completed` | Mitigation status → DONE | mitigation_id, effectiveness |
| `risk.mitigation.failed` | Mitigation status → FAILED | mitigation_id, failure_reason |
| `risk.accepted` | Risk formally accepted | risk_id, approver, rationale |
| `risk.retired` | Risk retired | risk_id, retirement_reason |
| `risk.closed` | Risk closed | risk_id, final_rpn, final_status |
| `risk.review.created` | Review record added | review_id, risk_id, reviewer |
| `governance.risk_alerted` | High-RPN governance trigger | risk_id, rpn, escalation_path |

<!-- end: normative -->

---

## **12. ANTI-PATTERNS**

### **12.1 Undefined Scores**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **FORBIDDEN: Using scores outside [1,10] range**

```python
# WRONG - Score out of range
risk.frequency = 0  # Eliminates frequency from RPN
risk.severity = 15  # Distorts scale
```

✅ **CORRECT: Clamp all scores**

```python
# RIGHT - Scores clamped to valid range
risk.frequency = max(1, min(10, raw_frequency))
risk.severity = max(1, min(10, raw_severity))
```

<!-- end: normative -->

### **12.2 Missing RPN Recalculation**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **FORBIDDEN: Modifying scores without RPN recalculation**

```python
# WRONG - RPN stale after score change
risk.severity = 8
risk.save()  # RPN not updated!
```

✅ **CORRECT: Automatic RPN recalculation**

```python
# RIGHT - RPN recalculated in save()
risk.severity = 8
risk.calculate_rpn()  # Called automatically
risk.save()
```

<!-- end: normative -->

### **12.3 Accepting Critical Risks Without Approval**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **FORBIDDEN: Accepting CRITICAL risks without documented approval**

```python
# WRONG - No approval workflow
risk.status = 'ACCEPTED'  # RPN = 250 (CRITICAL)
risk.save()
```

✅ **CORRECT: Route through governance**

```python
# RIGHT - Governance escalation
if risk.rpn >= 200:
    Cortex.publish('governance.risk_alerted', {
        'risk_id': risk.id,
        'rpn': risk.rpn,
        'escalation_path': ['director', 'risk_committee']
    })
```

<!-- end: normative -->

### **12.4 Mutable Review Records**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **FORBIDDEN: Modifying or deleting review records**

```python
# WRONG - Violates audit integrity
review.notes = "Changed my mind"
review.save()

review.delete()  # Audit trail destroyed
```

✅ **CORRECT: Append-only reviews**

```python
# RIGHT - Create new review for updates
RiskReview.objects.create(
    risk=risk,
    reviewer=user.email,
    notes="Updated assessment based on new information",
    approved=True
)
```

<!-- end: normative -->

---

## **13. ACCEPTANCE CRITERIA**

### **13.1 Implementation Completeness**

<!-- begin: normative -->

RISK-001 compliance is **complete** when:

<!-- table: acceptance-criteria -->
| Criterion | Metric | Validation Method |
|-----------|--------|-------------------|
| **FMEA Scores** | All scores [1,10] clamped | Model validation test |
| **RPN Calculation** | F×S×D computed on save | Unit test |
| **RPN Thresholds** | CRITICAL/HIGH/MEDIUM/LOW classified | Threshold test |
| **Risk Registry** | Risk, Mitigation, Review models operational | Feature test |
| **Event Emission** | All risk.* events emitted | Signal test |
| **CTG Integration** | linked_ctg_correlation_id functional | Integration test |
| **Compliance Link** | EvidenceLink created for linked_control | Integration test |
| **Governance Escalation** | RPN ≥ 200 triggers escalation | GOV-001 integration test |
| **Append-Only Reviews** | RiskReview no update/delete | Permission test |
| **Tenant Isolation** | All queries filtered by tenant_id | Security test |

<!-- end: normative -->

### **13.2 Quality Gates**

<!-- begin: normative -->

<!-- table: acceptance-criteria -->
| Gate | Requirement | Evidence |
|------|-------------|----------|
| **Score Validation** | 100% scores within [1,10] | Validator tests |
| **RPN Accuracy** | 100% RPN = F×S×D | Calculation tests |
| **Event Coverage** | All state changes emit events | Signal tests |
| **Audit Trail** | 100% reviews immutable | Permission tests |
| **Governance Integration** | CRITICAL risks escalated | Integration tests |

<!-- end: normative -->

---

## **14. COMPLIANCE MAPPING**

### **14.1 ISO 14971:2019**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Clause | Requirement | RISK-001 Implementation |
|--------|-------------|-------------------------|
| §4.1 | Risk management process | §4 FMEA Methodology |
| §5.2 | Hazard identification | §5.1 Risk Registry |
| §5.4 | Risk estimation | §6.1 RPN Calculation |
| §6 | Risk evaluation | §6.2 RPN Thresholds |
| §7 | Risk control | §7 Treatment Patterns |
| §7.4 | Residual risk evaluation | §7.3 Mitigation Effectiveness |
| §8 | Overall residual risk | §8.3 Approval Workflow |

<!-- end: normative -->

### **14.2 ISO 31000:2018**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Clause | Requirement | RISK-001 Implementation |
|--------|-------------|-------------------------|
| §5.4.2 | Risk identification | §5 Risk Registry |
| §5.4.3 | Risk analysis | §4 FMEA Methodology |
| §5.4.4 | Risk evaluation | §6 RPN Thresholds |
| §5.5 | Risk treatment | §7 Treatment Patterns |
| §5.6 | Monitoring and review | §8 Review Workflow |

<!-- end: normative -->

### **14.3 SOC 2 (2023 TSC)**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Criteria | Requirement | RISK-001 Implementation |
|----------|-------------|-------------------------|
| CC3.1 | Risk assessment | §4 FMEA, §5 Registry |
| CC3.2 | Risk mitigation | §7 Treatment Patterns |
| CC3.3 | Risk acceptance | §8.3 Approval Workflow |

<!-- end: normative -->

---

## **15. FUTURE EXTENSIONS**

### **15.1 Risk Scoring Models**

<!-- begin: informative -->

**Alternative scoring approaches for future consideration:**
- **Weighted RPN**: `W_RPN = w₁×F + w₂×S + w₃×D` (severity-weighted)
- **Action Priority (AP)**: Separate threshold tables per component
- **Risk Matrix**: 5×5 likelihood×impact grid with color zones
- **Monte Carlo**: Probabilistic risk modeling for complex scenarios

<!-- end: informative -->

### **15.2 Machine Learning Integration**

<!-- begin: informative -->

**Potential ML enhancements:**
- Risk prediction based on historical patterns
- Anomaly detection for emerging risks
- Automated score recommendations
- Mitigation effectiveness prediction

<!-- end: informative -->

---

## **END OF RISK-001**

**Document Status:** APPROVED
**Next Review Date:** 2026-05-27

**Related Standards:**
- RISK-002 ≥ 1.0 (Risk Implementation - Models, Primitives, Reflexes, Events)
- GOV-001 ≥ 1.1 (Governance Patterns - Risk Escalation)
- AUD-001 ≥ 1.1 (Audit Logging - Risk Decision Trail)
- CTG-001 ≥ 2.0 (Causal Trace Graph - Evidence Lineage)
- SEC-001 ≥ 2.0 (Security Architecture - Security Risks)
- CGS-1001 ≥ 2025-RC3 (Cognitive Governance - Risk-Based Decisions)

⟡ S Y N A R A / risk as quantified uncertainty
