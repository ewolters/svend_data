⟡ ISMS-SCP-001: SCOPE & BOUNDARIES OF THE INFORMATION SECURITY MANAGEMENT SYSTEM

**Document Classification:** Internal - Security
**Version:** 1.0
**Status:** Active
**Date:** 2025-11-15
**Owner:** Chief Information Security Officer (CISO)
**Approver:** Chief Executive Officer (CEO)
**Review Cycle:** Annual
**Next Review:** 2026-11-15

**Compliance Framework:**
- ISO/IEC 27001:2022 Clause 4.3 (Determining the scope of the ISMS)
- ISO/IEC 27001:2022 Clause 4.1 (Understanding the organization and its context)
- ISO/IEC 27001:2022 Clause 4.2 (Understanding the needs and expectations of interested parties)

**Governing Standards:**
- SEC-001 (Cognitive Security Architecture Standard)
- CGS-1001 (Cognitive Governance Systems Standard)
- SBL-001 (Synara Biological Layering Standard)
- SST-001 (Synara Systems Thinking Standard)

---

## 1. EXECUTIVE SUMMARY

This document defines the scope and boundaries of Synara's Information Security Management System (ISMS) in accordance with ISO/IEC 27001:2022 Clause 4.3.

**Synara Platform Overview:**

Synara is a **cognitive event-driven automation platform** implementing biological architecture principles for distributed systems governance. The platform processes events through a 10-layer cognitive pipeline (SBL-001) with **governance-before-autonomy** security enforcement (SEC-001 §2.3).

**Key Architectural Principle:**

> Security is not something we add to Synara.  
> Security IS how Synara thinks.

Every event entering Synara evaluates against Security Governance Rules at Layer 2 (Prefrontal Cortex) **before execution**. This creates **preventive security** where threats are blocked before they can cause harm, not merely detected after execution.

**ISMS Scope Statement:**

This ISMS covers all Synara production systems, data processing activities, and organizational functions supporting the cognitive event-driven platform, including:
- Event processing infrastructure (Cortex, Governance, Limbic, Codex)
- Multi-tenant data isolation and access controls
- Automated compliance evidence generation
- Federation mesh communications
- Worker Transition Trust disbursement operations

The ISMS applies to all data classifications (Public, Internal, Confidential, Restricted) and all personnel with access to production systems.

---

## 2. SCOPE DEFINITION (ISO 27001:2022 CLAUSE 4.3)

### 2.1 Organizational Scope

**Legal Entity:**
- **Synara Corporation** (Delaware C-Corp)
- **Headquarters:** United States
- **Operational Locations:** Remote-first (distributed workforce)

**Business Functions Covered:**

| Function | Scope Status | Rationale |
|----------|--------------|-----------|
| Cognitive Platform Operations | ✅ IN SCOPE | Core business - event processing, governance evaluation, reflex execution |
| Software Development | ✅ IN SCOPE | Develops and maintains platform code, security controls embedded in architecture |
| Customer Support | ✅ IN SCOPE | Accesses production systems to diagnose tenant issues |
| Compliance & Audit | ✅ IN SCOPE | Manages evidence generation, policy enforcement via Governance Layer |
| Finance & Accounting | ✅ IN SCOPE | Processes Worker Transition Trust disbursements (sensitive financial data) |
| Human Resources | ⚠️ PARTIAL SCOPE | Personnel security vetting IN SCOPE; HR systems (payroll, benefits) OUT OF SCOPE |
| Marketing & Sales | ❌ OUT OF SCOPE | No access to production systems or sensitive data |
| Facilities Management | ❌ OUT OF SCOPE | Physical security managed separately (not applicable to cloud-native platform) |

**Organizational Boundaries:**

- **Employees:** All full-time, part-time, and contractor personnel with production access
- **Customers (Tenants):** Multi-tenant SaaS customers whose data is processed by Synara
- **Third-Party Integrations:** External systems interfacing with Synara via APIs (e.g., Sherwin Williams order processing)
- **AWS Infrastructure:** Cloud infrastructure provider (shared responsibility model - see §2.6)

### 2.2 Geographical Scope

**Primary Regions:**

| Region | AWS Region Code | Data Residency | Scope Status |
|--------|-----------------|----------------|--------------|
| United States (East) | us-east-1 (Virginia) | Production primary | ✅ IN SCOPE |
| United States (West) | us-west-2 (Oregon) | Disaster recovery | ✅ IN SCOPE |
| Europe (Frankfurt) | eu-central-1 | GDPR-compliant tenant data | ✅ IN SCOPE (planned Q2 2026) |

**Geographical Boundaries:**

- **Data Processing:** United States (primary), with GDPR-compliant EU expansion planned
- **Workforce Location:** Remote-first (employees may work from any location with secure internet)
- **Regulatory Jurisdiction:** United States federal and state laws, GDPR for EU customer data

**Cross-Border Data Transfers:**

- NOT CURRENTLY APPLICABLE (all production systems in US regions)
- FUTURE: EU region deployment will use AWS data residency controls (no cross-border transfer)

