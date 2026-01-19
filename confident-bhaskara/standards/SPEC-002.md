⟡ **SPEC-002: DOMAIN IMPLEMENTATION SPECIFICATION STANDARD**

**Version:** 1.0
**Status:** DRAFT
**Date:** 2025-11-17
**Supersedes:** None (Foundation Document)
**Author:** Eric Wilson (Founder & CTO) / Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 2.0 (Canonical Documentation Structure §4, §6, §7)
- SPEC-001 ≥ 1.0 (Capability Specification - Primitive/Reflex Patterns §7, §8)
- SYS-100 ≥ 1.0 (System Architecture - Application Layer §6)
- SBL-001 ≥ 1.0 (Biological Layering - Layer Integration §4)
- REF-001 ≥ 1.0 (Reflex Orchestration - Workflow Patterns §4)
- EVT-001 ≥ 1.0 (Event Taxonomy - Domain Events §4)
- COG-001 ≥ 1.0 (Cognition Module - Reasoning Modes §4)
- SST-001 ≥ 1.0 (Systems Thinking - Process Decomposition §2)
- CGS-1001 ≥ 2025-RC3 (Governance Architecture - Compliance Enforcement Clause 04.4)
- ISO 9001:2015 §4.4 (Quality Management System - Process Approach)
- ISO 27001:2022 A.5.1 (Information Security Policies)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

SPEC-002 defines the **Domain Implementation Specification Standard** for Synara—a comprehensive framework for specifying business domain implementations including industry-specific workflows, operational processes, compliance procedures, and customer-specific integrations that leverage the Synara cognitive OS.

This standard establishes:
- **Mandatory specification structure** for domain implementations with process workflows and business rules
- **Domain model architecture** extending Synara's core models with industry-specific entities
- **Business workflow orchestration** via reflex families implementing multi-step operational processes
- **Compliance framework mapping** linking domain requirements to regulatory controls (FDA, ISO, SOX, GDPR)
- **Integration specifications** for external systems (ERP, CRM, MES, LIMS, WMS)
- **Data migration strategies** for onboarding existing business data into Synara
- **Training and adoption roadmaps** for organizational change management
- **SCG integration** (Synara Code Generator) for automated implementation artifact generation

**Core Principle:**

> Domain implementations are business process contracts. They must be precise enough for automated workflow generation, comprehensive enough for compliance validation, and practical enough for user adoption.

### **1.2 What is a Domain Implementation?**

A **Domain Implementation** is a business-specific application built on the Synara cognitive OS that:

1. **Solves Industry Problems**: Addresses specific challenges in manufacturing, healthcare, finance, logistics, or other verticals
2. **Automates Business Processes**: Implements operational workflows like order processing, quality control, patient care, financial reconciliation
3. **Ensures Compliance**: Enforces regulatory requirements (FDA 21 CFR Part 11, ISO 9001, SOX, GDPR, HIPAA)
4. **Integrates Systems**: Connects Synara to existing enterprise platforms (SAP, Oracle, Salesforce, Workday)
5. **Leverages Cognition**: Uses Synara's reasoning capabilities for RCA, CAPA, FMEA, risk analysis, decision support
6. **Respects Architecture**: Operates at SYS-100 Layer 3 (Applications), consuming Synara cognitive kernel capabilities

**Examples of Domain Implementations:**
- Manufacturing Order Processing: Automated order intake, validation, routing, fulfillment tracking
- Clinical Trials Management: Protocol design, patient enrollment, data collection, adverse event reporting
- Financial Close Process: Month-end close automation, reconciliation, audit trail, SOX compliance
- Supply Chain Optimization: Demand forecasting, inventory management, supplier integration
- Quality Management System: Document control, CAPA, non-conformance, audit management

### **1.3 Scope**

**This standard APPLIES TO:**
- Industry-specific business process implementations
- Customer-specific workflow automation
- Regulatory compliance frameworks
- Enterprise system integrations
- Data migration from legacy systems
- User training and adoption programs
- Organizational change management
- Business intelligence and reporting

**This standard DOES NOT APPLY TO:**
- Core Synara platform capabilities (covered by SPEC-001)
- Technical infrastructure components (covered by infrastructure standards)
- UI/UX design patterns (covered by UI standards)
- API endpoint definitions (covered by API-001)
- Generic reusable primitives (covered by SPEC-001)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Foundation Standards**

**SYS-100: System of Systems Architecture ≥ 1.0**
- Defines application layer (Layer 3) for domain implementations (§6)
- Establishes integration patterns with cognitive kernel
- Required for architectural positioning

**SBL-001: Biological Layering ≥ 1.0**
- Defines event processing pipeline (§4)
- Establishes how domain workflows flow through layers
- Determines execution context for business logic

**SST-001: Systems Thinking ≥ 1.0**
- Provides methodology for process decomposition (§2)
- Guides workflow boundary definition
- Informs business architecture decisions

**SPEC-001: Synara Capability Specification ≥ 1.0**
- Defines primitive and reflex patterns (§7, §8)
- Establishes model architecture templates (§5)
- Provides testing framework (§9)

### **2.2 Component Standards**

**REF-001: Reflex Orchestration ≥ 1.0**
- Defines workflow orchestration patterns (§4)
- Establishes business process reflexes
- Specifies cascade patterns for multi-step workflows

**EVT-001: Event Taxonomy ≥ 1.0**
- Defines domain-specific event naming (§4)
- Establishes business event payload structures
- Specifies event versioning for workflow evolution

**COG-001: Cognition Module ≥ 1.0**
- Provides reasoning capabilities for business logic (§3)
- Establishes RCA, CAPA, FMEA frameworks
- Specifies decision support patterns

**IO-001: Input/Output Contract ≥ 1.0**
- Defines external system integration patterns (§3)
- Establishes data transformation contracts
- Specifies validation requirements for business data

### **2.3 Governance Standards**

**CGS-1001: Cognitive Governance Systems ≥ 2025-RC3**
- Clause 04: Governance Architecture - business rule enforcement
- Clause 06: Evidence Automation - compliance audit trails
- Clause 07: Cognitive Assurance - regulatory validation

**SEC-001: Security Architecture ≥ 1.0**
- Defines data access controls (§4)
- Establishes role-based permissions
- Specifies audit logging requirements

### **2.4 Regulatory Standards**

**ISO 9001:2015 Quality Management**
- §4.4 Process Approach - workflow design methodology
- §8.5 Production Control - operational process requirements
- §9.1 Monitoring and Measurement - performance tracking

**ISO 27001:2022 Information Security**
- A.5.1 Policies - security requirements for business data
- A.8.2 Information Classification - data sensitivity handling
- A.12.4.1 Event Logging - audit trail requirements

**Industry-Specific Standards:**
- FDA 21 CFR Part 11 (Pharmaceutical/Medical Device)
- HIPAA (Healthcare)
- SOX (Financial Services)
- GDPR (European Data Protection)
- AS9100 (Aerospace)
- IATF 16949 (Automotive)

---

## **3. TERMINOLOGY**

### **3.1 Core Definitions**

**Domain Implementation**
A business-specific application built on Synara cognitive OS that automates industry workflows, enforces compliance, and integrates enterprise systems.

**Business Process**
A sequence of coordinated activities transforming inputs to outputs with defined roles, rules, and success criteria.

**Workflow Orchestration**
The automated coordination of business process steps via reflex families, event cascades, and cognitive decision points.

**Domain Model**
Django models extending Synara's core schema with industry-specific entities (e.g., Orders, Patients, Invoices, Shipments).

**Business Rule**
A constraint or policy governing business operations, enforced via governance rules in the preflight pipeline.

**Compliance Framework**
A structured set of requirements from regulatory bodies (FDA, ISO, SOX) mapped to implementation controls and evidence.

**System Integration**
The connection between Synara and external enterprise platforms via API clients, data synchronization, or event bridging.

**Data Migration**
The structured process of transferring existing business data from legacy systems into Synara domain models.

**Change Management**
The organizational process of planning, communicating, training, and supporting user adoption of new workflows.

### **3.2 Domain-Specific Terms**

**Manufacturing Domain:**
- **Work Order**: Production instruction with BOM, routing, quantity, due date
- **Bill of Materials (BOM)**: Hierarchical list of components required for production
- **Routing**: Sequence of operations with work centers and cycle times
- **Non-Conformance**: Quality defect requiring investigation and disposition

**Healthcare Domain:**
- **Clinical Protocol**: Structured research plan with eligibility criteria and endpoints
- **Adverse Event**: Unfavorable medical occurrence requiring reporting
- **Case Report Form (CRF)**: Standardized data collection instrument
- **Serious Adverse Event (SAE)**: Critical event requiring immediate reporting

**Financial Domain:**
- **Journal Entry**: Accounting transaction with debits and credits
- **Reconciliation**: Process of matching transactions between systems
- **Variance**: Difference between expected and actual financial results
- **Close Process**: Month-end/quarter-end financial statement preparation

**Supply Chain Domain:**
- **Purchase Order (PO)**: Formal request to supplier with items and terms
- **Advanced Shipping Notice (ASN)**: Pre-shipment notification with contents
- **Goods Receipt**: Physical receipt of materials with inspection
- **Inventory Adjustment**: Correction to stock levels with reason codes

---

## **4. MANDATORY SPECIFICATION SECTIONS**

All domain implementation specifications MUST include the following sections in order:

### **4.1 Mandatory Section Checklist**

