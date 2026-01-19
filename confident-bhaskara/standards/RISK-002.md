⟡ **RISK-002: RISK MANAGEMENT IMPLEMENTATION STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-27
**Supersedes:** None (Implementation Standard)
**Author:** Claude (Systems Architect)
**Compliance:**
- RISK-001 ≥ 1.0 (Risk Management Standard - Conceptual Foundation)
- DOC-001 ≥ 2.2 (Canonical Documentation Structure §4, Cross-Reference Syntax §8)
- XRF-001 ≥ 1.0 (Cross-Reference Engine §§1.1, 3.2)
- SBL-001 ≥ 1.0 (Biological Layering - Layer 7 Primitives §6.7)
- REF-001 ≥ 1.0 (Reflex Orchestration - Reflex Patterns §4)
- PRM-001 ≥ 1.0 (Primitive Catalog - Pure Function Pattern §7)
- DAT-001 ≥ 1.0 (Data Model Design - Model Patterns §4)
- EVT-001 ≥ 1.0 (Event Taxonomy - Event Naming §4)
- SEC-001 ≥ 2.0 (Security Architecture - Tenant Isolation §5.2)
- GOV-001 ≥ 1.1 (Governance Patterns - Escalation §7)
- AUD-001 ≥ 1.1 (Audit Logging - Immutable Records §5)
- CTG-001 ≥ 2.0 (Causal Trace Graph - Evidence Nodes §10)
**Machine-Readable:** RISK-002.yaml

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

<!-- begin: normative -->

RISK-002 defines the **implementation specification** for Synara's Risk Management System. This standard provides concrete Django model definitions, reflex primitives, signal handlers, and event specifications required to implement RISK-001.

**Split Architecture (RISK Dyad):**

<!-- table: integration-mapping -->
| Standard | Role | Scope |
|----------|------|-------|
| **RISK-001** | Conceptual Standard | FMEA methodology, RPN thresholds, treatment patterns |
| **RISK-002** | Implementation Standard | Django models, primitives, reflexes, events (this document) |

**Core Principle:**

> Implementation follows specification. Every model, primitive, and event defined here directly implements a concept from RISK-001. No implementation detail exists without a conceptual foundation.

<!-- end: normative -->

### **1.2 Scope**

**This standard covers:**
- Django model implementations (Risk, Mitigation, RiskReview)
- Signal handlers for event emission
- Reflex primitives (Layer 7 pure functions)
- Event taxonomy and payloads
- Database indexes and constraints
- Admin interface configuration
- Integration patterns with CTG, Compliance, Governance
- Testing requirements

**Does NOT cover:**
- FMEA methodology concepts (see RISK-001 §4)
- RPN threshold rationale (see RISK-001 §6)
- Risk treatment philosophy (see RISK-001 §7)

---

## **2. DJANGO MODEL IMPLEMENTATIONS**

### **2.1 Risk Model**

<!-- begin: normative -->
<!-- rule: mandatory -->

**The Risk model MUST implement FMEA risk assessment per RISK-001 §5.4:**

```python
# Compliance: RISK-002 §2.1, RISK-001 §5.4, DAT-001 §4
import uuid
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

class Risk(models.Model):
    """
    FMEA Risk record with automatic RPN calculation.

    Cross-references:
    - RISK-001 §5.4 - Risk Entity Structure
    - RISK-001 §4.3 - Score Clamping
    - RISK-001 §6.1 - RPN Calculation
    - DAT-001 §4.2 - Mandatory Fields
    - SEC-001 §5.2 - Tenant Isolation
    """

    SCOPE_CHOICES = [
        ("INTERNAL", "Internal"),
        ("OPERATIONAL", "Operational"),
    ]

    STATUS_CHOICES = [
        ("OPEN", "Open"),
        ("MITIGATING", "Mitigating"),
        ("ACCEPTED", "Accepted"),
        ("RETIRED", "Retired"),
        ("CLOSED", "Closed"),
    ]

    # ========== Identity (DAT-001 §4.1) ==========
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    # ========== Multi-Tenancy (SEC-001 §5.2) ==========
    tenant_id = models.UUIDField(
        db_index=True,
        null=True,
        blank=True,
        help_text="Tenant identifier for multi-tenant deployments"
    )

    # ========== Risk Scope (RISK-001 §5.2) ==========
    scope = models.CharField(
        max_length=20,
        choices=SCOPE_CHOICES,
        db_index=True,
        default="INTERNAL",
        help_text="Risk scope: INTERNAL or OPERATIONAL"
    )

    # ========== Risk Definition ==========
    title = models.CharField(
        max_length=255,
        help_text="Risk title or name"
    )
    description = models.TextField(
        null=True,
        blank=True,
        help_text="Detailed risk description"
    )
    category = models.CharField(
        max_length=100,
        default="General",
        db_index=True,
        help_text="Risk category (RISK-001 §5.3)"
    )

    # ========== FMEA Scores (RISK-001 §4.2) ==========
    frequency = models.SmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Frequency of occurrence (1-10)"
    )
    severity = models.SmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Severity of impact (1-10)"
    )
    detection = models.SmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Difficulty of detection (1-10, higher = harder)"
    )

    # ========== Calculated RPN (RISK-001 §6.1) ==========
    rpn = models.IntegerField(
        default=1,
        db_index=True,
        help_text="Risk Priority Number = F × S × D"
    )

    # ========== Status (RISK-001 §5.4) ==========
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="OPEN",
        db_index=True
    )

    # ========== Integrations ==========
    # CTG Integration (CTG-001 §10)
    linked_ctg_correlation_id = models.UUIDField(
        null=True,
        blank=True,
        db_index=True,
        help_text="Correlation ID for linked CTG trace"
    )

    # Compliance Integration (RISK-001 §9.2)
    linked_control = models.ForeignKey(
        "compliance.Control",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="linked_risks",
        help_text="Linked compliance control"
    )

    # ========== Audit Timestamps (DAT-001 §4.2) ==========
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Risk"
        verbose_name_plural = "Risks"
        ordering = ["-rpn", "-updated_at"]
        # See §2.4 for index definitions

    def clamp_scores(self) -> None:
        """
        Clamp F/S/D scores to [1, 10] per RISK-001 §4.3.

        Called automatically in save() before database write.
        """
        self.frequency = max(1, min(10, self.frequency))
        self.severity = max(1, min(10, self.severity))
        self.detection = max(1, min(10, self.detection))

    def calculate_rpn(self) -> None:
        """
        Calculate RPN = F × S × D per RISK-001 §6.1.

        Note: Prefer using calculate_risk_rpn primitive (§4.1).
        """
        self.rpn = self.frequency * self.severity * self.detection

    def save(self, *args, **kwargs):
        """
        Override save to ensure score clamping.

        RPN calculation delegated to reflex primitive for SBL-001 compliance.
        """
        self.clamp_scores()
        super().save(*args, **kwargs)

    def to_event_payload(self) -> dict:
        """
        Convert to event payload for Cortex emissions.

        Cross-reference: EVT-001 §5 - Event Payload Structure
        """
        return {
            "risk_id": str(self.id),
            "tenant_id": str(self.tenant_id) if self.tenant_id else None,
            "scope": self.scope,
            "title": self.title,
            "category": self.category,
            "frequency": self.frequency,
            "severity": self.severity,
            "detection": self.detection,
            "rpn": self.rpn,
            "status": self.status,
            "linked_control_id": str(self.linked_control_id) if self.linked_control_id else None,
            "linked_ctg_correlation_id": str(self.linked_ctg_correlation_id) if self.linked_ctg_correlation_id else None,
        }
```

