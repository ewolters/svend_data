Document: CGS-1001:2025 | Clause 02 | Status: Draft | Author: Synara Standards Lab

---

# Clause 02 — Normative References

## 2.1 Purpose

This clause identifies normative documents referenced within CGS-1001:2025. Dated references apply to cited editions only; undated references apply to latest editions. CGS-1001 functions as a bridging standard, translating compliance obligations into executable governance primitives with automated evidence collection.

## 2.2 Control Requirement

**CR-02.2.1** Organizations implementing CGS shall maintain current copies of normative references applicable to their operational context and regulatory obligations.

**CR-02.2.2** Where conflicts arise between CGS-1001 requirements and sector-specific regulations (e.g., HIPAA, PCI DSS, FedRAMP), the more stringent requirement shall prevail. Variance justifications shall be documented in governance rule definitions.

**CR-02.2.3** Updates to normative references shall trigger a compliance gap analysis within 90 days of publication. Identified gaps shall be remediated according to organizational risk acceptance criteria.

## 2.3 Implementation Guidance

### 2.3.1 Primary Normative References

#### ISO/IEC 27001:2022
**Information security, cybersecurity and privacy protection — Information security management systems — Requirements**

Provides governance rule categorization foundation. CGS automates Annex A controls (A.12.4.1 event logging, A.8.2.1 data classification) through event-driven reflexes. GovernanceRule judgments map to control objectives; EventTrace provides evidence.

#### SOC 2 (2023 Trust Service Criteria)
**System and Organization Controls — Trust Services Criteria**

Supplies operational benchmarks for monitoring (CC7.2), access controls (CC6.1), and change management (CC8.1). LimbicTelemetry captures execution metrics; ConfidenceSnapshot tracks control effectiveness.

#### GDPR (EU 2016/679)
**General Data Protection Regulation**

Establishes data subject rights. CGS enforces via `data_origin` classification, synthetic data exclusions (Article 4(1)), and retention policies (Article 5(1)(e)). Dream State excludes personal data via `data_origin="simulated"`.

#### NIST SP 800-53 Rev. 5
**Security and Privacy Controls for Information Systems and Organizations**

Provides control baselines for federal systems. CGS implements AU (Audit), AC (Access Control), SI (System Integrity) families. RootCauseAnalysis supports AU-6 automated audit analysis.

### 2.3.2 Informative References

Supplementary (non-mandatory): ISO/IEC 27017:2015 (cloud security), ISO/IEC 27701:2019 (privacy management), NIST AI RMF 1.0 (AI governance), OWASP SAMM v2.1 (secure development).

### 2.3.3 Framework Bridging Strategy

CGS-1001 bridges compliance to executable controls via control decomposition (atomic primitives), evidence automation (EventTrace/GovernanceEventLog), risk-based execution (confidence thresholds), temporal compliance (TemporalReflex), and causal accountability (CausalTraceGraph).

## 2.4 Evidence Artifacts

| Artifact ID | Description | Retention Period |
|-------------|-------------|------------------|
| **NRM-01** | Current inventory of applicable normative references | Duration of CGS operation |
| **NRM-02** | Compliance gap analysis reports (post-update) | 7 years |
| **NRM-03** | Variance justification register | 7 years |
| **NRM-04** | Framework mapping matrix (CGS ↔ ISO/SOC2/GDPR/NIST) | Current + 2 prior versions |

## 2.5 Cross-References

### 2.5.1 ISO/IEC 27001:2022 Mapping

| CGS Requirement | ISO 27001 Control |
|-----------------|-------------------|
| CR-02.2.1 (Maintain normative references) | 4.1 Understanding the organization and its context |
| CR-02.2.2 (Conflict resolution) | 4.2 Understanding needs of interested parties |
| CR-02.2.3 (Gap analysis) | 9.3 Management review |

### 2.5.2 SOC 2 TSC Mapping

| CGS Requirement | Trust Service Criteria |
|-----------------|------------------------|
| CR-02.2.1 (Normative references) | CC1.2 Commitment to integrity and ethical values |
| CR-02.2.3 (Gap analysis) | CC5.2 Risk assessment process |

### 2.5.3 GDPR Articles

| CGS Requirement | GDPR Article |
|-----------------|--------------|
| CR-02.2.2 (Stringent requirement) | Article 5(1)(a) Lawfulness, fairness, and transparency |
| Framework bridging (synthetic data) | Article 4(1) Personal data definition exclusion |

### 2.5.4 NIST SP 800-53 Rev. 5 Mapping

| CGS Requirement | NIST Control |
|-----------------|--------------|
| CR-02.2.3 (Gap analysis) | CA-2 Control assessments |
| Framework bridging (causal accountability) | AU-6 Audit review, analysis, and reporting |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2025-10-27 | Synara Standards Lab | Initial draft — normative references and framework bridging established |