- [ ] **§1 DOMAIN OVERVIEW**: Industry context, business problems solved, key workflows
- [ ] **§2 STANDARDS INTEGRATION**: SPEC-001 capabilities leveraged, domain-specific standards referenced
- [ ] **§3 DOMAIN MODEL ARCHITECTURE**: Business entities with fields, relationships, business rules
- [ ] **§4 BUSINESS WORKFLOW SPECIFICATIONS**: Process flows with steps, roles, decisions, exceptions
- [ ] **§5 EVENT TAXONOMY**: Domain-specific business events with EVT-001-compliant naming
- [ ] **§6 BUSINESS LOGIC PRIMITIVES**: Domain-specific calculations, validations, transformations
- [ ] **§7 WORKFLOW REFLEXES**: End-to-end business process orchestration via reflex families
- [ ] **§8 COMPLIANCE FRAMEWORK**: Regulatory requirements mapped to implementation controls
- [ ] **§9 INTEGRATION SPECIFICATIONS**: External system connections with API contracts and data mappings
- [ ] **§10 DATA MIGRATION STRATEGY**: Legacy data transfer with validation and reconciliation
- [ ] **§11 USER ROLES AND PERMISSIONS**: RBAC definitions with role-to-workflow mappings
- [ ] **§12 REPORTING AND ANALYTICS**: Business intelligence requirements with dashboard specifications
- [ ] **§13 TRAINING AND ADOPTION**: User training curriculum with change management plan
- [ ] **§14 TESTING STRATEGY**: UAT scenarios, integration tests, performance benchmarks
- [ ] **§15 IMPLEMENTATION ROADMAP**: Phased delivery with milestones and resource allocation
- [ ] **§16 ANTI-PATTERNS**: Common implementation mistakes with industry-specific examples
- [ ] **§17 MIGRATION PATH**: Rollout strategy for production deployment
- [ ] **§18 ACCEPTANCE CRITERIA**: Business success metrics and completion validation
- [ ] **§19 COMPLIANCE MAPPING**: Regulatory controls mapped to evidence artifacts

### **4.2 Strongly Recommended Sections**

- **§N EXCEPTION HANDLING**: Error scenarios, escalation paths, recovery procedures
- **§N PERFORMANCE REQUIREMENTS**: Throughput targets, latency constraints, scalability goals
- **§N DISASTER RECOVERY**: Business continuity plan, backup/restore, failover procedures
- **§N COST-BENEFIT ANALYSIS**: ROI projection, cost savings, efficiency gains

### **4.3 Optional Sections**

- **§N COMPETITIVE ANALYSIS**: How implementation compares to industry alternatives
- **§N FUTURE ROADMAP**: Planned enhancements and feature evolution
- **§N VENDOR INTEGRATIONS**: Third-party service provider specifications
- **§N CUSTOMER CUSTOMIZATION**: Customer-specific configuration options

---

## **4A. ARCHITECTURAL INVARIANTS**

### **4A.1 Core Invariants for Domain Implementations**

**Purpose:**
Define immutable design constraints specific to domain-specific business implementations built on Synara cognitive OS.

**Invariant 1: Business Workflows MUST Use Event-Driven Orchestration**
```python
# ✅ CORRECT - Event-driven reflex chain with safety constraints
Reflex.objects.create(
    name="order.validate_customer",
    trigger_event="order.created",
    action="domain.validate_customer",
    next_emission="order.customer_validated",
    max_cascade_depth=10,  # Prevent unbounded chains
    timeout_seconds=30,  # Prevent infinite loops
    metadata={'workflow_step': 1, 'workflow_id': 'order_processing'}
)

Reflex.objects.create(
    name="order.check_inventory",
    trigger_event="order.customer_validated",
    action="domain.check_inventory",
    next_emission="order.inventory_checked",
    max_cascade_depth=10,
    timeout_seconds=30,
    metadata={'workflow_step': 2, 'workflow_id': 'order_processing'}
)

# ❌ FORBIDDEN - Hardcoded workflow in single function
def process_order(order_id):
    # VIOLATION: Procedural workflow, not event-driven
    order = Order.objects.get(pk=order_id)
    validate_customer(order)
    check_inventory(order)
    calculate_pricing(order)
    # ... many steps in one function

# ❌ FORBIDDEN - Unbounded reflex chain without safety constraints
Reflex.objects.create(
    name="order.process_step",
    trigger_event="order.step_completed",
    action="domain.process_next_step",
    next_emission="order.step_completed"  # VIOLATION: Circular event - infinite loop!
    # MISSING: max_cascade_depth, timeout_seconds, loop detection
)
```

**Safety Constraints (REQUIRED):**
- **Max Cascade Depth**: Limit reflex chains to ≤10 hops (prevent unbounded chains)
- **Timeout**: Individual primitive execution timeout ≤30s (prevent infinite loops)
- **Loop Detection**: Track visited events via `correlation_id` + `event_type` (prevent circular cascades)
- **Workflow Metadata**: Tag reflexes with `workflow_id` and `workflow_step` for traceability

**Enforcement:** REF-001 §4 reflex orchestration, SPEC-001 §8 reflex patterns, SBL-001 §6.10 cascade limits

---

**Invariant 2: Domain Models MUST Extend Synara Core Models**
```python
# ✅ CORRECT - Domain model extends base with tenant isolation
class Order(models.Model):
    # Required Synara fields
    tenant_id = models.CharField(max_length=255, db_index=True)
    correlation_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=255)
    updated_by = models.CharField(max_length=255)

    # Domain-specific fields
    order_number = models.CharField(max_length=50)
    customer_id = models.CharField(max_length=255)
    status = models.CharField(max_length=50)

    class Meta:
        indexes = [
            models.Index(fields=['tenant_id', 'order_number']),
        ]

# ❌ FORBIDDEN - Missing Synara core fields
class BadOrder(models.Model):
    # VIOLATION: No tenant_id, correlation_id, audit fields
    order_number = models.CharField(max_length=50)
    customer_id = models.CharField(max_length=255)
```

**Enforcement:** SPEC-001 §5 model architecture, SEC-001 §4 tenant isolation

---

**Invariant 3: Business Logic MUST Be Encapsulated in Primitives**
```python
# ✅ CORRECT - Business logic in primitive
from pydantic import BaseModel

class OrderPricingInput(BaseModel):
    tenant_id: str
    line_items: List[dict]
    customer_tier: str

def calculate_order_pricing(input_data: OrderPricingInput) -> OrderPricingOutput:
    """Pure business logic per PRM-001 §6"""
    subtotal = sum(item['quantity'] * item['unit_price'] for item in input_data.line_items)
    discount = apply_tier_discount(subtotal, input_data.customer_tier)
    return OrderPricingOutput(subtotal=subtotal, discount=discount, total=subtotal-discount)

# Called from view:
def create_order_view(request):
    pricing = calculate_order_pricing(PrimitiveInput(...))
    order.total_amount = pricing.total

# ❌ FORBIDDEN - Business logic in view
def create_order_view(request):
    # VIOLATION: Business logic scattered in view
    subtotal = sum(item.quantity * item.unit_price for item in line_items)
    discount = subtotal * 0.10 if customer.tier == 'preferred' else 0
    total = subtotal - discount + (subtotal - discount) * 0.08
```

**Enforcement:** PRM-001 §6 pure functions, SPEC-001 §7 primitive definitions

---

**Invariant 4: External Integrations MUST Use Async Patterns**
```python
# ✅ CORRECT - Async integration via reflex
Reflex.objects.create(
    trigger_event="order.approved",
    action="integration.sap.create_order",  # Primitive does async call
    next_emission="order.sap_synced"
)

# Integration primitive with error handling
def create_sap_order(input_data: SAPOrderInput) -> SAPOrderOutput:
    try:
        response = requests.post(SAP_API_URL, json=payload, timeout=30)
        return SAPOrderOutput(success=True, sap_order_number=response.json()['order_number'])
    except Exception as e:
        return SAPOrderOutput(success=False, error=str(e))

# ❌ FORBIDDEN - Synchronous blocking call in view
def approve_order_view(request, order_id):
    order.status = 'approved'
    order.save()
    # VIOLATION: Blocking external API call
    sap_response = requests.post(SAP_API_URL, json=payload)  # Blocks request thread
```

**Enforcement:** IO-001 §7 outbound I/O, SPEC-001 §11 integration contracts

---

**Invariant 5: Data Migration MUST Be Validated and Reconciled**
```python
# ✅ CORRECT - Migration with validation and reconciliation
def migrate_orders_from_csv(filepath, tenant_id):
    stats = {'total': 0, 'success': 0, 'failed': 0, 'errors': []}

    for row in csv.DictReader(open(filepath)):
        stats['total'] += 1
        try:
            # Validate referential integrity
            if not Customer.objects.filter(tenant_id=tenant_id, customer_id=row['CUSTNO']).exists():
                raise ValueError(f"Customer {row['CUSTNO']} not found")

            # Create with audit trail
            Order.objects.create(
                tenant_id=tenant_id,
                order_number=f"ORD-{row['ORDERNO']}",
                created_by='migration_script',
                # ... other fields
            )
            stats['success'] += 1
        except Exception as e:
            stats['failed'] += 1
            stats['errors'].append({'row': row, 'error': str(e)})

    # Reconciliation
    assert stats['success'] + stats['failed'] == stats['total']
    return stats

# ❌ FORBIDDEN - Migration without validation
def bad_migration(filepath, tenant_id):
    # VIOLATION: No validation, no error handling, no reconciliation
    for row in csv.DictReader(open(filepath)):
        Order.objects.create(
            order_number=row['ORDERNO'],
            # Missing tenant_id, no referential integrity checks
        )
```

**Enforcement:** SPEC-002 §12 data migration strategy, reconciliation requirements

---