<!-- end: normative -->

### **2.2 Mitigation Model**

<!-- begin: normative -->
<!-- rule: mandatory -->

**The Mitigation model MUST implement risk treatment tracking per RISK-001 §7.2:**

```python
# Compliance: RISK-002 §2.2, RISK-001 §7.2
class Mitigation(models.Model):
    """
    Risk mitigation action with effectiveness tracking.

    Cross-references:
    - RISK-001 §7.2 - Mitigation Entity Structure
    - RISK-001 §7.3 - Mitigation Effectiveness
    """

    STATUS_CHOICES = [
        ("PLANNED", "Planned"),
        ("IN_PROGRESS", "In Progress"),
        ("DONE", "Done"),
        ("FAILED", "Failed"),
    ]

    # Identity
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.UUIDField(db_index=True, null=True, blank=True)

    # Risk Association (CASCADE delete per DAT-001 §7.2)
    risk = models.ForeignKey(
        Risk,
        on_delete=models.CASCADE,
        related_name="mitigations",
        db_index=True
    )

    # Mitigation Details
    action = models.CharField(max_length=255, help_text="Mitigation action")
    owner = models.CharField(max_length=120, null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)

    # Effectiveness (RISK-001 §7.3)
    effectiveness = models.SmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Expected effectiveness (1-10)"
    )

    # Status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PLANNED",
        db_index=True
    )

    # Audit Timestamps
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mitigation"
        verbose_name_plural = "Mitigations"
        ordering = ["-created_at"]
```

<!-- end: normative -->

### **2.3 RiskReview Model**

<!-- begin: normative -->
<!-- rule: mandatory -->

**The RiskReview model MUST be append-only per RISK-001 §8.2:**

```python
# Compliance: RISK-002 §2.3, RISK-001 §8.2, AUD-001 §5
class RiskReview(models.Model):
    """
    Risk review record with approval workflow.

    IMMUTABILITY: This model is append-only. No update or delete permitted.

    Cross-references:
    - RISK-001 §8.2 - Review Entity Structure
    - AUD-001 §5 - Immutable Audit Records
    - 21 CFR Part 11 - Electronic Signatures
    """

    # Identity
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.UUIDField(db_index=True, null=True, blank=True)

    # Risk Association
    risk = models.ForeignKey(
        Risk,
        on_delete=models.CASCADE,
        related_name="reviews",
        db_index=True
    )

    # Review Details
    reviewer = models.CharField(max_length=120, help_text="Reviewer identifier")
    notes = models.TextField(null=True, blank=True)
    approved = models.BooleanField(default=False, db_index=True)

    # Immutable Timestamp (auto_now_add ensures creation-only)
    reviewed_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        verbose_name = "Risk Review"
        verbose_name_plural = "Risk Reviews"
        ordering = ["-reviewed_at"]
```

**Immutability Enforcement:**

```python
# In admin.py - prevent update/delete
class RiskReviewAdmin(admin.ModelAdmin):
    def has_change_permission(self, request, obj=None):
        return False  # No updates allowed

    def has_delete_permission(self, request, obj=None):
        return False  # No deletes allowed
```

<!-- end: normative -->

### **2.4 Database Indexes**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Performance indexes MUST be defined for common query patterns:**