### 2.3 Technical Scope: Synara Cognitive Architecture

**System Architecture Overview:**

Synara implements a **biological cognitive architecture** (SBL-001) where security is embedded as first-class governance functions (SEC-001), not bolt-on controls.

#### 2.3.1 Core Cognitive Systems (IN SCOPE)

**1. Cortex (Event Orchestration Layer)**
- **Function:** Thin orchestrator coordinating 10-layer cognitive pipeline
- **Security Role:** Enforces event flow through Governance Layer (Layer 2) before execution
- **Technology:** Django REST Framework, Python 3.11+
- **Data Classification:** Processes ALL classifications (Public → Restricted)
- **Compliance Mapping:** SEC-001 §2.2, CGS-1001 Tier 3

**2. Governance Layer (Security Policy Enforcement)**
- **Function:** Evaluates Security Governance Rules BEFORE event execution (preflight evaluation)
- **Security Role:** PRIMARY SECURITY ENFORCEMENT POINT - blocks threats before execution
- **Technology:** GovernanceRule model (Django ORM), JSONLogic condition evaluation
- **Data Classification:** Processes security metadata (Confidential)
- **Compliance Mapping:** SEC-001 §2.2, §3.1; CGS-1001 Tier 2 (CR-04.2.2)
- **Key Principle:** **Governance-before-autonomy** - no execution without security clearance

**3. Limbic System (Reflexive Execution Layer)**
- **Function:** Executes LimbicPrimitives (pure functions) based on reflex pattern matching
- **Security Role:** Sandboxed primitive execution AFTER governance approval
- **Technology:** Celery distributed task queue, Redis message broker
- **Data Classification:** Executes actions on Confidential and Restricted data
- **Compliance Mapping:** SEC-001 §4.3, CGS-1001 Tier 4

**4. Continuous Trust Graph (CTG - Audit & Lineage)**
- **Function:** Immutable causal trace graph linking events via correlation IDs
- **Security Role:** Forensic audit trail, non-repudiation, incident investigation
- **Technology:** EventTrace model (append-only), correlation_id propagation
- **Data Classification:** Audit metadata (Confidential)
- **Retention:** 7 years minimum (SEC-001 §5.1, ISO 27001 A.12.4)
- **Compliance Mapping:** SEC-001 §5.1, CGS-1001 Tier 1

**5. Codex (Evidence & Compliance Layer)**
- **Function:** Automated evidence export API for auditors and compliance frameworks
- **Security Role:** Provides immutable audit evidence without direct database access
- **Technology:** RESTful API with JWT authentication, evidence classification engine
- **Data Classification:** Exports classified evidence packages (Confidential)
- **Compliance Mapping:** SEC-001 §5.4, CGS-1001 Tier 7 (CR-06.2.8)

**6. Mesh (Federation & Distribution Layer)**
- **Function:** Distributed Synara instances sharing governance patterns and threat intelligence
- **Security Role:** Collective security learning, threat pattern propagation
- **Technology:** mTLS encrypted mesh, trust scoring algorithms
- **Data Classification:** Shares anonymized threat patterns (Internal)
- **Compliance Mapping:** SEC-001 §6.1, CGS-1001 Tier 6

#### 2.3.2 Supporting Cognitive Systems (IN SCOPE)

**7. Dream State (Security Testing Simulation)**
- **Function:** Nightly simulation environment for testing security rules before production deployment
- **Security Role:** Validates security governance rules against synthetic attack scenarios
- **Technology:** Isolated Django environment, synthetic data generation
- **Data Classification:** Synthetic data only (Public) - NEVER production data
- **Compliance Mapping:** SEC-001 §7.1, CGS-1001 Tier 8

**8. Binder (Electronic Signature & Change Control)**
- **Function:** Cryptographic signatures for security policy approvals and governance rule changes
- **Security Role:** Non-repudiation for security policy modifications
- **Technology:** RSA 2048-bit signatures, PKI certificate management
- **Data Classification:** Approval metadata (Confidential)
- **Compliance Mapping:** SEC-001 §5.2, CGS-1001 CR-05.2.4

**9. TemporalReflex (Scheduled Compliance Automation)**
- **Function:** Scheduled security scans, compliance checks, evidence generation
- **Security Role:** Continuous compliance monitoring (daily/weekly/monthly/quarterly cycles)
- **Technology:** Celery Beat scheduler, compliance rule definitions
- **Data Classification:** Compliance metadata (Confidential)
- **Compliance Mapping:** SEC-001 §5.3, CGS-1001 Tier 11

**10. Reflex LLM (Threat Intelligence Summarization)**
- **Function:** Natural language summaries of security events for human analysts
- **Security Role:** Translates technical security alerts into actionable intelligence
- **Technology:** Claude API integration (Anthropic), prompt engineering
- **Data Classification:** Processes sanitized security metadata (Internal)
- **Compliance Mapping:** SEC-001 §8.2, CGS-1001 Tier 10

#### 2.3.3 Infrastructure Systems (IN SCOPE)