**Invariant 6: Compliance Controls MUST Map to Evidence Artifacts**
```python
# ✅ CORRECT - Compliance mapping with evidence
# In specification:
"""
| 21 CFR Part 11 Control | Implementation | Evidence | Location |
|------------------------|----------------|----------|----------|
| 11.10(e) Audit Trail   | EventTrace CTG | correlation_id logs | CTG database |
| 11.50 Signatures       | Binder signatures | digital signature records | Binder table |
| 11.70 Signature Uniqueness | UUID-based signature IDs | unique constraint | Database constraint |
"""

# In code:
def approve_order_with_signature(order, user, signature_reason):
    # Create audit trail
    ElectronicSignature.objects.create(
        entity_type='order',
        entity_id=order.id,
        user_id=user.id,
        signature_meaning='Approval',
        signature_reason=signature_reason,
        correlation_id=order.correlation_id  # Links to CTG
    )

# ❌ FORBIDDEN - Compliance claim without evidence
# Specification claims: "Complies with 21 CFR Part 11"
# Code: No electronic signature implementation, no audit trail
```

**Enforcement:** SPEC-002 §8 compliance framework, §19 compliance mapping

---

**Invariant 7: User Permissions MUST Follow RBAC Patterns**
```python
# ✅ CORRECT - Permission-based authorization
from django.contrib.auth.models import Permission

# Define permissions
Permission.objects.create(
    codename='approve_standard_order',
    name='Can approve orders < $10k'
)

# Check in view
def approve_order(request, order_id):
    order = Order.objects.get(pk=order_id, tenant_id=request.tenant_id)

    if order.total_amount >= 10000:
        if not request.user.has_perm('domain.approve_large_order'):
            raise PermissionDenied("Requires Manager approval")

    order.status = 'approved'
    order.approved_by = request.user.username
    order.save()

# ❌ FORBIDDEN - Hardcoded role checks
def approve_order(request, order_id):
    # VIOLATION: Hardcoded role string, not permission-based
    if request.user.role != 'Manager':
        raise PermissionDenied()
```

**Enforcement:** SPEC-002 §13 user roles and permissions, SEC-001 §5.2 authorization

---

### **4A.2 Invariant Validation**

**Automated Checks:**
```python
# Pre-commit hook: scripts/validate_domain_spec_invariants.py
def validate_domain_spec(spec_path):
    """Validate SPEC-002 architectural invariants"""
    errors = []

    # Check Invariant 1: Workflows use event-driven orchestration
    if has_procedural_workflow_pattern(spec_path):
        errors.append("VIOLATION Invariant 1: Procedural workflow instead of reflexes")

    # Check Invariant 2: Domain models have Synara core fields
    if not has_core_synara_fields(spec_path):
        errors.append("VIOLATION Invariant 2: Missing tenant_id/correlation_id/audit fields")

    # Check Invariant 5: Data migration has reconciliation
    if has_migration_section(spec_path) and not has_reconciliation_logic(spec_path):
        errors.append("VIOLATION Invariant 5: Migration missing reconciliation step")

    # Check Invariant 6: Compliance mappings include evidence
    for control in extract_compliance_controls(spec_path):
        if not has_evidence_artifact(control):
            errors.append(f"VIOLATION Invariant 6: Control '{control}' missing evidence")

    return errors
```

**Manual Review Checklist:**
- [ ] All workflows use event-driven reflex chains (no procedural code)
- [ ] All domain models include tenant_id, correlation_id, created_at, updated_at
- [ ] All business logic encapsulated in primitives (not views)
- [ ] All external integrations use async patterns (not blocking calls)
- [ ] Data migration includes validation, error handling, reconciliation
- [ ] Compliance controls map to specific evidence artifacts (with locations)
- [ ] User permissions use Django Permission model (not hardcoded roles)

---

## **5. DOMAIN OVERVIEW SPECIFICATION**

### **5.1 Industry Context Template**

```markdown
## **1. DOMAIN OVERVIEW**

### **1.1 Industry Context**

**Industry**: [Manufacturing | Healthcare | Financial Services | Logistics | etc.]

**Market Segment**: [Specific vertical - e.g., Paint Manufacturing, Clinical Trials, Investment Banking]

**Target Customers**: [Customer profile - e.g., Mid-market manufacturers, Contract Research Organizations]

**Market Size**: [TAM/SAM/SOM estimates if available]

### **1.2 Business Problems Solved**

**Problem 1: [Problem Name]**
- **Current State**: [How customers handle this today - manual, spreadsheets, legacy systems]
- **Pain Points**: [Specific challenges - errors, delays, compliance risks, costs]
- **Solution**: [How Synara addresses this - automation, intelligence, integration]
- **Business Impact**: [Quantifiable benefits - time saved, error reduction, cost savings]

**Problem 2: [Problem Name]**
[Repeat pattern]

### **1.3 Key Workflows**

List the primary business processes this implementation automates:

1. **Workflow Name**: [One-sentence description]
   - Frequency: [Daily | Weekly | Monthly | On-demand]
   - Users: [Roles involved]
   - Complexity: [Simple | Moderate | Complex]
   - Integration: [External systems involved]

2. **Workflow Name**: [One-sentence description]
[Repeat pattern]

### **1.4 Success Metrics**

Define how implementation success is measured:

| Metric | Current State | Target State | Measurement Method |
|--------|---------------|--------------|-------------------|
| Order processing time | 24 hours | 2 hours | Average order completion timestamp delta |
| Error rate | 5% | <1% | Failed orders / total orders |
| Compliance audit findings | 15 per year | 0 per year | Annual audit report |
| Manual effort | 40 hours/week | 5 hours/week | Time tracking data |
```

---

## **6. DOMAIN MODEL ARCHITECTURE SPECIFICATION**

### **6.1 Business Entity Modeling**

**Purpose:**
Define industry-specific business entities extending Synara's core models.

**Design Principles:**
1. **Domain-Driven Design**: Models reflect business language and concepts
2. **Tenant Isolation**: All models include `tenant_id` for multi-customer deployments
3. **Audit Trail**: All models include `created_by`, `updated_by`, `created_at`, `updated_at`
4. **Status Workflows**: Models include `status` field with defined state transitions
5. **CTG Integration**: Models include `correlation_id` for event lineage tracking

### **6.2 Domain Model Template**

For each business entity:

```markdown
### **§6.X EntityName - Business Description**

**Purpose**: [Single sentence describing business meaning]

**Business Rules:**
- Rule 1: [e.g., Orders cannot be modified after approval]
- Rule 2: [e.g., Total amount must equal sum of line items]
- Rule 3: [e.g., Customer must be active to create orders]

**Lifecycle States:**
```
[Draft] → [Submitted] → [Approved] → [In Progress] → [Completed]
   ↓           ↓             ↓
[Cancelled] [Rejected]  [On Hold]
```

**Fields:**

| Field | Type | Constraints | Business Purpose | Compliance |
|-------|------|-------------|------------------|------------|
| `id` | UUID | PK | Unique identifier | ISO 9001 §7.5 |
| `tenant_id` | CharField(255) | NOT NULL, indexed | Multi-tenant isolation | SEC-001 §4 |
| `order_number` | CharField(50) | UNIQUE per tenant | Human-readable ID | Business requirement |
| `customer_id` | CharField(255) | NOT NULL, indexed | Customer reference | Integration requirement |
| `status` | CharField(50) | Choices: Draft/Submitted/Approved/etc. | Workflow state | Process control |
| `total_amount` | Decimal(15,2) | >= 0 | Order total value | Financial control |
| `currency` | CharField(3) | ISO 4217 code | Currency denomination | Financial requirement |
| `due_date` | DateField | >= order_date | Delivery commitment | Customer requirement |
| `created_by` | CharField(255) | NOT NULL | Audit: User who created | SOX compliance |
| `created_at` | DateTimeField | auto_now_add | Audit: Creation timestamp | SOX compliance |
| `updated_by` | CharField(255) | NOT NULL | Audit: User who modified | SOX compliance |
| `updated_at` | DateTimeField | auto_now | Audit: Modification timestamp | SOX compliance |
| `correlation_id` | CharField(255) | NULL, indexed | CTG event lineage | CGS-1001 Clause 06 |

**Django Model:**
```python
class Order(models.Model):
    # Status choices
    STATUS_DRAFT = 'draft'
    STATUS_SUBMITTED = 'submitted'
    STATUS_APPROVED = 'approved'
    STATUS_IN_PROGRESS = 'in_progress'
    STATUS_COMPLETED = 'completed'
    STATUS_CANCELLED = 'cancelled'
    
    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_SUBMITTED, 'Submitted'),
        (STATUS_APPROVED, 'Approved'),
        (STATUS_IN_PROGRESS, 'In Progress'),
        (STATUS_COMPLETED, 'Completed'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.CharField(max_length=255, db_index=True)
    order_number = models.CharField(max_length=50)
    customer_id = models.CharField(max_length=255, db_index=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    due_date = models.DateField()
    
    # Audit fields
    created_by = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_by = models.CharField(max_length=255)
    updated_at = models.DateTimeField(auto_now=True)
    
    # CTG integration
    correlation_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)
    
    class Meta:
        db_table = 'domain_order'
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['tenant_id', 'order_number'], name='idx_order_tenant_number'),
            models.Index(fields=['tenant_id', 'status'], name='idx_order_tenant_status'),
            models.Index(fields=['customer_id'], name='idx_order_customer'),
        ]
        constraints = [
            models.CheckConstraint(
                check=Q(total_amount__gte=0),
                name='chk_order_total_positive'
            ),
            models.UniqueConstraint(
                fields=['tenant_id', 'order_number'],
                name='uniq_order_tenant_number'
            ),
        ]
    
    def __str__(self):
        return f"{self.order_number} - {self.status}"
    
    def can_transition_to(self, new_status):
        """Business rule: Validate status transitions"""
        allowed_transitions = {
            self.STATUS_DRAFT: [self.STATUS_SUBMITTED, self.STATUS_CANCELLED],
            self.STATUS_SUBMITTED: [self.STATUS_APPROVED, self.STATUS_REJECTED, self.STATUS_CANCELLED],
            self.STATUS_APPROVED: [self.STATUS_IN_PROGRESS, self.STATUS_CANCELLED],
            self.STATUS_IN_PROGRESS: [self.STATUS_COMPLETED, self.STATUS_ON_HOLD],
            self.STATUS_ON_HOLD: [self.STATUS_IN_PROGRESS, self.STATUS_CANCELLED],
        }
        return new_status in allowed_transitions.get(self.status, [])