```python
# Compliance: RISK-002 §2.4, DAT-001 §12
class Risk(models.Model):
    class Meta:
        indexes = [
            # RPN and scope queries (high-RPN dashboard)
            models.Index(fields=["tenant_id", "rpn"], name="risk_tenant_rpn"),
            models.Index(fields=["scope", "rpn"], name="risk_scope_rpn"),
            models.Index(fields=["tenant_id", "scope", "status"], name="risk_tenant_scope_status"),

            # Status and category queries (filter views)
            models.Index(fields=["status", "rpn"], name="risk_status_rpn"),
            models.Index(fields=["category", "rpn"], name="risk_category_rpn"),

            # High-RPN queries (governance alerts)
            models.Index(fields=["rpn", "status"], name="risk_rpn_status"),

            # Linked entity queries (compliance integration)
            models.Index(fields=["linked_control"], name="risk_linked_control"),
            models.Index(fields=["linked_ctg_correlation_id"], name="risk_linked_ctg_corr"),
        ]

class Mitigation(models.Model):
    class Meta:
        indexes = [
            models.Index(fields=["risk", "status"], name="mitigation_risk_status"),
            models.Index(fields=["tenant_id", "risk"], name="mitigation_tenant_risk"),
            models.Index(fields=["status", "due_date"], name="mitigation_status_due"),
            models.Index(fields=["owner", "status"], name="mitigation_owner_status"),
            models.Index(fields=["tenant_id", "status"], name="mitigation_tenant_status"),
        ]

class RiskReview(models.Model):
    class Meta:
        indexes = [
            models.Index(fields=["risk", "reviewed_at"], name="review_risk_date"),
            models.Index(fields=["tenant_id", "risk"], name="review_tenant_risk"),
            models.Index(fields=["approved", "reviewed_at"], name="review_approved_date"),
            models.Index(fields=["tenant_id", "approved"], name="review_tenant_approved"),
            models.Index(fields=["reviewer", "reviewed_at"], name="review_reviewer_date"),
        ]
```

<!-- end: normative -->

---

## **3. SIGNAL HANDLERS**

### **3.1 Risk Signal Handler**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk model changes MUST emit Cortex events via post_save signal:**

```python
# Compliance: RISK-002 §3.1, EVT-001 §4, SBL-001 §6.1
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=Risk)
def risk_post_save_handler(sender, instance, created, **kwargs):
    """
    Emit Cortex events on Risk save.

    Events emitted:
    1. risk.created OR risk.updated (always)
    2. risk.rpn.recalculate_requested (always, triggers primitive)
    3. risk.high_rpn_detected (if RPN >= 200 and status active)

    Cross-references:
    - RISK-001 §11.1 - Risk Events
    - EVT-001 §4.1 - Event Naming
    """
    from syn.engine import Cortex

    # 1. Emit risk.created or risk.updated
    event_name = "risk.created" if created else "risk.updated"
    Cortex.publish(event_name, {
        **instance.to_event_payload(),
        "_event_source": "risk.signals",
    })

    # 2. Emit RPN recalculation request
    Cortex.publish("risk.rpn.recalculate_requested", {
        "risk_id": str(instance.id),
        "tenant_id": str(instance.tenant_id) if instance.tenant_id else None,
        "frequency": instance.frequency,
        "severity": instance.severity,
        "detection": instance.detection,
        "_event_source": "risk.signals",
    })

    # 3. High RPN alert (RISK-001 §6.2)
    if instance.rpn >= 200 and instance.status in {"OPEN", "MITIGATING"}:
        Cortex.publish("risk.high_rpn_detected", {
            **instance.to_event_payload(),
            "alert_reason": "high_rpn",
            "threshold": 200,
            "_event_source": "risk.signals",
        })
```

<!-- end: normative -->

### **3.2 Mitigation Signal Handler**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Mitigation status changes MUST emit completion/failure events:**

```python
# Compliance: RISK-002 §3.2, EVT-001 §4
@receiver(post_save, sender=Mitigation)
def mitigation_post_save_handler(sender, instance, created, **kwargs):
    """
    Emit Cortex events on Mitigation status transitions.

    Events emitted:
    - risk.mitigation.completed (status → DONE)
    - risk.mitigation.failed (status → FAILED)

    Cross-references:
    - RISK-001 §7.3 - Mitigation Effectiveness
    - RISK-001 §11.1 - Risk Events
    """
    from syn.engine import Cortex

    # Only emit on status changes (not creation)
    if not created:
        if instance.status == "DONE":
            Cortex.publish("risk.mitigation.completed", {
                "risk_id": str(instance.risk.id),
                "mitigation_id": str(instance.id),
                "action": instance.action,
                "effectiveness": instance.effectiveness,
                "tenant_id": str(instance.tenant_id) if instance.tenant_id else None,
                "_event_source": "risk.signals",
            })

        elif instance.status == "FAILED":
            Cortex.publish("risk.mitigation.failed", {
                "risk_id": str(instance.risk.id),
                "mitigation_id": str(instance.id),
                "action": instance.action,
                "tenant_id": str(instance.tenant_id) if instance.tenant_id else None,
                "_event_source": "risk.signals",
            })
```

<!-- end: normative -->

---

## **4. REFLEX PRIMITIVES**

### **4.1 Primitive: calculate_risk_rpn**

<!-- begin: normative -->
<!-- rule: mandatory -->

**RPN calculation MUST be implemented as a pure Layer 7 primitive:**