**11. Database Layer**
- **Technology:** PostgreSQL 15+ (AWS RDS Multi-AZ)
- **Security Controls:** Encryption at rest (AES-256), encrypted backups, network isolation
- **Data Classification:** Stores Restricted data (multi-tenant isolation enforced)
- **Compliance Mapping:** SEC-001 §4.1

**12. Message Queue**
- **Technology:** Redis 7+ (AWS ElastiCache)
- **Security Controls:** TLS 1.3 in transit, AUTH password protection, VPC isolation
- **Data Classification:** Transient event data (Confidential)
- **Compliance Mapping:** SEC-001 §4.2

**13. Object Storage**
- **Technology:** AWS S3 (with versioning, lifecycle policies)
- **Security Controls:** Bucket encryption (SSE-S3), bucket policies, IAM access control
- **Data Classification:** Stores evidence packages (Confidential), logs (Internal)
- **Compliance Mapping:** SEC-001 §5.4

**14. Identity & Access Management**
- **Technology:** JWT token-based authentication, RBAC authorization model
- **Security Controls:** MFA required for privileged accounts, session timeout enforcement
- **Data Classification:** User credentials (Restricted)
- **Compliance Mapping:** SEC-001 §3.1

**15. Secrets Management**
- **Technology:** AWS Secrets Manager with KMS envelope encryption
- **Security Controls:** Automatic rotation (monthly), audit logging, least privilege access
- **Data Classification:** API keys, database credentials (Restricted)
- **Compliance Mapping:** SEC-001 §4.4

#### 2.3.4 Systems Explicitly OUT OF SCOPE

The following systems are NOT covered by this ISMS:

| System | Rationale for Exclusion |
|--------|-------------------------|
| Employee Workstations | Endpoint security managed via separate MDM policy (not production infrastructure) |
| Internal Wikis / Documentation | Confluence/Notion instances contain non-production data only |
| HR Management Systems | Payroll/benefits managed by third-party providers (BambooHR, Gusto) |
| Marketing Platforms | HubSpot, Google Analytics contain non-sensitive marketing data only |
| Development Environments | Non-production environments with synthetic data (separate security controls) |
| CI/CD Pipelines | GitHub Actions with separate security baseline (code signing, SAST/DAST) |
| Physical Offices | Cloud-native company, no physical data centers or offices |

### 2.4 Logical Boundaries & Multi-Tenant Isolation

**Multi-Tenant Architecture (CRITICAL SECURITY BOUNDARY):**

Synara operates as a **multi-tenant SaaS platform** where multiple customers (tenants) share the same infrastructure while maintaining strict data isolation.

**Tenant Isolation Mechanisms (SEC-001 §4.5):**

```
┌─────────────────────────────────────────────────────────────┐
│                     TENANT ISOLATION                         │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  TENANT A    │  │  TENANT B    │  │  TENANT C    │     │
│  │(Manufacturing)│  │  (Healthcare)│  │  (Logistics) │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │             │
│         └──────────────────┴──────────────────┘             │
│                            ↓                                │
│         ┌─────────────────────────────────────┐            │
│         │   LAYER 1: HYPOTHALAMUS             │            │
│         │   - Extract tenant_id from context  │            │
│         │   - Assign to PipelinePacket        │            │
│         └──────────────┬──────────────────────┘            │
│                        ↓                                    │
│         ┌─────────────────────────────────────┐            │
│         │   LAYER 2: GOVERNANCE               │            │
│         │   - Filter rules by tenant_id       │            │
│         │   - Enforce tenant-scoped policies  │            │
│         └──────────────┬──────────────────────┘            │
│                        ↓                                    │
│         ┌─────────────────────────────────────┐            │
│         │   LAYERS 3-10: PROTECTED EXECUTION  │            │
│         │   - ALL queries filtered by tenant  │            │
│         │   - Database row-level security     │            │
│         │   - CTG lineage isolated per tenant │            │
│         └─────────────────────────────────────┘            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Isolation Controls:**

| Layer | Isolation Mechanism | Verification Method |
|-------|---------------------|---------------------|
| **Database** | `tenant_id` column on ALL tables, enforced at ORM level | Automated tests verify cross-tenant query impossibility |
| **API** | JWT token contains `tenant_id` claim, validated on every request | Rate limiting per tenant, abuse detection |
| **Event Processing** | `tenant_id` embedded in PipelinePacket (immutable) | CTG audit trail shows tenant isolation |
| **Governance Rules** | Rules scoped by `organizational_domain` (tenant-specific) | Shadow testing validates tenant-specific rule evaluation |
| **Evidence Export** | Codex API filters evidence by authenticated tenant | Auditor access restricted to single tenant scope |

**Tenant Boundary Definition:**

- **Tenant = Organizational Domain** in CGS-1001 nomenclature
- Each tenant receives dedicated `organizational_domain` UUID
- Cross-tenant data leakage is **IMPOSSIBLE** by architectural design (not configuration)
- Verification: 100% test coverage on multi-tenant isolation (SEC-001 §9.2)

### 2.5 Data Classification Boundaries

Synara processes data across four classification levels, each with distinct security controls:

| Classification | Definition | Examples | Security Controls | Retention |
|----------------|------------|----------|-------------------|-----------|
| **PUBLIC** | Information intended for public disclosure | Marketing materials, public API docs | None (publicly accessible) | N/A |
| **INTERNAL** | Information for Synara employees only | Engineering documentation, internal memos | Authentication required | 3 years |
| **CONFIDENTIAL** | Sensitive business or customer information | Customer data, governance rules, audit logs | Encryption at rest + transit, access logging, MFA | 7 years |
| **RESTRICTED** | Highly sensitive data requiring strict controls | Credentials, PII, financial records, Worker Transition Trust disbursements | Encryption + KMS, secrets management, dual authorization, audit trail | 7 years |

**Data Flows by Classification:**

```
PUBLIC DATA:
  → No security controls required
  → Served via CDN (CloudFront)
  → No audit logging