```

**Relationships:**
- **Order → OrderLineItem** (1:N): Order contains multiple line items
- **Order → Customer** (N:1): Order references customer via customer_id
- **Order → Payment** (1:N): Order can have multiple payment transactions

**Business Rule Enforcement:**
```python
# Enforce in model clean() or serializer validation
def clean(self):
    # Rule: Cannot modify approved orders
    if self.pk and self.status == self.STATUS_APPROVED:
        if self.tracker.has_changed('total_amount'):
            raise ValidationError("Cannot modify approved order total")
    
    # Rule: Due date must be after order date
    if self.due_date < self.created_at.date():
        raise ValidationError("Due date must be after order date")
```
```

### **6.3 Entity Relationship Diagram**

Provide visual representation of domain model relationships:

```
┌─────────────────┐
│    Customer     │
│  (External Ref) │
└────────┬────────┘
         │
         │ 1:N
         ▼
┌─────────────────┐        ┌──────────────────┐
│      Order      │ 1:N    │  OrderLineItem   │
│ ──────────────  ├───────>│  ──────────────  │
│ order_number    │        │  line_number     │
│ customer_id     │        │  product_id      │
│ status          │        │  quantity        │
│ total_amount    │        │  unit_price      │
│ due_date        │        │  line_total      │
└────────┬────────┘        └──────────────────┘
         │
         │ 1:N
         ▼
┌─────────────────┐
│     Payment     │
│ ──────────────  │
│ payment_method  │
│ amount          │
│ payment_date    │
└─────────────────┘
```

---

## **7. BUSINESS WORKFLOW SPECIFICATIONS**

### **7.1 Workflow Documentation Pattern**

For each business workflow:

```markdown
### **§7.X Workflow: [Workflow Name]**

**Purpose**: [One-sentence business objective]

**Trigger**: [What initiates this workflow - user action, scheduled event, external system]

**Frequency**: [How often - Daily: 50 orders | Monthly: 1 close process]

**Participants:**
- **Role 1**: [Responsibilities in workflow]
- **Role 2**: [Responsibilities in workflow]
- **Role 3**: [Responsibilities in workflow]

**Prerequisites:**
- Prerequisite 1: [e.g., Customer must be active]
- Prerequisite 2: [e.g., Inventory must be available]

**Success Criteria:**
- Criterion 1: [e.g., Order approved within 2 hours]
- Criterion 2: [e.g., Zero data entry errors]

**Workflow Steps:**

**Step 1: [Step Name]**
- **Actor**: [Role performing step]
- **Action**: [What happens - create order, validate data, send notification]
- **Inputs**: [Data required - customer PO, product catalog]
- **Outputs**: [Data produced - order draft, validation results]
- **Business Rules**: [Constraints - minimum order quantity, credit limit check]
- **Decision Point**: [If applicable - Approve/Reject, Continue/Escalate]
- **Exception Handling**: [Error scenarios - invalid customer, out of stock]
- **SLA**: [Time constraint - 15 minutes]

**Step 2: [Step Name]**
[Repeat pattern]

**Workflow Diagram:**
```
User Action: Create Order
         ↓
[Step 1: Validate Customer]
    ✓ Valid → Continue
    ✗ Invalid → Reject with reason
         ↓
[Step 2: Check Inventory]
    ✓ Available → Continue
    ✗ Out of Stock → Notify procurement
         ↓
[Step 3: Calculate Pricing]
         ↓
[Step 4: Submit for Approval]
    → Manager Approval (if > $10k)
    → Auto-Approve (if < $10k)
         ↓
[Step 5: Generate Work Order]
         ↓
[Step 6: Notify Customer]
         ↓
Order In Progress
```

**Integration Points:**
- **Step 2**: Query ERP inventory via REST API
- **Step 3**: Apply pricing rules from pricing engine
- **Step 5**: Create work order in MES system
- **Step 6**: Send email via notification service

**Compliance Controls:**
- **SOX**: Segregation of duties (creator ≠ approver)
- **ISO 9001**: Order validation per procedure QP-001
- **GDPR**: Customer data handling per privacy policy

**Exceptions and Error Handling:**
| Exception | Detection | Recovery | Escalation |
|-----------|-----------|----------|------------|
| Invalid customer | Step 1 validation fails | Reject order, notify user | N/A - user corrects |
| Out of stock | Step 2 inventory check | Auto-notify procurement | Manager if critical order |
| Approval timeout | 24 hours no response | Escalate to supervisor | VP if >$100k order |
| System integration failure | API call error | Retry 3x with backoff | Incident to IT ops |

**Performance Targets:**
- End-to-end completion: 2 hours (p95)
- Step 1 validation: 30 seconds (p95)
- Step 4 approval decision: 4 hours (SLA)

**Audit Trail:**
Every step logs:
- Timestamp
- Actor (user or system)
- Action performed
- Decision rationale (if applicable)
- Correlation ID for CTG tracking
```

### **7.2 Process Flowchart Standards**

Use ASCII diagrams for simple workflows, link to detailed BPMN diagrams for complex processes:

**Simple Workflow (ASCII):**
```
Start → [Validate] → Decision?
                         ├─ Yes → [Process]
                         └─ No → [Reject] → End
                                    ↓
                              [Complete] → End
```

**Complex Workflow (Reference External):**
```markdown
**Detailed BPMN Diagram**: See `/docs/workflows/order_processing_bpmn.xml`

**Key Decision Points:**
- Approval routing based on order value thresholds
- Inventory allocation strategy (FIFO vs. specific lot)
- Payment terms calculation based on customer tier
```

---

## **8. BUSINESS LOGIC PRIMITIVES SPECIFICATION**

### **8.1 Domain-Specific Calculations**

**Purpose:**
Define pure functions implementing domain-specific business logic, calculations, and validations.

**Examples:**
- **Manufacturing**: BOM explosion, capacity calculation, lead time estimation
- **Healthcare**: Dosage calculation, adverse event severity scoring, patient eligibility
- **Financial**: Interest calculation, depreciation, variance analysis
- **Supply Chain**: Reorder point calculation, freight cost estimation, lead time variance

### **8.2 Business Logic Primitive Template**

For each business logic primitive:

```markdown
### **§8.X domain.calculation_name**

**Category**: [Calculation | Validation | Transformation | Analysis]

**Business Purpose**: [What business decision this supports]

**PRM-001 Compliance**: ✅ Pure function, no side effects

**InputSchema:**
```python
from pydantic import BaseModel, Field
from decimal import Decimal
from typing import List

class OrderPricingInput(BaseModel):
    tenant_id: str
    line_items: List[dict] = Field(..., description="Order line items with product_id, quantity, unit_price")
    customer_tier: str = Field(..., description="Customer tier: standard | preferred | vip")
    discount_codes: List[str] = Field(default_factory=list, description="Promotional discount codes")
    
    class Config:
        json_schema_extra = {
            "example": {
                "tenant_id": "tenant_001",
                "line_items": [
                    {"product_id": "P123", "quantity": 10, "unit_price": 25.00},
                    {"product_id": "P456", "quantity": 5, "unit_price": 50.00}
                ],
                "customer_tier": "preferred",
                "discount_codes": ["SUMMER2025"]
            }
        }
```

**OutputSchema:**
```python
class OrderPricingOutput(BaseModel):
    subtotal: Decimal = Field(..., description="Sum of line item totals")
    discount_amount: Decimal = Field(..., description="Total discount applied")
    discount_percentage: Decimal = Field(..., description="Effective discount rate")
    tax_amount: Decimal = Field(..., description="Calculated tax")
    total_amount: Decimal = Field(..., description="Final order total")
    pricing_breakdown: dict = Field(..., description="Detailed calculation steps")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Pricing confidence")
```

**Business Logic:**
```python
def calculate_order_pricing(input_data: OrderPricingInput) -> OrderPricingOutput:
    """
    Calculate order pricing with tier-based discounts and promotional codes.
    
    Business Rules:
    - Standard tier: 0% discount
    - Preferred tier: 10% discount
    - VIP tier: 20% discount
    - Promotional codes: Additional 5% (stackable)
    - Minimum order: $100 for discount eligibility
    
    Compliance: Pricing Policy PP-001 §4.2
    
    Args:
        input_data: Order pricing inputs
        
    Returns:
        OrderPricingOutput with calculated totals
    """
    # Calculate subtotal
    subtotal = Decimal('0.00')
    for item in input_data.line_items:
        line_total = Decimal(str(item['quantity'])) * Decimal(str(item['unit_price']))
        subtotal += line_total
    
    # Apply tier-based discount
    tier_discounts = {
        'standard': Decimal('0.00'),
        'preferred': Decimal('0.10'),
        'vip': Decimal('0.20')
    }
    tier_discount_rate = tier_discounts.get(input_data.customer_tier, Decimal('0.00'))
    
    # Apply promotional code discount
    promo_discount_rate = Decimal('0.05') if input_data.discount_codes else Decimal('0.00')
    
    # Calculate effective discount (stackable)
    effective_discount_rate = tier_discount_rate + promo_discount_rate
    
    # Minimum order check
    if subtotal < Decimal('100.00'):
        effective_discount_rate = Decimal('0.00')
    
    discount_amount = subtotal * effective_discount_rate
    
    # Calculate tax (example: 8% sales tax)
    taxable_amount = subtotal - discount_amount
    tax_rate = Decimal('0.08')
    tax_amount = taxable_amount * tax_rate
    
    # Calculate final total
    total_amount = subtotal - discount_amount + tax_amount
    
    # Pricing breakdown for audit
    pricing_breakdown = {
        "subtotal": float(subtotal),
        "tier_discount_rate": float(tier_discount_rate),
        "promo_discount_rate": float(promo_discount_rate),
        "effective_discount_rate": float(effective_discount_rate),
        "discount_amount": float(discount_amount),
        "taxable_amount": float(taxable_amount),
        "tax_rate": float(tax_rate),
        "tax_amount": float(tax_amount),
        "total_amount": float(total_amount)
    }
    
    # Confidence: High for standard calculations
    confidence = 0.95
    
    return OrderPricingOutput(
        subtotal=subtotal,
        discount_amount=discount_amount,
        discount_percentage=effective_discount_rate * 100,
        tax_amount=tax_amount,
        total_amount=total_amount,
        pricing_breakdown=pricing_breakdown,
        confidence=confidence
    )