```python
# Compliance: RISK-002 §4.1, SBL-001 §6.7, PRM-001 §7
def calculate_risk_rpn(*, params: dict, context: dict) -> dict:
    """
    Calculate RPN for a risk (Layer 7 PURE primitive).

    Properties:
    - Atomic: Single calculation operation
    - Deterministic: Same input → same output
    - Pure: No database operations (returns data for persistence)
    - Idempotent: Safe to call multiple times

    Args:
        params:
            - risk_id: UUID of risk
            - frequency: Frequency score (1-10)
            - severity: Severity score (1-10)
            - detection: Detection score (1-10)
        context: Execution context with correlation_id

    Returns:
        dict with:
            - model: "risk.Risk"
            - instance_id: UUID string
            - updates: {rpn, frequency, severity, detection}
            - rpn: Calculated RPN value
            - frequency/severity/detection: Clamped scores

    Cross-references:
    - RISK-001 §6.1 - RPN Calculation
    - RISK-001 §4.3 - Score Clamping
    """
    risk_id = params.get('risk_id')
    frequency = params.get('frequency')
    severity = params.get('severity')
    detection = params.get('detection')

    if not all([risk_id, frequency is not None, severity is not None, detection is not None]):
        raise ValueError("risk_id, frequency, severity, detection required")

    # Clamp scores (pure calculation)
    clamped_f = max(1, min(10, frequency))
    clamped_s = max(1, min(10, severity))
    clamped_d = max(1, min(10, detection))

    # Calculate RPN (pure calculation)
    rpn = clamped_f * clamped_s * clamped_d

    return {
        'model': 'risk.Risk',
        'instance_id': str(risk_id),
        'updates': {
            'rpn': rpn,
            'frequency': clamped_f,
            'severity': clamped_s,
            'detection': clamped_d,
        },
        'rpn': rpn,
        'frequency': clamped_f,
        'severity': clamped_s,
        'detection': clamped_d,
        'tenant_id': params.get('tenant_id'),
        'correlation_id': context.get('correlation_id'),
    }
```

<!-- end: normative -->

### **4.2 Primitive: validate_fmea_scores**

<!-- begin: normative -->

**FMEA score validation as governance primitive:**

```python
# Compliance: RISK-002 §4.2, GOV-001 §8
def validate_fmea_scores(*, params: dict, context: dict) -> dict:
    """
    Validate FMEA scores are within bounds (governance primitive).

    Returns:
        dict with:
            - valid: bool
            - errors: list of error messages
            - scores: validated score values

    Cross-reference: RISK-001 §4.2 - Score Definitions
    """
    frequency = params.get('frequency')
    severity = params.get('severity')
    detection = params.get('detection')

    errors = []

    for name, value in [('frequency', frequency), ('severity', severity), ('detection', detection)]:
        if value is None:
            errors.append(f"{name} is required")
        elif not isinstance(value, int) or not (1 <= value <= 10):
            errors.append(f"{name} must be integer 1-10 (got {value})")

    return {
        'valid': len(errors) == 0,
        'errors': errors,
        'scores': {'frequency': frequency, 'severity': severity, 'detection': detection}
    }
```

<!-- end: normative -->

### **4.3 Primitive: assess_mitigation_impact**

<!-- begin: normative -->

**Mitigation impact assessment primitive:**

```python
# Compliance: RISK-002 §4.3, RISK-001 §7.3
def assess_mitigation_impact(*, params: dict, context: dict) -> dict:
    """
    Assess mitigation impact on detection score.

    Effectiveness mapping (RISK-001 §7.3):
    - 1-3 (Low): detection -1
    - 4-6 (Moderate): detection -2
    - 7-10 (High): detection -3

    Returns:
        dict with:
            - recommended_reduction: int
            - recommended_detection: int (clamped)
            - effectiveness_rating: LOW/MODERATE/HIGH
    """
    current_detection = params.get('current_detection', 5)
    effectiveness = params.get('effectiveness', 5)

    # Map effectiveness to reduction
    if effectiveness <= 3:
        reduction = 1
        rating = "LOW"
    elif effectiveness <= 6:
        reduction = 2
        rating = "MODERATE"
    else:
        reduction = 3
        rating = "HIGH"

    new_detection = max(1, current_detection - reduction)

    return {
        'recommended_reduction': reduction,
        'recommended_detection': new_detection,
        'effectiveness_rating': rating,
        'original_detection': current_detection,
        'effectiveness': effectiveness,
    }
```

<!-- end: normative -->

---

## **5. REFLEX OPERATIONS**

### **5.1 Reflex: normalize_values**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Score normalization reflex triggered on risk.created:**

```python
# Compliance: RISK-002 §5.1, REF-001 §4
def normalize_values(event: dict) -> None:
    """
    Reflex: Clamp Risk F/S/D scores to [1, 10].

    Trigger: risk.created
    Action: Load risk, clamp scores, save if changed
    Properties: Atomic, Idempotent

    Cross-reference: RISK-001 §4.3 - Score Clamping
    """
    from syn.risk.models import Risk

    risk_id = event.get("payload", {}).get("risk_id")
    if not risk_id:
        return

    risk = Risk.objects.get(id=risk_id)
    old_f, old_s, old_d = risk.frequency, risk.severity, risk.detection
    risk.clamp_scores()

    if (risk.frequency, risk.severity, risk.detection) != (old_f, old_s, old_d):
        risk.save()
```