INTERNAL DATA:
  → Authentication required (JWT)
  → TLS 1.3 in transit
  → Basic audit logging

CONFIDENTIAL DATA:
  → Authentication + authorization (RBAC)
  → Encryption at rest (AES-256) + transit (TLS 1.3)
  → Comprehensive audit logging (EventTrace)
  → Tenant isolation enforced

RESTRICTED DATA:
  → MFA required for access
  → Encryption at rest (KMS envelope encryption) + transit (TLS 1.3)
  → Immutable audit trail (CTG)
  → Dual authorization for modifications
  → Secrets Manager with automatic rotation
```

**Data Classification in Cognitive Architecture:**

- **Layer 1 (Hypothalamus):** Classifies incoming events by data sensitivity
- **Layer 2 (Governance):** Enforces classification-based security policies
- **Layer 9 (Memory):** Tags audit records with data classification for retention policies
- **Codex API:** Exports evidence filtered by classification and auditor authorization

### 2.6 Shared Responsibility with AWS

Synara operates on AWS infrastructure under a **shared responsibility model**:

**AWS Responsibilities (OUT OF SCOPE for Synara ISMS):**

| Layer | AWS Responsibility | Verification |
|-------|-------------------|--------------|
| **Physical Security** | Data center physical security, fire suppression, power | AWS SOC 2 Type II report |
| **Hypervisor** | Virtualization infrastructure security | AWS ISO 27001 certification |
| **Network Infrastructure** | DDoS protection (AWS Shield), network segmentation | AWS compliance reports |
| **Hardware Lifecycle** | Server decommissioning, disk destruction | AWS data destruction policies |

**Synara Responsibilities (IN SCOPE for Synara ISMS):**

| Layer | Synara Responsibility | Implementation |
|-------|-----------------------|----------------|
| **Application Security** | Secure code, vulnerability management, security testing | SEC-001 §7 (Dream State testing), SAST/DAST in CI/CD |
| **Data Encryption** | Encryption at rest and in transit configuration | AES-256 (S3, RDS), TLS 1.3 (ALB, API Gateway) |
| **Identity & Access Management** | User authentication, authorization, role management | JWT authentication, RBAC (SEC-001 §3.1) |
| **Data Classification** | Classifying data sensitivity levels, applying controls | Data classification policy (§2.5) |
| **Audit Logging** | Application-level event logging, security monitoring | EventTrace (7-year retention), GovernanceEventLog |
| **Incident Response** | Security incident detection, containment, remediation | Cascade Layer automation (SEC-001 §8) |
| **Backup & Recovery** | Database backups, disaster recovery testing | RDS automated backups (daily), quarterly DR drills |
| **Vulnerability Management** | Patching application dependencies, OS updates | Monthly security updates, Dependabot alerts |

**Shared Responsibility Documentation:**

- AWS Shared Responsibility Model: https://aws.amazon.com/compliance/shared-responsibility-model/
- Synara leverages AWS compliance certifications (ISO 27001, SOC 2, PCI DSS) as foundational controls
- Synara ISMS focuses on application layer and above (per shared responsibility boundary)

---

## 3. SCOPE JUSTIFICATION

### 3.1 Inclusions

**Why these systems are IN SCOPE:**

1. **Cognitive Platform (Cortex, Governance, Limbic, CTG, Codex, Mesh):**
   - Core business operations - event processing and automation
   - Processes customer Confidential and Restricted data
   - Multi-tenant architecture requires strict security controls
   - Compliance obligations (ISO 27001, SOC 2) apply to production systems

2. **Supporting Cognitive Systems (Dream State, Binder, TemporalReflex, Reflex LLM):**
   - Integral to security architecture (SEC-001)
   - Automate compliance evidence generation
   - Test security rules before production deployment
   - Provide non-repudiation for policy changes

3. **Infrastructure (Database, Message Queue, Object Storage, IAM, Secrets):**
   - Foundation for cognitive platform operations
   - Store and process Restricted data (credentials, PII)
   - Security vulnerabilities here cascade to entire platform
   - AWS shared responsibility model assigns these controls to Synara

4. **Software Development:**
   - Security-by-design embedded in development process
   - Code commits affect production security posture
   - CI/CD pipelines deploy security controls
   - Developer access to production systems requires ISMS governance

5. **Customer Support:**
   - Support engineers access production systems to diagnose issues
   - May view customer Confidential data during troubleshooting
   - Access controls and audit logging required

6. **Finance & Accounting (Worker Transition Trust):**
   - Processes highly sensitive financial disbursements
   - PII of displaced workers (Restricted classification)
   - Regulatory scrutiny on fund management

### 3.2 Exclusions

**Why these systems are OUT OF SCOPE:**

1. **Employee Workstations:**
   - Not part of production infrastructure
   - Managed via separate MDM (Mobile Device Management) policy
   - Endpoint security controls exist but not ISO 27001 in scope
   - Rationale: Cloud-native platform, no on-premises servers

2. **Development Environments:**
   - Use synthetic data only (no production data access)
   - Separate security baseline (less stringent than production)
   - Isolated from production networks (VPC segmentation)
   - Rationale: Non-production systems excluded per ISO 27001 guidance

3. **HR Management Systems:**
   - Third-party SaaS providers (BambooHR, Gusto) manage data
   - Covered by vendor SOC 2 reports, not Synara ISMS
   - Rationale: Not operated by Synara, vendor responsibility

4. **Marketing Platforms:**
   - No Confidential or Restricted data processed
   - Public marketing data only (non-sensitive)
   - Rationale: No security risk to core business operations

5. **Physical Offices:**
   - Synara is cloud-native, fully remote workforce
   - No physical data centers or server rooms
   - Rationale: Not applicable to Synara's operating model

### 3.3 Interfaces & Dependencies

**External Interfaces (Security Boundary Crossings):**

| Interface | Direction | Protocol | Authentication | Data Classification | Scope Status |
|-----------|-----------|----------|----------------|---------------------|--------------|
| Customer API | Inbound | HTTPS (TLS 1.3) | JWT token | Confidential | ✅ IN SCOPE |
| AWS Services | Outbound | AWS SDK | IAM roles | Confidential | ⚠️ SHARED (§2.6) |
| Anthropic Claude API | Outbound | HTTPS (TLS 1.3) | API key | Internal (sanitized) | ✅ IN SCOPE |
| Customer Integrations | Bidirectional | HTTPS (TLS 1.3) | mTLS certificates | Confidential | ✅ IN SCOPE |
| Federation Mesh (Future) | Bidirectional | mTLS | Certificate pinning | Internal (anonymized) | ✅ IN SCOPE |
| Codex Auditor Access | Inbound | HTTPS (TLS 1.3) | JWT + MFA | Confidential | ✅ IN SCOPE |

**Third-Party Dependencies:**

| Vendor | Service | Data Classification | Vendor Security Verification |
|--------|---------|---------------------|------------------------------|
| AWS | Cloud infrastructure | Restricted (stored on AWS) | ISO 27001, SOC 2 Type II, PCI DSS certifications |
| Anthropic | Claude API (Reflex LLM) | Internal (sanitized summaries) | SOC 2 Type II report reviewed annually |
| GitHub | Code repository, CI/CD | Internal (source code) | ISO 27001, SOC 2 Type II certifications |
| Cloudflare | CDN, DDoS protection | Public (static assets) | ISO 27001, SOC 2 Type II certifications |

**Dependency Security Requirements:**

- All third-party vendors processing Confidential or Restricted data MUST provide:
  - SOC 2 Type II report (annual review)
  - Evidence of ISO 27001 certification or equivalent
  - Data Processing Agreement (DPA) for GDPR compliance
  - Incident notification SLA (24-hour breach notification)

---

## 4. CANONICAL SCOPE DIAGRAM

```
┌────────────────────────────────────────────────────────────────────────────┐
│                          SYNARA ISMS SCOPE BOUNDARY                         │
│                                                                             │
│  ╔═══════════════════════════════════════════════════════════════════════╗ │
│  ║                      COGNITIVE EVENT PLATFORM                         ║ │
│  ║                                                                       ║ │
│  ║  ┌─────────────────────────────────────────────────────────────┐    ║ │
│  ║  │  LAYER 1: HYPOTHALAMUS (Event Gateway)                      │    ║ │
│  ║  │  • Correlation ID assignment                                │    ║ │
│  ║  │  • Tenant ID extraction (multi-tenant isolation begins)     │    ║ │
│  ║  │  • EventTrace logging (audit trail)                         │    ║ │
│  ║  └───────────────────────┬─────────────────────────────────────┘    ║ │
│  ║                          ↓                                           ║ │
│  ║  ┌─────────────────────────────────────────────────────────────┐    ║ │
│  ║  │  LAYER 2: GOVERNANCE (Security Enforcement) ⚡ CRITICAL      │    ║ │
│  ║  │  • Security Governance Rules evaluation                     │    ║ │
│  ║  │  • Preflight security policy checks                         │    ║ │
│  ║  │  • ALLOW / BLOCK / ESCALATE judgment                        │    ║ │
│  ║  │  • HALT if BLOCK (preventive security)                      │    ║ │
│  ║  └───────────────────────┬─────────────────────────────────────┘    ║ │
│  ║                          ↓ (if ALLOW)                                ║ │
│  ║  ┌─────────────────────────────────────────────────────────────┐    ║ │
│  ║  │  LAYERS 3-10: PROTECTED EXECUTION                           │    ║ │
│  ║  │  • Schema validation (injection detection)                  │    ║ │
│  ║  │  • Reflex matching (tenant-scoped)                          │    ║ │
│  ║  │  • Primitive execution (sandboxed)                          │    ║ │
│  ║  │  • Bayesian learning (adaptive security)                    │    ║ │
│  ║  │  • Audit logging (CTG immutable trail)                      │    ║ │
│  ║  │  • Incident response automation (Cascade)                   │    ║ │
│  ║  └─────────────────────────────────────────────────────────────┘    ║ │
│  ║                                                                       ║ │
│  ╚═══════════════════════════════════════════════════════════════════════╝ │
│                                   ↕                                         │
│  ╔═══════════════════════════════════════════════════════════════════════╗ │
│  ║              SUPPORTING COGNITIVE SYSTEMS (IN SCOPE)                  ║ │
│  ║                                                                       ║ │
│  ║  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              ║ │
│  ║  │  Dream State │  │    Binder    │  │TemporalReflex│              ║ │
│  ║  │  (Security   │  │  (Electronic │  │  (Compliance │              ║ │
│  ║  │   Testing)   │  │  Signatures) │  │  Automation) │              ║ │
│  ║  └──────────────┘  └──────────────┘  └──────────────┘              ║ │
│  ║                                                                       ║ │
│  ║  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              ║ │
│  ║  │  Reflex LLM  │  │    Codex     │  │     Mesh     │              ║ │
│  ║  │  (Threat     │  │  (Evidence   │  │ (Federation  │              ║ │
│  ║  │   Intel)     │  │   Export)    │  │   Network)   │              ║ │
│  ║  └──────────────┘  └──────────────┘  └──────────────┘              ║ │
│  ╚═══════════════════════════════════════════════════════════════════════╝ │
│                                   ↕                                         │
│  ╔═══════════════════════════════════════════════════════════════════════╗ │
│  ║                   INFRASTRUCTURE LAYER (IN SCOPE)                     ║ │
│  ║                                                                       ║ │
│  ║  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              ║ │
│  ║  │  PostgreSQL  │  │    Redis     │  │      S3      │              ║ │
│  ║  │  (Database)  │  │ (Message Q)  │  │  (Storage)   │              ║ │
│  ║  │  Multi-AZ    │  │  TLS + AUTH  │  │  Encrypted   │              ║ │
│  ║  └──────────────┘  └──────────────┘  └──────────────┘              ║ │
│  ║                                                                       ║ │
│  ║  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              ║ │
│  ║  │     IAM      │  │   Secrets    │  │  CloudWatch  │              ║ │
│  ║  │  (JWT Auth)  │  │  (KMS Vault) │  │  (Monitoring)│              ║ │
│  ║  └──────────────┘  └──────────────┘  └──────────────┘              ║ │
│  ╚═══════════════════════════════════════════════════════════════════════╝ │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                         SHARED RESPONSIBILITY BOUNDARY                      │
│                                                                             │
│  ╔═══════════════════════════════════════════════════════════════════════╗ │
│  ║            AWS INFRASTRUCTURE (PARTIAL SCOPE - SHARED)                ║ │
│  ║                                                                       ║ │
│  ║  Synara Responsibility:                    AWS Responsibility:        ║ │
│  ║  • Encryption configuration               • Physical data centers    ║ │
│  ║  • IAM policies                           • Hypervisor security      ║ │
│  ║  • Security groups                        • Network infrastructure   ║ │
│  ║  • Application security                   • Hardware lifecycle       ║ │
│  ║                                                                       ║ │
│  ║  Verification: AWS SOC 2, ISO 27001, PCI DSS certifications          ║ │
│  ╚═══════════════════════════════════════════════════════════════════════╝ │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                          EXTERNAL INTERFACES (IN SCOPE)                     │
│                                                                             │
│  ┌────────────────┐   ┌─────────────────┐   ┌──────────────────┐         │
│  │   Customer     │   │   Enterprise    │   │   Federation     │         │
│  │   API Calls    │   │   Integration   │   │   Mesh Peers     │         │
│  │   (HTTPS/JWT)  │   │  (mTLS/HTTPS)   │   │   (mTLS Only)    │         │
│  └────────────────┘   └─────────────────┘   └──────────────────┘         │
│                                                                             │
│  ┌────────────────┐   ┌─────────────────┐                                 │
│  │   Anthropic    │   │     Codex       │                                 │
│  │  Claude API    │   │   Auditor       │                                 │
│  │   (HTTPS/Key)  │   │  Access (MFA)   │                                 │
│  └────────────────┘   └─────────────────┘                                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                           OUT OF SCOPE SYSTEMS                              │
│                                                                             │
│  ❌ Employee Workstations (MDM-managed, not production infrastructure)      │
│  ❌ HR Systems (BambooHR/Gusto - vendor SOC 2 applies)                      │
│  ❌ Marketing Platforms (HubSpot - public data only)                        │
│  ❌ Development Environments (synthetic data, isolated VPCs)                │
│  ❌ Physical Offices (cloud-native, no data centers)                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