```

**Test Cases:**
```python
def test_order_pricing_standard_tier():
    """Test pricing for standard tier customer"""
    input_data = OrderPricingInput(
        tenant_id="test",
        line_items=[{"product_id": "P1", "quantity": 10, "unit_price": 25.00}],
        customer_tier="standard"
    )
    output = calculate_order_pricing(input_data)
    assert output.subtotal == Decimal('250.00')
    assert output.discount_amount == Decimal('0.00')
    assert output.total_amount == Decimal('270.00')  # 250 + 8% tax

def test_order_pricing_vip_tier_with_promo():
    """Test pricing for VIP tier with promotional code"""
    input_data = OrderPricingInput(
        tenant_id="test",
        line_items=[{"product_id": "P1", "quantity": 10, "unit_price": 25.00}],
        customer_tier="vip",
        discount_codes=["SUMMER2025"]
    )
    output = calculate_order_pricing(input_data)
    assert output.subtotal == Decimal('250.00')
    assert output.discount_percentage == Decimal('25.00')  # 20% tier + 5% promo
    assert output.discount_amount == Decimal('62.50')
    # Total: (250 - 62.50) * 1.08 = 202.50
```
```

---

## **9. WORKFLOW REFLEXES SPECIFICATION**

### **9.1 End-to-End Workflow Orchestration**

**Purpose:**
Define reflex families implementing complete business workflows via event-driven coordination.

**Pattern:**
Each workflow step is a reflex:
- **Trigger**: Business event from previous step
- **Condition**: Business rules determining execution
- **Action**: Business logic primitive
- **Next Emission**: Event triggering next step

### **9.2 Workflow Reflex Family Template**

For each workflow:

```markdown
### **§9.X Reflex Family: [Workflow Name]**

**Business Process**: [End-to-end workflow description]

**Workflow Steps:**
1. Step 1 Name (Reflex 1)
2. Step 2 Name (Reflex 2)
3. Step 3 Name (Reflex 3)
...

**Event Flow:**
```
order.created
    ↓ (Reflex 1: Validate Customer)
order.customer_validated
    ↓ (Reflex 2: Check Inventory)
order.inventory_checked
    ↓ (Reflex 3: Calculate Pricing)
order.priced
    ↓ (Reflex 4: Submit Approval)
order.approval_requested
    ↓ (Reflex 5: Process Approval)
order.approved
    ↓ (Reflex 6: Generate Work Order)
order.work_order_created
    ↓ (Reflex 7: Notify Customer)
order.customer_notified
    ↓
order.completed
```

**Reflex 1: Validate Customer**
```python
Reflex.objects.create(
    name="order.validate_customer",
    trigger_event="order.created",
    condition={
        "and": [
            {"var": "payload.customer_id"},
            {"==": [{"var": "payload.status"}, "draft"]}
        ]
    },
    action="domain.validate_customer",
    payload_schema={
        "tenant_id": "{{ event.tenant_id }}",
        "customer_id": "{{ event.payload.customer_id }}",
        "order_id": "{{ event.payload.order_id }}"
    },
    next_emission="order.customer_validated",
    confidence=0.90,
    enabled=True
)
```

**Reflex 2: Check Inventory**
```python
Reflex.objects.create(
    name="order.check_inventory",
    trigger_event="order.customer_validated",
    condition={
        "==": [{"var": "payload.validation_result"}, "valid"]
    },
    action="domain.check_inventory_availability",
    payload_schema={
        "tenant_id": "{{ event.tenant_id }}",
        "order_id": "{{ event.payload.order_id }}",
        "line_items": "{{ event.payload.line_items }}"
    },
    next_emission="order.inventory_checked",
    confidence=0.85,
    enabled=True
)
```

**Reflex 3: Calculate Pricing**
[Continue pattern for all reflexes]

**Exception Handling Reflexes:**

**Reflex E1: Handle Customer Validation Failure**
```python
Reflex.objects.create(
    name="order.handle_invalid_customer",
    trigger_event="order.customer_validated",
    condition={
        "==": [{"var": "payload.validation_result"}, "invalid"]
    },
    action="domain.reject_order",
    payload_schema={
        "tenant_id": "{{ event.tenant_id }}",
        "order_id": "{{ event.payload.order_id }}",
        "rejection_reason": "{{ event.payload.validation_errors }}"
    },
    next_emission="order.rejected",
    confidence=0.95,
    enabled=True
)
```

**Reflex E2: Handle Out of Stock**
```python
Reflex.objects.create(
    name="order.handle_out_of_stock",
    trigger_event="order.inventory_checked",
    condition={
        "==": [{"var": "payload.inventory_available"}, false]
    },
    action="domain.notify_procurement",
    payload_schema={
        "tenant_id": "{{ event.tenant_id }}",
        "order_id": "{{ event.payload.order_id }}",
        "out_of_stock_items": "{{ event.payload.unavailable_items }}"
    },
    next_emission="procurement.notification_sent",
    confidence=0.85,
    enabled=True
)
```

**Confidence Propagation:**
- Initial reflex confidence: 0.90
- Bayesian update after each successful execution
- Confidence decay for reflexes not executed in >30 days
- Escalation trigger if confidence drops below 0.70

**Performance Targets:**
- End-to-end workflow: 2 hours (p95)
- Individual reflex execution: <5 seconds (p95)
- Event cascade latency: <100ms between steps

**Monitoring:**
- Workflow completion rate: ≥95%
- Reflex execution success rate: ≥98%
- Exception handling coverage: 100% (no unhandled failures)
```

---

## **10. COMPLIANCE FRAMEWORK SPECIFICATION**

### **10.1 Regulatory Requirements Mapping**

**Purpose:**
Map domain workflows to regulatory controls demonstrating compliance.

**Template:**

```markdown
### **§10.X Compliance Framework: [Regulation Name]**

**Regulation**: [FDA 21 CFR Part 11 | ISO 9001:2015 | SOX | GDPR | HIPAA]

**Applicability**: [Which workflows/data this regulation governs]

**Control Mapping:**

| Control ID | Control Requirement | Implementation | Evidence | Validation |
|------------|---------------------|----------------|----------|------------|
| 21CFR11.10(a) | Closed system validation | Pre-commit hooks validate code | CI/CD logs | Automated |
| 21CFR11.10(c) | Authority checks | RBAC enforces permissions | User role audit | Manual review |
| 21CFR11.10(d) | Device checks | Session timeout after 15 min | Auth logs | Automated |
| 21CFR11.10(e) | Audit trail | EventTrace logs all actions | CTG database | Automated |
| 21CFR11.50 | Electronic signatures | Digital signatures on documents | Binder sign records | Automated |
| 21CFR11.70 | Signature uniqueness | UUID-based signature IDs | Signature table | Automated |

**Evidence Artifacts:**
- Audit trail: EventTrace table with correlation_id linking
- Electronic signatures: Binder signature records with hash verification
- Access control: Role assignment logs and permission matrix
- Validation documentation: Test reports and validation protocols

**Audit Procedures:**
1. Query EventTrace for workflow events in date range
2. Verify all critical actions have electronic signatures
3. Validate role-based access controls via permission audit
4. Review exception handling and error logs

**Compliance Testing:**
```python
@pytest.mark.compliance
class TestFDA21CFRPart11Compliance:
    """Validate FDA 21 CFR Part 11 compliance"""
    
    def test_audit_trail_completeness(self, tenant_id):
        """Test all workflow steps are logged"""
        # Create and complete order
        order = create_order(tenant_id)
        complete_order_workflow(order)
        
        # Verify audit trail
        traces = EventTrace.objects.filter(
            tenant_id=tenant_id,
            correlation_id=order.correlation_id
        )
        
        # Must have events for each workflow step
        required_events = [
            'order.created',
            'order.customer_validated',
            'order.inventory_checked',
            'order.priced',
            'order.approved',
            'order.completed'
        ]
        
        logged_events = [t.event_name for t in traces]
        for event in required_events:
            assert event in logged_events, f"Missing audit trail for {event}"
    
    def test_electronic_signature_required(self, tenant_id):
        """Test critical actions require electronic signature"""
        order = create_order(tenant_id, total_amount=150000)
        
        # Approval requires signature
        with pytest.raises(ValidationError, match="Electronic signature required"):
            approve_order(order, signed=False)
        
        # With signature, succeeds
        approve_order(order, signed=True, signature_reason="Approved per policy")
        
        # Verify signature record
        signature = ElectronicSignature.objects.filter(
            tenant_id=tenant_id,
            entity_id=order.id
        ).first()
        assert signature is not None
        assert signature.signature_meaning == "Approval"
```
```

---

## **11. INTEGRATION SPECIFICATIONS**

### **11.1 External System Integration Template**

For each external system:

```markdown
### **§11.X Integration: [System Name]**

**System**: [ERP: SAP | CRM: Salesforce | MES: Wonderware | LIMS: LabWare]

**Purpose**: [What data/functionality is integrated]

**Integration Pattern**: [REST API | SOAP Web Service | File-based | Event-driven]

**Authentication**: [OAuth 2.0 | API Key | SAML | Certificate]

**API Contract:**

**Endpoint 1: [Operation Name]**
- **Method**: GET | POST | PUT | DELETE
- **URL**: `/api/v1/resource`
- **Request Schema:**
```json
{
    "field1": "string",
    "field2": "integer",
    "nested_object": {
        "field3": "date"
    }
}
```
- **Response Schema:**
```json
{
    "status": "success",
    "data": {
        "result_field": "value"
    },
    "metadata": {
        "timestamp": "ISO8601",
        "correlation_id": "UUID"
    }
}
```
- **Error Handling:**
    - 400 Bad Request: Invalid input data
    - 401 Unauthorized: Invalid credentials
    - 404 Not Found: Resource does not exist
    - 429 Too Many Requests: Rate limit exceeded
    - 500 Internal Server Error: System error

**Data Mapping:**

| Synara Field | External System Field | Transformation | Notes |
|--------------|----------------------|----------------|-------|
| order.order_number | SAP_ORDER.VBELN | Direct | 10-character alphanumeric |
| order.customer_id | SAP_CUSTOMER.KUNNR | Direct | 10-character numeric |
| order.total_amount | SAP_ORDER.NETWR | Currency conversion if needed | SAP stores in cents |
| order.due_date | SAP_ORDER.EDATU | Date format: YYYYMMDD → YYYY-MM-DD | Time zone: UTC |

**Integration Primitive:**
```python
@PrimitiveRegistry.register(
    name="integration.sap.create_order",
    input_schema=SAPOrderInput,
    output_schema=SAPOrderOutput
)
def create_sap_order(input_data: SAPOrderInput) -> SAPOrderOutput:
    """
    Create order in SAP ERP system via REST API.
    
    Integration: SAP S/4HANA Cloud API
    Authentication: OAuth 2.0 client credentials
    Endpoint: POST /API_SALES_ORDER_SRV/A_SalesOrder
    
    Args:
        input_data: Order data to create in SAP
        
    Returns:
        SAP order number and creation status
        
    Raises:
        IntegrationError: If API call fails
    """
    # Get OAuth token
    token = get_sap_oauth_token(input_data.tenant_id)
    
    # Transform Synara order to SAP format
    sap_payload = {
        "SalesOrderType": "OR",
        "SalesOrganization": "1000",
        "DistributionChannel": "10",
        "OrganizationDivision": "00",
        "SoldToParty": input_data.customer_id,
        "PurchaseOrderByCustomer": input_data.order_number,
        "RequestedDeliveryDate": input_data.due_date.strftime("%Y%m%d"),
        "to_Item": [
            {
                "Material": item["product_id"],
                "RequestedQuantity": item["quantity"],
                "RequestedQuantityUnit": item["unit"]
            }
            for item in input_data.line_items
        ]
    }
    
    # Call SAP API
    response = requests.post(
        f"{SAP_BASE_URL}/API_SALES_ORDER_SRV/A_SalesOrder",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        json=sap_payload,
        timeout=30
    )
    
    if response.status_code == 201:
        sap_order_number = response.json()["d"]["SalesOrder"]
        return SAPOrderOutput(
            success=True,
            sap_order_number=sap_order_number,
            message="Order created successfully",
            confidence=0.95
        )
    else:
        raise IntegrationError(f"SAP API error: {response.status_code} - {response.text}")
```

**Integration Reflex:**
```python
Reflex.objects.create(
    name="order.sync_to_sap",
    trigger_event="order.approved",
    condition={
        "==": [{"var": "payload.requires_sap_sync"}, true]
    },
    action="integration.sap.create_order",
    payload_schema={
        "tenant_id": "{{ event.tenant_id }}",
        "order_number": "{{ event.payload.order_number }}",
        "customer_id": "{{ event.payload.customer_id }}",
        "line_items": "{{ event.payload.line_items }}",
        "due_date": "{{ event.payload.due_date }}"
    },
    next_emission="order.sap_synced",
    confidence=0.85,
    enabled=True
)
```

**Error Handling:**
- **Retry Policy**: 3 attempts with exponential backoff (1s, 2s, 4s)
- **Circuit Breaker**: Open after 5 consecutive failures, half-open after 60s
- **Fallback**: Queue for manual processing if all retries fail
- **Alerting**: Notify ops team if circuit breaker opens

**Testing:**
```python
@pytest.mark.integration
class TestSAPIntegration:
    """Test SAP ERP integration"""
    
    @pytest.fixture
    def mock_sap_api(self, requests_mock):
        """Mock SAP API responses"""
        requests_mock.post(
            f"{SAP_BASE_URL}/API_SALES_ORDER_SRV/A_SalesOrder",
            json={"d": {"SalesOrder": "1234567890"}},
            status_code=201
        )
    
    def test_create_sap_order_success(self, mock_sap_api, tenant_id):
        """Test successful SAP order creation"""
        input_data = SAPOrderInput(
            tenant_id=tenant_id,
            order_number="ORD-001",
            customer_id="CUST-123",
            line_items=[{"product_id": "MAT-001", "quantity": 10, "unit": "EA"}],
            due_date=date.today() + timedelta(days=7)
        )
        
        output = create_sap_order(input_data)
        
        assert output.success is True
        assert output.sap_order_number == "1234567890"
        assert output.confidence >= 0.85
```
```

---

## **12. DATA MIGRATION STRATEGY**

### **12.1 Legacy Data Transfer Plan**

**Purpose:**
Define systematic approach for migrating existing business data from legacy systems into Synara.

**Template:**

```markdown
### **§12.X Data Migration: [Source System]**

**Source System**: [Legacy ERP | Spreadsheets | Access Database]

**Data Volume:**
- Orders: 50,000 records (last 2 years)
- Customers: 5,000 active, 15,000 inactive
- Products: 10,000 SKUs
- Transactions: 500,000 records

**Migration Strategy**: [Big Bang | Phased | Parallel Run]

**Data Extraction:**

**Extraction Method**: [Database dump | API export | CSV export]

**Extraction Schedule:**
- Phase 1: Master data (customers, products) - Week 1
- Phase 2: Historical orders (completed) - Week 2
- Phase 3: Active orders (in progress) - Week 3
- Phase 4: Transactional data (payments, shipments) - Week 4

**Data Mapping:**

| Source Field | Target Model | Transformation | Validation | Notes |
|--------------|--------------|----------------|------------|-------|
| CUSTNO | Customer.customer_id | Pad with zeros to 10 chars | Check uniqueness | Primary customer ID |
| CUSTNAME | Customer.name | Trim whitespace, title case | Max 255 chars | Full name |
| ORDERNO | Order.order_number | Format: ORD-{ORDERNO} | Unique per tenant | Add prefix |
| ORDDATE | Order.created_at | Parse: MM/DD/YYYY → ISO8601 | Date validation | Convert timezone to UTC |
| ORDAMT | Order.total_amount | Decimal(15,2) | Must be >= 0 | Already in USD |
| STATUS | Order.status | Map: O→approved, C→completed, X→cancelled | Must be valid status | Status mapping |

**Data Validation Rules:**
1. **Referential Integrity**: All order.customer_id must exist in Customer table
2. **Date Logic**: order.due_date must be >= order.created_at
3. **Amount Logic**: order.total_amount must equal sum of line items
4. **Status Logic**: Completed orders must have completion_date
5. **Tenant Assignment**: All migrated records assigned to customer-specific tenant_id

**Migration Scripts:**
```python
# scripts/migrate_orders.py
import csv
from datetime import datetime
from decimal import Decimal
from domain.models import Order, Customer

def migrate_orders_from_csv(filepath, tenant_id):
    """
    Migrate orders from legacy CSV export.
    
    Args:
        filepath: Path to CSV file
        tenant_id: Target tenant for migrated data
        
    Returns:
        Migration statistics
    """
    stats = {
        'total': 0,
        'success': 0,
        'failed': 0,
        'errors': []
    }
    
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            stats['total'] += 1
            
            try:
                # Validate customer exists
                customer_id = row['CUSTNO'].zfill(10)
                if not Customer.objects.filter(tenant_id=tenant_id, customer_id=customer_id).exists():
                    raise ValueError(f"Customer {customer_id} not found")
                
                # Map status
                status_map = {
                    'O': Order.STATUS_APPROVED,
                    'C': Order.STATUS_COMPLETED,
                    'X': Order.STATUS_CANCELLED
                }
                status = status_map.get(row['STATUS'], Order.STATUS_DRAFT)
                
                # Create order
                order = Order.objects.create(
                    tenant_id=tenant_id,
                    order_number=f"ORD-{row['ORDERNO']}",
                    customer_id=customer_id,
                    status=status,
                    total_amount=Decimal(row['ORDAMT']),
                    due_date=datetime.strptime(row['DUEDATE'], '%m/%d/%Y').date(),
                    created_at=datetime.strptime(row['ORDDATE'], '%m/%d/%Y'),
                    created_by='migration_script',
                    updated_by='migration_script'
                )
                
                stats['success'] += 1
                
            except Exception as e:
                stats['failed'] += 1
                stats['errors'].append({
                    'row': row,
                    'error': str(e)
                })
    
    return stats

# Run migration
stats = migrate_orders_from_csv('/data/legacy_orders.csv', 'customer_001')
print(f"Migrated {stats['success']}/{stats['total']} orders")
if stats['failed'] > 0:
    print(f"Failed: {stats['failed']} orders")
    with open('/data/migration_errors.log', 'w') as f:
        for error in stats['errors']:
            f.write(f"{error}\n")