<!-- end: normative -->

### **5.2 Reflex: recalc_rpn**

<!-- begin: normative -->
<!-- rule: mandatory -->

**RPN recalculation reflex triggered on risk.updated:**

```python
# Compliance: RISK-002 §5.2, REF-001 §4
def recalc_rpn(event: dict) -> None:
    """
    Reflex: Recompute RPN using calculate_rpn().

    Trigger: risk.updated
    Action: Load risk, calculate RPN, save if changed
    Properties: Atomic, Deterministic, Idempotent

    Cross-reference: RISK-001 §6.1 - RPN Calculation
    """
    from syn.risk.models import Risk

    risk_id = event.get("payload", {}).get("risk_id")
    if not risk_id:
        return

    risk = Risk.objects.get(id=risk_id)
    old_rpn = risk.rpn
    risk.calculate_rpn()

    if risk.rpn != old_rpn:
        risk.save()
```

<!-- end: normative -->

### **5.3 Reflex: flag_high_rpn**

<!-- begin: normative -->
<!-- rule: mandatory -->

**High-RPN governance alert reflex:**

```python
# Compliance: RISK-002 §5.3, GOV-001 §7, RISK-001 §6.2
def flag_high_rpn(event: dict) -> None:
    """
    Reflex: Emit governance.risk_alerted if RPN >= 200.

    Trigger: risk.recalculated
    Action: Check threshold, emit governance event
    Properties: Atomic, Idempotent

    Cross-references:
    - RISK-001 §6.2 - RPN Thresholds
    - GOV-001 §7 - Escalation Patterns
    """
    from syn.limbic.cortex import emit_event
    from syn.risk.models import Risk

    payload = event.get("payload", {})
    risk_id = payload.get("risk_id")
    rpn = payload.get("rpn")

    if not risk_id or rpn is None:
        return

    if rpn >= 200:
        risk = Risk.objects.get(id=risk_id)

        # Only alert if status is active
        if risk.status in {"OPEN", "MITIGATING"}:
            emit_event(
                event_name="governance.risk_alerted",
                correlation_id=risk.id,
                tenant_id=risk.tenant_id,
                payload={
                    **risk.to_event_payload(),
                    "alert_reason": "high_rpn_threshold",
                    "threshold": 200,
                },
                source="fmea_primitives.flag_high_rpn",
            )
```

<!-- end: normative -->

### **5.4 Reflex: adjust_confidence**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Detection adjustment reflex based on mitigation outcome:**

```python
# Compliance: RISK-002 §5.4, RISK-001 §7.3
def adjust_confidence(event: dict) -> None:
    """
    Reflex: Adjust detection score based on mitigation outcome.

    Triggers: risk.mitigated, risk.failed
    Actions:
    - On risk.mitigated: detection -= 1 (better detection)
    - On risk.failed: detection += 1 (worse detection)

    Cross-reference: RISK-001 §7.3 - Mitigation Effectiveness
    """
    from syn.risk.models import Risk

    event_name = event.get("event_name")
    risk_id = event.get("payload", {}).get("risk_id")

    if not risk_id:
        return

    risk = Risk.objects.get(id=risk_id)
    old_detection = risk.detection

    if event_name == "risk.mitigated":
        risk.detection = max(1, risk.detection - 1)
    elif event_name == "risk.failed":
        risk.detection = min(10, risk.detection + 1)
    else:
        return

    if risk.detection != old_detection:
        risk.save()
```

<!-- end: normative -->

### **5.5 Reflex: mark_closed**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk closure reflex on acceptance/retirement:**

```python
# Compliance: RISK-002 §5.5, RISK-001 §5.4
def mark_closed(event: dict) -> None:
    """
    Reflex: Mark risk as CLOSED on acceptance/retirement.

    Triggers: risk.accepted, risk.retired
    Action: Set status = CLOSED, emit risk.closed event

    Cross-reference: RISK-001 §5.4 - Risk Entity Structure (Status)
    """
    from syn.limbic.cortex import emit_event
    from syn.risk.models import Risk

    event_name = event.get("event_name")
    risk_id = event.get("payload", {}).get("risk_id")

    if not risk_id or event_name not in {"risk.accepted", "risk.retired"}:
        return

    risk = Risk.objects.get(id=risk_id)

    if risk.status != "CLOSED":
        risk.status = "CLOSED"
        risk.save()

        emit_event(
            event_name="risk.closed",
            correlation_id=risk.id,
            tenant_id=risk.tenant_id,
            payload=risk.to_event_payload(),
            source="fmea_primitives.mark_closed",
        )
```

<!-- end: normative -->

### **5.6 Reflex: link_evidence**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Evidence linking reflex for compliance integration:**

```python
# Compliance: RISK-002 §5.6, RISK-001 §9.2, CTG-001 §10
def link_evidence(event: dict) -> None:
    """
    Reflex: Create/update EvidenceLink for linked controls.

    Triggers: risk.mitigated, risk.failed
    Action: If linked_control, create EvidenceLink with:
        - evidence_type: "CTG" if linked_ctg_correlation_id else "Audit"
        - evidence_ref: f"risk:{risk_id}"
        - status: "COLLECTED"

    Cross-references:
    - RISK-001 §9.2 - Compliance Integration
    - CTG-001 §10 - Integration Patterns
    """
    from syn.risk.integrations import ensure_evidence_link_for_risk
    from syn.risk.models import Risk

    risk_id = event.get("payload", {}).get("risk_id")
    if not risk_id:
        return

    risk = Risk.objects.get(id=risk_id)

    if risk.linked_control:
        ensure_evidence_link_for_risk(risk)
```