LEGEND:
═══ IN SCOPE (ISO 27001 ISMS coverage)
─── OUT OF SCOPE or PARTIAL SCOPE
⚡  CRITICAL SECURITY CONTROL POINT
↕   Data flow / Dependency relationship
```

---

## 5. MULTI-TENANT ISOLATION ARCHITECTURE

**Critical Security Boundary:**

Multi-tenant isolation is the **PRIMARY SECURITY CONTROL** for preventing cross-customer data leakage. This section expands on §2.4 with architectural detail.

### 5.1 Tenant Identification

Every entity in Synara is tagged with `tenant_id` (UUID format):

```python
# Database model example (all tables inherit TenantMixin)
class TenantMixin(models.Model):
    tenant_id = models.UUIDField(db_index=True, null=False)
    
    class Meta:
        abstract = True

# Usage in core models
class GovernanceRule(TenantMixin):
    # Rule automatically scoped to tenant_id
    pass

class Reflex(TenantMixin):
    # Reflex automatically scoped to tenant_id
    pass

class EventTrace(TenantMixin):
    # Audit trail automatically scoped to tenant_id
    pass
```

**Enforcement Layers:**

1. **API Layer:** JWT token contains `tenant_id` claim, extracted on every request
2. **ORM Layer:** Django QuerySet filters automatically inject `tenant_id` filter
3. **Database Layer:** PostgreSQL Row-Level Security (RLS) policies enforce tenant isolation
4. **Cognitive Pipeline:** `PipelinePacket.tenant_id` immutable after Layer 1 assignment

### 5.2 Tenant Isolation Verification

**Automated Testing:**

```python
# Test: Cross-tenant query impossibility
def test_cross_tenant_query_blocked():
    tenant_a = create_tenant("TenantA")
    tenant_b = create_tenant("TenantB")
    
    rule_a = GovernanceRule.objects.create(tenant_id=tenant_a.id, name="Rule A")
    
    # Attempt to query from Tenant B context
    with tenant_context(tenant_b):
        results = GovernanceRule.objects.all()
        assert rule_a not in results  # MUST NOT see Tenant A's rule
        assert results.count() == 0