```

**Reconciliation:**
```python
def reconcile_migrated_data(tenant_id):
    """
    Validate migrated data matches source system.
    
    Reconciliation Checks:
    1. Record counts match
    2. Total amounts match
    3. No orphaned records
    4. Status distribution matches
    """
    # Check 1: Record counts
    source_count = get_legacy_order_count()
    target_count = Order.objects.filter(tenant_id=tenant_id).count()
    assert source_count == target_count, f"Count mismatch: {source_count} vs {target_count}"
    
    # Check 2: Total amounts
    source_total = get_legacy_total_amount()
    target_total = Order.objects.filter(tenant_id=tenant_id).aggregate(Sum('total_amount'))['total_amount__sum']
    assert abs(source_total - target_total) < Decimal('0.01'), f"Amount mismatch: {source_total} vs {target_total}"
    
    # Check 3: Referential integrity
    orphaned_orders = Order.objects.filter(
        tenant_id=tenant_id
    ).exclude(
        customer_id__in=Customer.objects.filter(tenant_id=tenant_id).values_list('customer_id', flat=True)
    )
    assert orphaned_orders.count() == 0, f"Found {orphaned_orders.count()} orphaned orders"
    
    print("✅ Reconciliation passed")
```

**Rollback Plan:**
```sql
-- Rollback migration for tenant
BEGIN;

DELETE FROM domain_orderlineitem WHERE order_id IN (
    SELECT id FROM domain_order WHERE tenant_id = 'customer_001' AND created_by = 'migration_script'
);

DELETE FROM domain_order WHERE tenant_id = 'customer_001' AND created_by = 'migration_script';

DELETE FROM domain_customer WHERE tenant_id = 'customer_001' AND created_by = 'migration_script';

COMMIT;
```
```

---

## **13. USER ROLES AND PERMISSIONS**

### **13.1 Role-Based Access Control (RBAC)**

**Purpose:**
Define user roles and their permissions within domain workflows.

**Template:**

```markdown
### **§13.X RBAC: [Domain] Roles**

**Role Hierarchy:**
```
Administrator
    ├── Manager
    │   ├── Supervisor
    │   │   └── Operator
    │   └── Specialist
    └── Auditor (read-only)
```

**Role Definitions:**

**Role: Order Entry Clerk**
- **Purpose**: Create and edit draft orders
- **Permissions**:
    - ✅ Create orders (status: draft)
    - ✅ Edit draft orders
    - ✅ View own orders
    - ❌ Submit orders for approval
    - ❌ Approve orders
    - ❌ View other users' orders

**Role: Order Supervisor**
- **Purpose**: Review and approve orders
- **Permissions**:
    - ✅ View all orders
    - ✅ Submit orders for approval
    - ✅ Approve orders < $10,000
    - ✅ Reject orders with comments
    - ❌ Approve orders >= $10,000
    - ❌ Delete completed orders

**Role: Order Manager**
- **Purpose**: Oversee order processing and handle exceptions
- **Permissions**:
    - ✅ All Supervisor permissions
    - ✅ Approve orders >= $10,000
    - ✅ Cancel approved orders (with reason)
    - ✅ Override pricing (with justification)
    - ✅ View financial reports

**Permission Matrix:**

| Permission | Entry Clerk | Supervisor | Manager | Administrator |
|-----------|-------------|-----------|---------|---------------|
| order.create | ✅ | ✅ | ✅ | ✅ |
| order.view_own | ✅ | ✅ | ✅ | ✅ |
| order.view_all | ❌ | ✅ | ✅ | ✅ |
| order.edit_draft | ✅ | ✅ | ✅ | ✅ |
| order.submit | ❌ | ✅ | ✅ | ✅ |
| order.approve_standard | ❌ | ✅ | ✅ | ✅ |
| order.approve_large | ❌ | ❌ | ✅ | ✅ |
| order.cancel | ❌ | ❌ | ✅ | ✅ |
| order.override_price | ❌ | ❌ | ✅ | ✅ |
| order.delete | ❌ | ❌ | ❌ | ✅ |

**Implementation:**
```python
# Permission enforcement via Django permissions
from django.contrib.auth.models import Permission

# Create permissions
Permission.objects.create(
    codename='approve_standard_order',
    name='Can approve orders < $10k',
    content_type=ContentType.objects.get_for_model(Order)
)

Permission.objects.create(
    codename='approve_large_order',
    name='Can approve orders >= $10k',
    content_type=ContentType.objects.get_for_model(Order)
)

# Check permissions in view
def approve_order(request, order_id):
    order = Order.objects.get(pk=order_id)
    
    # Permission check based on order amount
    if order.total_amount >= 10000:
        if not request.user.has_perm('domain.approve_large_order'):
            raise PermissionDenied("Requires Manager approval for orders >= $10k")
    else:
        if not request.user.has_perm('domain.approve_standard_order'):
            raise PermissionDenied("Requires Supervisor approval")
    
    # Approve order
    order.status = Order.STATUS_APPROVED
    order.approved_by = request.user.username
    order.approved_at = timezone.now()
    order.save()
```

**Segregation of Duties (SOD):**
- Creator cannot approve own orders (SOX compliance)
- Approver cannot modify approved orders (audit integrity)
- Auditor role has read-only access (independence)
```

---

## **14. REPORTING AND ANALYTICS**

### **14.1 Business Intelligence Requirements**

**Purpose:**
Define dashboard and report specifications for business stakeholders.

**Template:**

```markdown
### **§14.X Dashboard: [Dashboard Name]**

**Purpose**: [What business questions this answers]

**Audience**: [Executive | Manager | Operator | Auditor]

**Refresh Frequency**: [Real-time | Hourly | Daily | Weekly]

**Data Sources**:
- Domain models: Order, Customer, OrderLineItem
- External systems: SAP order status, inventory levels
- Calculated metrics: From MAT-101 primitives

**Key Performance Indicators (KPIs):**

**KPI 1: Order Processing Time**
- **Definition**: Average time from order.created to order.completed
- **Formula**: `AVG(completed_at - created_at) WHERE status = 'completed'`
- **Target**: < 2 hours (p95)
- **Alert Threshold**: > 4 hours (p95)
- **Visualization**: Line chart with trend, moving average

**KPI 2: Order Approval Rate**
- **Definition**: Percentage of submitted orders approved vs rejected
- **Formula**: `(COUNT WHERE status='approved') / (COUNT WHERE status IN ('approved','rejected')) * 100`
- **Target**: > 95%
- **Alert Threshold**: < 90%
- **Visualization**: Gauge chart with color bands (green: >95%, yellow: 90-95%, red: <90%)

**KPI 3: Revenue Pipeline**
- **Definition**: Total value of approved orders not yet completed
- **Formula**: `SUM(total_amount) WHERE status IN ('approved', 'in_progress')`
- **Target**: N/A (informational)
- **Visualization**: Bar chart by customer tier, stacked by status

**Dashboard Layout:**
```
┌─────────────────────────────────────────────────────────┐
│  Order Processing Dashboard - Last 30 Days              │
├─────────────────────┬───────────────────────────────────┤
│  Order Processing   │   Order Approval Rate             │
│  Time (p95)         │                                   │
│  1.8 hours ✅       │   [====96%====] ✅                │
│  Target: < 2 hrs    │   Target: > 95%                   │
├─────────────────────┴───────────────────────────────────┤
│  Revenue Pipeline by Status                             │
│  ┌──────────────────────────────────────────────────┐  │
│  │ Approved: $450k ████████                         │  │
│  │ In Progress: $320k ██████                        │  │
│  └──────────────────────────────────────────────────┘  │
├─────────────────────────────────────────────────────────┤
│  Orders by Customer Tier (Last 7 Days)                  │
│  ┌──────────────────────────────────────────────────┐  │
│  │ VIP: 45 ██████████████                           │  │
│  │ Preferred: 120 ███████████████████████████       │  │
│  │ Standard: 230 ████████████████████████████████   │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

**Implementation:**
```python
# Dashboard data API endpoint
from django.db.models import Avg, Count, Sum, Q, F
from django.db.models.functions import TruncDate
from datetime import timedelta
from django.utils import timezone

def get_order_dashboard_data(tenant_id, days=30):
    """
    Generate dashboard data for order processing metrics.
    
    Args:
        tenant_id: Tenant identifier
        days: Historical period (default 30 days)
        
    Returns:
        Dictionary with KPI values and visualization data
    """
    start_date = timezone.now() - timedelta(days=days)
    
    orders = Order.objects.filter(
        tenant_id=tenant_id,
        created_at__gte=start_date
    )
    
    # KPI 1: Order Processing Time
    completed_orders = orders.filter(status=Order.STATUS_COMPLETED)
    processing_times = [
        (o.updated_at - o.created_at).total_seconds() / 3600  # hours
        for o in completed_orders
    ]
    processing_time_p95 = np.percentile(processing_times, 95) if processing_times else 0
    
    # KPI 2: Order Approval Rate
    decided_orders = orders.filter(status__in=[Order.STATUS_APPROVED, Order.STATUS_REJECTED])
    approved_orders = decided_orders.filter(status=Order.STATUS_APPROVED)
    approval_rate = (approved_orders.count() / decided_orders.count() * 100) if decided_orders.count() > 0 else 0
    
    # KPI 3: Revenue Pipeline
    pipeline_orders = orders.filter(status__in=[Order.STATUS_APPROVED, Order.STATUS_IN_PROGRESS])
    pipeline_by_status = pipeline_orders.values('status').annotate(
        total=Sum('total_amount'),
        count=Count('id')
    )
    
    # Orders by customer tier (last 7 days)
    recent_orders = orders.filter(created_at__gte=timezone.now() - timedelta(days=7))
    orders_by_tier = recent_orders.values('customer_tier').annotate(
        count=Count('id')
    ).order_by('-count')
    
    return {
        'processing_time_p95': processing_time_p95,
        'processing_time_target': 2.0,
        'processing_time_alert': processing_time_p95 > 4.0,
        'approval_rate': approval_rate,
        'approval_rate_target': 95.0,
        'approval_rate_alert': approval_rate < 90.0,
        'pipeline_by_status': list(pipeline_by_status),
        'orders_by_tier': list(orders_by_tier),
        'timestamp': timezone.now().isoformat()
    }
```
```

---

## **15. TRAINING AND ADOPTION**

### **15.1 User Training Curriculum**

**Purpose:**
Define training program for successful user adoption.

**Template:**

```markdown
### **§15.X Training Program: [Domain] Users**