<!-- end: normative -->

### **5.7 Reflex Registration Map**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Event → Primitive mapping for subscription registration:**

```python
# Compliance: RISK-002 §5.7, REF-001 §5
FMEA_REFLEX_MAP = {
    "risk.created": [normalize_values],
    "risk.updated": [recalc_rpn],
    "risk.recalculated": [flag_high_rpn],
    "risk.mitigated": [adjust_confidence, link_evidence],
    "risk.failed": [adjust_confidence, link_evidence],
    "risk.accepted": [mark_closed],
    "risk.retired": [mark_closed],
}

def register_fmea_reflexes() -> None:
    """
    Register FMEA reflexes with Cortex event system.

    Called from RiskConfig.ready() during app initialization.
    """
    from syn.limbic.cortex import subscribe

    for event_name, primitives in FMEA_REFLEX_MAP.items():
        for primitive in primitives:
            subscribe(event_name, primitive)
```

<!-- end: normative -->

---

## **6. EVENT SPECIFICATIONS**

### **6.1 Event Taxonomy**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk events MUST follow EVT-001 naming conventions:**

<!-- table: type-enumeration -->
| Event Name | Trigger | Required Payload Fields |
|------------|---------|------------------------|
| `risk.created` | Risk record created | risk_id, tenant_id, title, rpn, scope, category, status |
| `risk.updated` | Risk record modified | risk_id, tenant_id, title, rpn, scope, category, status |
| `risk.rpn.recalculate_requested` | Score change detected | risk_id, tenant_id, frequency, severity, detection |
| `risk.rpn.recalculated` | RPN computation complete | risk_id, old_rpn, new_rpn, risk_level |
| `risk.high_rpn_detected` | RPN ≥ 200 | risk_id, rpn, threshold, alert_reason |
| `risk.mitigation.created` | Mitigation added | mitigation_id, risk_id, action, owner |
| `risk.mitigation.completed` | Mitigation status → DONE | mitigation_id, risk_id, effectiveness |
| `risk.mitigation.failed` | Mitigation status → FAILED | mitigation_id, risk_id, action |
| `risk.accepted` | Risk formally accepted | risk_id, approver, rationale |
| `risk.retired` | Risk retired | risk_id, retirement_reason |
| `risk.closed` | Risk closed | risk_id, final_rpn, final_status |
| `risk.review.created` | Review record added | review_id, risk_id, reviewer, approved |
| `governance.risk_alerted` | High-RPN governance trigger | risk_id, rpn, threshold, escalation_path |

<!-- end: normative -->

### **6.2 Event Payload Schema**

<!-- begin: normative -->

**Standard risk event payload structure:**

```python
# Compliance: RISK-002 §6.2, EVT-001 §5
RiskEventPayload = {
    # Identity (always required)
    "risk_id": str,          # UUID as string
    "tenant_id": str | None, # UUID as string or null

    # Risk data (for full events)
    "scope": str,            # "INTERNAL" | "OPERATIONAL"
    "title": str,
    "category": str,
    "frequency": int,        # 1-10
    "severity": int,         # 1-10
    "detection": int,        # 1-10
    "rpn": int,              # 1-1000
    "status": str,           # "OPEN" | "MITIGATING" | "ACCEPTED" | "RETIRED" | "CLOSED"

    # Integrations (optional)
    "linked_control_id": str | None,
    "linked_ctg_correlation_id": str | None,

    # Metadata (always included)
    "_event_source": str,    # e.g., "risk.signals"
}
```

<!-- end: normative -->

---

## **7. ADMIN INTERFACE**

### **7.1 RiskAdmin Configuration**

<!-- begin: normative -->

**Admin interface MUST provide color-coded RPN visualization:**

```python
# Compliance: RISK-002 §7.1
from django.contrib import admin
from django.utils.html import format_html

@admin.register(Risk)
class RiskAdmin(admin.ModelAdmin):
    list_display = [
        "title", "scope", "category",
        "colored_frequency", "colored_severity", "colored_detection",
        "colored_rpn", "risk_level_badge",
        "status", "tenant_short", "updated_at",
    ]
    list_filter = ["scope", "status", "category", "updated_at"]
    search_fields = ["title", "description", "category", "tenant_id"]
    readonly_fields = ["id", "rpn", "created_at", "updated_at"]

    fieldsets = (
        ("Risk Information", {"fields": ("title", "description", "scope", "category", "status")}),
        ("FMEA Scores", {"fields": ("frequency", "severity", "detection", "rpn")}),
        ("Multi-Tenancy", {"fields": ("tenant_id",)}),
        ("Integrations", {"fields": ("linked_control", "linked_ctg_correlation_id"), "classes": ("collapse",)}),
        ("Audit Trail", {"fields": ("id", "created_at", "updated_at"), "classes": ("collapse",)}),
    )

    inlines = [MitigationInline]

    def colored_rpn(self, obj):
        """Color-code RPN based on risk level (RISK-001 §6.2)."""
        if obj.rpn >= 200:
            color, emoji = "#ff4444", "🔴"  # CRITICAL
        elif obj.rpn >= 100:
            color, emoji = "#ff8800", "🟠"  # HIGH
        elif obj.rpn >= 50:
            color, emoji = "#ffcc00", "🟡"  # MEDIUM
        else:
            color, emoji = "#44aa44", "🟢"  # LOW
        return format_html(
            '<span style="color:{}; font-weight:bold;">{} {}</span>',
            color, emoji, obj.rpn
        )
    colored_rpn.short_description = "RPN"
    colored_rpn.admin_order_field = "rpn"

    def risk_level_badge(self, obj):
        """Display risk level badge."""
        if obj.rpn >= 200:
            return format_html('<span style="background:#ff4444;color:white;padding:2px 8px;border-radius:4px;">CRITICAL</span>')
        elif obj.rpn >= 100:
            return format_html('<span style="background:#ff8800;color:white;padding:2px 8px;border-radius:4px;">HIGH</span>')
        elif obj.rpn >= 50:
            return format_html('<span style="background:#ffcc00;color:black;padding:2px 8px;border-radius:4px;">MEDIUM</span>')
        else:
            return format_html('<span style="background:#44aa44;color:white;padding:2px 8px;border-radius:4px;">LOW</span>')
    risk_level_badge.short_description = "Level"
```