```

**Continuous Monitoring:**

- TemporalReflex runs daily isolation audit (SEC-001 §5.3)
- Codex exports evidence of tenant query filtering (CGS-1001 CR-06.2.4)
- Dream State simulates cross-tenant attacks nightly (SEC-001 §7.1)

### 5.3 Tenant Boundary Exceptions

**Shared Resources (NOT tenant-isolated):**

| Resource | Sharing Rationale | Security Control |
|----------|-------------------|------------------|
| LimbicPrimitive definitions | Reusable pure functions (no tenant-specific logic) | Code review + approval process |
| System-level logs | Infrastructure monitoring (CloudWatch) | No customer data in system logs |
| Mesh threat patterns | Anonymized security intelligence | Strip tenant identifiers before sharing |

**No exceptions for customer data** - ALL customer data MUST be tenant-isolated.

---

## 6. INTERFACES WITH EXTERNAL PARTIES

### 6.1 Customer Access (Inbound)

**Interface:** Synara REST API  
**Protocol:** HTTPS (TLS 1.3)  
**Authentication:** JWT tokens (RS256 algorithm, 1-hour expiration)  
**Authorization:** RBAC with tenant-scoped permissions  
**Data Classification:** Confidential (customer events), Restricted (credentials)  
**Security Controls:**
- Rate limiting: 1,000 requests/hour per tenant
- DDoS protection: AWS Shield + CloudFront WAF
- Input validation: JSON Schema validation at Layer 3 (Sensory)
- Audit logging: All API calls logged to EventTrace with correlation_id

### 6.2 Third-Party Integrations (Outbound)

**Anthropic Claude API:**
- **Purpose:** Reflex LLM threat intelligence summaries
- **Data Shared:** Sanitized security metadata (IP addresses removed, correlation IDs only)
- **Authentication:** API key (rotated monthly via Secrets Manager)
- **Data Classification:** Internal (non-sensitive)
- **Vendor Security:** SOC 2 Type II report reviewed annually

**AWS Services:**
- **Purpose:** Infrastructure (RDS, S3, ElastiCache, Secrets Manager)
- **Data Shared:** Confidential and Restricted (encrypted at rest)
- **Authentication:** IAM roles with least privilege policies
- **Data Classification:** All levels
- **Vendor Security:** ISO 27001, SOC 2, PCI DSS certifications

### 6.3 Auditor Access (Inbound)

**Interface:** Codex Evidence Export API  
**Protocol:** HTTPS (TLS 1.3) with mTLS (future enhancement)  
**Authentication:** JWT tokens + MFA (Google Authenticator or hardware token)  
**Authorization:** Read-only access to specific tenant evidence packages  
**Data Classification:** Confidential (audit evidence)  
**Security Controls:**
- Auditor accounts require annual background checks
- Access limited to specific organizational domain (tenant)
- All queries logged to GovernanceEventLog
- Evidence packages cryptographically signed (SHA256 hash)
- Chain-of-custody documentation generated automatically

### 6.4 Federation Mesh (Bidirectional - Future)

**Interface:** Mesh peer-to-peer communication  
**Protocol:** mTLS (mutual TLS with certificate pinning)  
**Authentication:** X.509 certificates issued by Synara Certificate Authority  
**Authorization:** Trust scoring algorithm (reject patterns from low-trust peers)  
**Data Classification:** Internal (anonymized threat patterns)  
**Security Controls:**
- Certificate rotation every 90 days
- Trust scores decay over time (require continuous validation)
- Threat patterns sanitized (no tenant identifiers, no PII)
- Collective learning governance (CGS-1001 Tier 6)

---

## 7. DATA RESIDENCY & SOVEREIGNTY

### 7.1 Current State (US-Only Operations)

**Primary Region:** AWS us-east-1 (Northern Virginia)  
**DR Region:** AWS us-west-2 (Oregon)  
**Data Residency:** All production data stored within United States  
**Compliance:** US federal laws, state data breach notification laws

**Customer Data Locations:**

| Tenant Type | Primary Region | DR Region | Data Residency Requirement |
|-------------|---------------|-----------|----------------------------|
| Manufacturing Customers | us-east-1 | us-west-2 | United States only |
| Healthcare Customers | us-east-1 | us-west-2 | United States (HIPAA) |
| Enterprise Customers | us-east-1 | us-west-2 | United States |

### 7.2 Planned EU Expansion (Q2 2026)

**EU Region:** AWS eu-central-1 (Frankfurt, Germany)  
**Data Residency:** EU customer data NEVER leaves EU region  
**Compliance:** GDPR Article 44 (international data transfers)

**Architecture for EU Tenants:**

```
┌─────────────────────────────────────────────────────────────┐
│                    SYNARA FEDERATION MESH                    │
│                                                              │
│  ┌──────────────────────┐       ┌──────────────────────┐   │
│  │   US REGION          │       │   EU REGION          │   │
│  │   (us-east-1)        │◄─────►│   (eu-central-1)     │   │
│  │                      │       │                      │   │
│  │  • US Tenants        │       │  • EU Tenants        │   │
│  │  • Customer data     │       │  • Customer data     │   │
│  │    stays in US       │       │    stays in EU       │   │
│  │                      │       │                      │   │
│  │  Threat patterns     │       │  Threat patterns     │   │
│  │  (anonymized) ───────┼──────►│  (anonymized)        │   │
│  │                      │       │                      │   │
│  └──────────────────────┘       └──────────────────────┘   │
│                                                              │
│  MESH: Shares threat intelligence (Internal classification) │
│  ISOLATED: No cross-region customer data transfer           │
└─────────────────────────────────────────────────────────────┘
```

**EU Data Residency Controls:**

- EU tenant `organizational_domain` tagged with `region="eu-central-1"`
- Database queries filtered by `region` + `tenant_id`
- Governance rules scoped to regional instances
- Mesh shares anonymized threat patterns only (no customer data)
- GDPR Article 30 records maintained separately per region

### 7.3 Cross-Border Data Transfers

**Current:** NOT APPLICABLE (US-only operations)

**Future (EU expansion):**

- **Mesh Threat Intelligence:** Anonymized patterns (not personal data per GDPR Article 4(1))
- **Synara Employee Access:** EU tenant support requires EU-based support engineers (data minimization)
- **Disaster Recovery:** EU backups replicated within EU region only (no US DR for EU data)

---

## 8. COMPLIANCE OBLIGATIONS & REGULATORY CONTEXT

### 8.1 Applicable Regulations

| Regulation | Applicability | Compliance Status |
|------------|---------------|-------------------|
| **ISO/IEC 27001:2022** | Information Security Management System | 🟡 IMPLEMENTATION IN PROGRESS (target: Q2 2026 certification) |
| **SOC 2 Type II** | Trust Service Criteria (Security, Availability) | 🟡 AUDIT SCHEDULED (Q3 2026) |
| **GDPR** | EU customer data (future) | 🟢 ARCHITECTURE GDPR-READY (regional isolation designed) |
| **HIPAA Security Rule** | Healthcare tenants (future) | 🟡 TECHNICAL CONTROLS IN PLACE (BAA required before onboarding) |
| **CCPA** | California resident data | 🟢 DATA SUBJECT RIGHTS SUPPORTED (Codex API export) |
| **NIST SP 800-53 Rev. 5** | Federal customers (future FedRAMP) | 🟡 CONTROLS MAPPED (see SEC-001 §12.3) |

### 8.2 Industry-Specific Requirements

**Healthcare (HIPAA):**
- Business Associate Agreement (BAA) required before processing PHI
- Encryption of ePHI at rest and in transit (✅ implemente