**Training Objectives:**
- Users can independently create and process orders
- Users understand business rules and validation requirements
- Users can handle exceptions and escalations
- Users achieve 95%+ accuracy in first month

**Training Audience:**

**Cohort 1: Order Entry Clerks**
- Size: 15 users
- Current System: Excel spreadsheets + email
- Technical Proficiency: Basic computer skills
- Training Duration: 4 hours

**Cohort 2: Order Supervisors**
- Size: 5 users
- Current System: Manual approval via email
- Technical Proficiency: Intermediate
- Training Duration: 6 hours

**Training Curriculum:**

**Module 1: System Overview (30 minutes)**
- Synara cognitive OS introduction
- Order processing workflow overview
- Key benefits vs current state
- Q&A

**Module 2: Creating Orders (60 minutes)**
- Login and navigation
- Order creation form
- Customer search and selection
- Product catalog and inventory check
- Pricing calculation
- Validation rules and error handling
- Saving draft orders
- **Hands-On Exercise**: Create 3 sample orders

**Module 3: Submitting for Approval (45 minutes)**
- Review draft order
- Submit for approval
- Track approval status
- Handle rejection scenarios
- **Hands-On Exercise**: Submit and track orders

**Module 4: Approval Process (Supervisors Only) (60 minutes)**
- Approval queue navigation
- Order review criteria
- Approval vs rejection decision
- Adding approval comments
- Escalation to manager
- **Hands-On Exercise**: Approve 5 sample orders

**Module 5: Exception Handling (45 minutes)**
- Out of stock scenarios
- Credit limit exceeded
- Invalid customer data
- System integration failures
- Escalation procedures
- **Hands-On Exercise**: Handle 3 exception scenarios

**Training Delivery:**

**Week 1: Preparation**
- Create training environment (copy of production with test data)
- Prepare training materials (slide decks, quick reference guides)
- Schedule training sessions
- Send calendar invites with pre-work (15-minute intro video)

**Week 2: Training Sessions**
- Monday: Order Entry Clerks Cohort 1 (7 users)
- Tuesday: Order Entry Clerks Cohort 2 (8 users)
- Wednesday: Order Supervisors (5 users)
- Thursday: Make-up session + office hours
- Friday: Feedback collection and assessment

**Week 3: Go-Live Support**
- On-site support for first 3 days
- Daily stand-up to address questions
- Monitor system usage and error patterns
- Collect user feedback

**Week 4: Follow-Up**
- Assessment: Users complete 10 test scenarios
- Success criteria: >90% accuracy
- Remedial training for users not meeting criteria
- Update training materials based on feedback

**Training Materials:**
- Slide deck with screenshots
- Quick reference guide (1-page PDF)
- Video recordings of each module
- FAQ document
- Test scenarios with answer key

**Change Management:**
- Executive sponsor: VP Operations
- Change champions: 2 power users per cohort
- Communication plan: Weekly emails + team meetings
- Incentives: Recognition for early adopters achieving 100% accuracy
```

---

## **16. ANTI-PATTERNS**

### **16.1 Domain Implementation Anti-Patterns**

**❌ WRONG: Business logic in views**
```python
# DON'T: Implement business logic directly in Django views
def create_order_view(request):
    # FORBIDDEN: Business logic scattered across views
    order = Order.objects.create(...)
    
    # Calculate pricing inline
    subtotal = sum(item.quantity * item.unit_price for item in line_items)
    discount = subtotal * 0.10 if customer.tier == 'preferred' else 0
    total = subtotal - discount + (subtotal - discount) * 0.08
    
    order.total_amount = total
    order.save()
    
    # Send email inline
    send_mail("Order Created", f"Order {order.order_number} created", ...)
```

**✅ CORRECT: Business logic in primitives**
```python
# DO: Encapsulate business logic in primitives
def create_order_view(request):
    # Create order
    order = Order.objects.create(...)
    
    # Calculate pricing via primitive
    pricing_output = calculate_order_pricing(PrimitiveInput(...))
    order.total_amount = pricing_output.total_amount
    order.save()
    
    # Emit event for reflex handling
    publish_event({
        "event_name": "order.created",
        "payload": {"order_id": str(order.id)}
    })
    
    # Reflex handles notification
```

---

**❌ WRONG: Hardcoded workflow logic**
```python
# DON'T: Hardcode workflow steps in single function
def process_order(order_id):
    order = Order.objects.get(pk=order_id)
    
    # Step 1: Validate
    if not validate_customer(order.customer_id):
        order.status = 'rejected'
        order.save()
        return
    
    # Step 2: Check inventory
    if not check_inventory(order.line_items):
        notify_procurement(order)
        return
    
    # Step 3: Calculate pricing
    pricing = calculate_pricing(order)
    order.total_amount = pricing['total']
    order.save()
    
    # ... many more steps
```

**✅ CORRECT: Event-driven reflex orchestration**
```python
# DO: Define workflow via reflex chain
# Reflex 1: Validate Customer
Reflex(trigger="order.created", action="validate_customer", next_emission="order.validated")

# Reflex 2: Check Inventory
Reflex(trigger="order.validated", action="check_inventory", next_emission="order.inventory_checked")

# Reflex 3: Calculate Pricing
Reflex(trigger="order.inventory_checked", action="calculate_pricing", next_emission="order.priced")
```

---

**❌ WRONG: Missing tenant isolation**
```python
# DON'T: Query without tenant_id filter
def get_customer_orders(customer_id):
    # FORBIDDEN: No tenant_id filter
    return Order.objects.filter(customer_id=customer_id)
```

**✅ CORRECT: Tenant-aware queries**
```python
# DO: Always filter by tenant_id
def get_customer_orders(tenant_id, customer_id):
    return Order.objects.filter(
        tenant_id=tenant_id,
        customer_id=customer_id
    )
```

---

**❌ WRONG: No audit trail**
```python
# DON'T: Modify records without tracking who/when
def approve_order(order_id):
    order = Order.objects.get(pk=order_id)
    order.status = 'approved'
    order.save()  # No audit fields updated
```

**✅ CORRECT: Complete audit trail**
```python
# DO: Track all changes with user and timestamp
def approve_order(order_id, user):
    order = Order.objects.get(pk=order_id)
    order.status = Order.STATUS_APPROVED
    order.approved_by = user.username
    order.approved_at = timezone.now()
    order.updated_by = user.username
    order.save()
    
    # Emit audit event
    publish_event({
        "event_name": "order.approved",
        "correlation_id": order.correlation_id,
        "payload": {
            "order_id": str(order.id),
            "approved_by": user.username
        }
    })
```

---

## **17. MIGRATION PATH**

[Similar structure to SPEC-001 §13, but focused on business process adoption]

---

## **18. ACCEPTANCE CRITERIA**

### **18.1 Business Success Metrics**

**Domain implementation is considered SUCCESSFUL when:**
- [ ] All key workflows automated (0% manual processing)
- [ ] User adoption rate ≥90% within 30 days
- [ ] Order processing time reduced by ≥80% vs current state
- [ ] Error rate <1% (vs 5% current)
- [ ] User satisfaction score ≥4.0/5.0
- [ ] Compliance audit findings reduced to 0
- [ ] ROI achieved within 12 months (cost savings > implementation cost)

### **18.2 Technical Quality Gates**

**Implementation is considered PRODUCTION-READY when:**
- [ ] All domain models include tenant_id, audit fields, correlation_id
- [ ] All workflows orchestrated via reflex families (no hardcoded logic)
- [ ] All business logic encapsulated in primitives (pure functions)
- [ ] All integrations tested with external systems
- [ ] Data migration completed with 100% reconciliation
- [ ] RBAC enforced for all user actions
- [ ] Compliance controls mapped with evidence artifacts
- [ ] Performance targets met (throughput, latency, scalability)
- [ ] Training completed with ≥90% user proficiency
- [ ] Disaster recovery tested and validated

---

## **19. COMPLIANCE MAPPING**

[Similar structure to SPEC-001 §17, but with domain-specific regulatory controls]

### **19.1 Industry-Specific Compliance**

**Manufacturing: ISO 9001:2015**
| ISO 9001 Clause | Implementation | Evidence |
|-----------------|----------------|----------|
| §8.5.1 Production Control | Order validation workflow | EventTrace audit trail |
| §8.5.2 Identification and Traceability | correlation_id tracking | CTG lineage |
| §8.7 Nonconforming Outputs | Rejection workflow with CAPA | Cognitive sessions for RCA |

**Healthcare: FDA 21 CFR Part 11**
[See §10.1 example]

**Financial Services: SOX**
| SOX Control | Implementation | Evidence |
|-------------|----------------|----------|
| Segregation of Duties | RBAC prevents creator from approving | Permission audit logs |
| Change Management | Approval workflow for pricing overrides | Electronic signatures |
| Access Controls | Multi-factor authentication | Auth logs |

---

## **END OF STANDARD**

**Status:** DRAFT - Ready for Review
**Next Steps:**
1. Peer review by ≥3 domain experts
2. Pilot SPEC-002 with sample implementation (manufacturing order processing)
3. Validate SCG artifact generation for domain models
4. Iterate based on customer feedback
5. Mark as APPROVED and publish to standards repository

**Document Version:** 1.0
**Total Sections:** 19
**Total Pages:** ~30 (estimated)
**Compliance Validation:** Pending

⟡ S Y N A R A / domain implementation excellence