<!-- end: normative -->

### **7.2 Color Coding Standards**

<!-- begin: normative -->

**Visual indicators MUST use consistent color scheme:**

<!-- table: type-enumeration -->
| Score/RPN Range | Color | Hex Code | Emoji |
|-----------------|-------|----------|-------|
| Score 1-4 / RPN < 50 | Green | #44aa44 | 🟢 |
| Score 5-7 / RPN 50-99 | Yellow | #ffcc00 | 🟡 |
| Score 8-9 / RPN 100-199 | Orange | #ff8800 | 🟠 |
| Score 10 / RPN ≥ 200 | Red | #ff4444 | 🔴 |

<!-- end: normative -->

---

## **8. INTEGRATION PATTERNS**

### **8.1 CTG Integration**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Risk evidence MUST link to CTG per CTG-001 §10:**

```python
# Compliance: RISK-002 §8.1, CTG-001 §10
def link_risk_to_ctg(risk: Risk, correlation_id: uuid.UUID) -> None:
    """
    Link risk to CTG causal trace.

    Updates linked_ctg_correlation_id field for lineage queries.
    """
    risk.linked_ctg_correlation_id = correlation_id
    risk.save(update_fields=["linked_ctg_correlation_id"])
```

<!-- end: normative -->

### **8.2 Compliance Integration**

<!-- begin: normative -->
<!-- rule: mandatory -->

**EvidenceLink creation for compliance controls:**

```python
# Compliance: RISK-002 §8.2, RISK-001 §9.2
def ensure_evidence_link_for_risk(risk: Risk) -> None:
    """
    Create/update EvidenceLink for risk's linked control.

    Evidence type:
    - "CTG" if linked_ctg_correlation_id present
    - "Audit" otherwise

    Cross-reference: RISK-001 §9.2 - Compliance Integration
    """
    from syn.compliance.models import EvidenceLink

    if not risk.linked_control:
        return

    evidence_type = "CTG" if risk.linked_ctg_correlation_id else "Audit"
    evidence_ref = f"risk:{risk.id}"

    EvidenceLink.objects.update_or_create(
        control=risk.linked_control,
        evidence_ref=evidence_ref,
        defaults={
            "evidence_type": evidence_type,
            "status": "COLLECTED",
            "metadata": {
                "risk_id": str(risk.id),
                "title": risk.title,
                "rpn": risk.rpn,
                "scope": risk.scope,
                "status": risk.status,
                "auto_linked": True,
            },
            "last_verified_at": timezone.now(),
        },
    )
```

<!-- end: normative -->

### **8.3 Governance Integration**

<!-- begin: normative -->
<!-- rule: mandatory -->

**High-RPN risks MUST trigger governance escalation per GOV-001 §7:**

```python
# Compliance: RISK-002 §8.3, GOV-001 §7
# Governance rule pattern for high-RPN risks
RISK_GOVERNANCE_RULE = {
    "rule_id": "gov-risk-001",
    "name": "Escalate critical risks",
    "trigger_event": "risk.high_rpn_detected",
    "condition": {">=": [{"var": "event.rpn"}, 200]},
    "judgment": "ESCALATE",
    "classification": "governance.risk",
    "approval_chain": ["risk_owner", "risk_committee"],
    "timeout_class": "high",  # 24 hours
}
```

<!-- end: normative -->

---

## **9. BACKGROUND TASKS**

### **9.1 Nightly Risk Health Check**

<!-- begin: normative -->

**Periodic RPN recalculation for all active risks:**

```python
# Compliance: RISK-002 §9.1, SCH-001 §8
from celery import shared_task

@shared_task
def nightly_risk_health_check():
    """
    Nightly task to recalculate RPN for all active risks.

    Schedule: Daily at 2 AM UTC
    Process:
    1. Query all OPEN/MITIGATING risks per tenant
    2. Emit risk.rpn.recalculate_requested for each
    3. Reflexes handle calculation and alerts

    Cross-reference: RISK-001 §8.1 - Review Requirements
    """
    from syn.engine import Cortex
    from syn.risk.models import Risk

    tenants = Risk.objects.values_list("tenant_id", flat=True).distinct()

    results = {"risks_checked": 0, "events_emitted": 0, "errors": []}

    for tenant_id in tenants:
        risks = Risk.objects.filter(
            tenant_id=tenant_id,
            status__in=["OPEN", "MITIGATING"]
        )

        for risk in risks:
            try:
                Cortex.publish("risk.rpn.recalculate_requested", {
                    "risk_id": str(risk.id),
                    "tenant_id": str(tenant_id) if tenant_id else None,
                    "frequency": risk.frequency,
                    "severity": risk.severity,
                    "detection": risk.detection,
                    "_event_source": "risk.tasks.nightly_health_check",
                })
                results["events_emitted"] += 1
            except Exception as e:
                results["errors"].append(f"Risk {risk.id}: {str(e)}")

            results["risks_checked"] += 1

    return results
```

<!-- end: normative -->

---

## **10. TESTING REQUIREMENTS**

### **10.1 Unit Test Coverage**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Minimum test coverage requirements:**

<!-- table: acceptance-criteria -->
| Component | Coverage | Test Focus |
|-----------|----------|------------|
| **Models** | ≥ 90% | Field validation, RPN calculation, clamping |
| **Signals** | ≥ 85% | Event emission, payload structure |
| **Primitives** | ≥ 95% | Pure function behavior, idempotency |
| **Reflexes** | ≥ 90% | State transitions, event handling |
| **Admin** | ≥ 80% | Color coding, permissions |

<!-- end: normative -->

### **10.2 Required Test Cases**

<!-- begin: normative -->

**Test matrix for risk module:**

```python
# Test: RPN calculation
def test_rpn_calculation():
    risk = Risk(frequency=4, severity=6, detection=5)
    risk.calculate_rpn()
    assert risk.rpn == 120  # 4 × 6 × 5

# Test: Score clamping
def test_score_clamping_high():
    risk = Risk(frequency=15, severity=12, detection=11)
    risk.clamp_scores()
    assert risk.frequency == 10
    assert risk.severity == 10
    assert risk.detection == 10

def test_score_clamping_low():
    risk = Risk(frequency=-5, severity=0, detection=-1)
    risk.clamp_scores()
    assert risk.frequency == 1
    assert risk.severity == 1
    assert risk.detection == 1

# Test: High-RPN alert threshold
def test_high_rpn_threshold():
    risk = Risk(frequency=10, severity=10, detection=2, status="OPEN")
    risk.calculate_rpn()
    assert risk.rpn == 200
    # Verify governance.risk_alerted emitted

# Test: Mitigation effectiveness adjustment
def test_mitigation_success_adjusts_detection():
    # Initial detection = 5
    # After successful mitigation: detection = 4

# Test: Append-only reviews
def test_review_immutability():
    review = RiskReview.objects.create(...)
    with pytest.raises(Exception):
        review.notes = "Changed"
        review.save()  # Should fail
```

<!-- end: normative -->

---

## **11. MIGRATION PATTERNS**

### **11.1 Initial Migration**

<!-- begin: normative -->

**Migration creates tables with indexes:**

```python
# Migration: 0001_initial.py
class Migration(migrations.Migration):
    initial = True

    operations = [
        migrations.CreateModel(
            name='Risk',
            fields=[
                ('id', models.UUIDField(primary_key=True, default=uuid.uuid4)),
                ('tenant_id', models.UUIDField(db_index=True, null=True)),
                ('scope', models.CharField(max_length=20, db_index=True)),
                ('title', models.CharField(max_length=255)),
                ('description', models.TextField(null=True)),
                ('category', models.CharField(max_length=100, db_index=True)),
                ('frequency', models.SmallIntegerField(validators=[...])),
                ('severity', models.SmallIntegerField(validators=[...])),
                ('detection', models.SmallIntegerField(validators=[...])),
                ('rpn', models.IntegerField(db_index=True)),
                ('status', models.CharField(max_length=20, db_index=True)),
                ('linked_ctg_correlation_id', models.UUIDField(db_index=True, null=True)),
                ('linked_control', models.ForeignKey(...)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        # Add composite indexes...
    ]
```

<!-- end: normative -->

---

## **12. ACCEPTANCE CRITERIA**

### **12.1 Implementation Completeness**

<!-- begin: normative -->

RISK-002 compliance is **complete** when:

<!-- table: acceptance-criteria -->
| Criterion | Metric | Validation Method |
|-----------|--------|-------------------|
| **Models** | Risk, Mitigation, RiskReview deployed | Migration test |
| **Indexes** | All 16+ indexes created | Schema inspection |
| **Signals** | risk.* events emitting | Signal test |
| **Primitives** | 3+ calculation primitives | Unit test |
| **Reflexes** | 6 reflexes registered | Registration test |
| **Admin** | Color-coded RPN display | Visual inspection |
| **CTG Integration** | linked_ctg_correlation_id functional | Integration test |
| **Compliance Integration** | EvidenceLink creation | Integration test |
| **Governance Integration** | High-RPN escalation | GOV-001 test |
| **Test Coverage** | ≥ 90% overall | Coverage report |

<!-- end: normative -->

---

## **END OF RISK-002**

**Document Status:** APPROVED
**Next Review Date:** 2026-05-27

**Related Standards:**
- RISK-001 ≥ 1.0 (Risk Management Standard - Conceptual Foundation)
- REF-001 ≥ 1.0 (Reflex Orchestration)
- PRM-001 ≥ 1.0 (Primitive Catalog)
- GOV-001 ≥ 1.1 (Governance Patterns)
- CTG-001 ≥ 2.0 (Causal Trace Graph)
- AUD-001 ≥ 1.1 (Audit Logging)

⟡ S Y N A R A / risk quantified and controlled
