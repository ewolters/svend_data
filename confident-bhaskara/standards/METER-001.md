⟡ **METER-001: COST AND USAGE METERING STANDARD**

**Version:** 1.0
**Status:** Canonical Architecture Standard
**Date:** 2025-12-12
**Supersedes:** None (Foundation Document)
**Compliance:**
- DOC-001 ≥ 3.0 (Documentation Structure)
- DOC-002 ≥ 1.1 (Cross-Reference Patterns)
- SBL-001 ≥ 2.0 (Biological Layering)
- SEC-001 ≥ 1.0 (Security Architecture)
- CTG-001 ≥ 2.0 (Causal Trace Graph)
**Machine-Readable:** machine-readable/METER-001.yaml
**Related Standards:**
- EVT-001 ≥ 1.0 (Event Taxonomy - Usage Events)
- AUD-001 ≥ 1.1 (Audit Logging)
- ORG-001 ≥ 1.0 (Organization - Tenant Context)
- NOT-001 ≥ 1.0 (Notification - Usage Alerts)
- TEL-001 ≥ 1.0 (Telemetry Integration)
- FLG-001 ≥ 1.0 (Feature Flags - Plan Limits)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

METER-001 defines **mandatory rules for usage metering, cost tracking, quota enforcement, and billing integration** across all Synara subsystems. This standard ensures:

- **Accurate usage tracking** for all metered resources
- **Real-time quota enforcement** to prevent overages
- **Cost attribution** at tenant, user, and domain levels
- **Billing integration** with external payment systems
- **Usage analytics** for capacity planning
- **Audit compliance** for financial reporting

**Core Principle:** Every metered action MUST be tracked, attributed, and enforceable through a unified metering pipeline.

### **1.2 What is Metering?**

**Metering** is the process of measuring, recording, and attributing resource consumption. In Synara:

- **Usage Events**: Individual consumption records (API calls, storage, compute)
- **Meters**: Aggregated counters for specific resource types
- **Quotas**: Limits on usage per plan/tenant/user
- **Cost Attribution**: Mapping usage to billing entities
- **Billing Integration**: Syncing usage to payment systems

### **1.3 Scope**

**Applies to:**
- All API calls and request processing
- Storage consumption (documents, files, data)
- Compute resource usage (background jobs, AI inference)
- Feature access based on subscription plans
- Custom metered resources defined by tenants

**Does NOT apply to:**
- Internal system operations (health checks, migrations)
- Free tier usage below de minimis thresholds
- Development/staging environment usage (unless billable)

### **1.4 Metering Pipeline**

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Usage     │ → │   Meter     │ → │   Quota     │ → │   Billing   │
│   Event     │    │   Record    │    │   Check     │    │   Sync      │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
      │                  │                  │                  │
      ▼                  ▼                  ▼                  ▼
   Ingest            Aggregate          Enforce           Invoice
```

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

**Foundation Standards:**

**SBL-001: Biological Layering**
- **§5.2** - Layer 2 (Dermis) governance includes metering policies
- **§5.3** - Layer 3 (Immune) enforces quota limits
- **§5.10** - Layer 10 (Cascade) emits usage events

**SEC-001: Security Architecture**
- **§5.2** - Multi-tenant isolation for usage data
- **§6.1** - PII handling in usage records

**CTG-001: Causal Trace Graph**
- **§4** - Usage events link to causal chains
- **§7** - Cost attribution via lineage

**Component Standards:**

**EVT-001: Event Taxonomy**
- **§3** - Usage event naming conventions
- **§4** - Usage event payload structure

**AUD-001: Audit Logging**
- **§4** - Financial audit trail requirements
- **§5** - Usage data retention

**ORG-001: Organization**
- **§3** - Tenant billing context
- **§4** - Domain cost allocation

### **2.2 External Standards**

- **Stripe Billing API** - Usage-based billing patterns
- **AWS Cost Explorer** - Cost attribution model
- **OpenMeter** - Usage metering patterns
- **ISO 27001** - A.8.24 (Use of cryptography for financial data)

---

## **3. TERMINOLOGY**

### **3.1 Core Definitions**

| Term | Definition |
|------|------------|
| **Usage Event** | Single record of resource consumption with metadata |
| **Meter** | Aggregated counter for a specific resource type |
| **Meter Reading** | Point-in-time value of a meter |
| **Quota** | Hard or soft limit on usage |
| **Entitlement** | Feature or resource access granted by a plan |
| **Plan** | Collection of quotas and entitlements |
| **Overage** | Usage exceeding quota limits |
| **Cost Center** | Entity to which costs are attributed |
| **Billing Period** | Time window for usage aggregation (monthly) |

---

## **4. DATA MODELS**

### **4.1 SubscriptionPlan Model**

```python
# syn/metering/models.py
class SubscriptionPlan(SynaraEntity):
    """
    Subscription plan definition per METER-001 §4.1.

    Defines quotas, entitlements, and pricing for a plan tier.
    """

    # Identity
    code = models.CharField(
        max_length=50,
        unique=True,
        help_text="Plan code: 'free', 'starter', 'professional', 'enterprise'"
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    # Pricing
    price_monthly = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Monthly price in base currency"
    )
    price_yearly = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Yearly price (typically discounted)"
    )
    currency = models.CharField(
        max_length=3,
        default='USD',
        help_text="ISO 4217 currency code"
    )

    # External References
    stripe_price_id = models.CharField(
        max_length=100,
        blank=True,
        help_text="Stripe Price ID for subscription"
    )
    stripe_product_id = models.CharField(
        max_length=100,
        blank=True,
        help_text="Stripe Product ID"
    )

    # Status
    is_active = models.BooleanField(default=True)
    is_public = models.BooleanField(
        default=True,
        help_text="Visible on pricing page"
    )

    # Limits (default quotas for this plan)
    default_quotas = models.JSONField(
        default=dict,
        help_text="Default quota values: {'api_calls': 10000, 'storage_gb': 5}"
    )

    # Entitlements (features included)
    entitlements = models.JSONField(
        default=list,
        help_text="Feature keys enabled: ['advanced_analytics', 'sso']"
    )

    # Display
    display_order = models.IntegerField(default=0)
    badge_text = models.CharField(
        max_length=50,
        blank=True,
        help_text="Badge like 'Popular' or 'Best Value'"
    )

    class Meta:
        db_table = 'metering_subscription_plan'
        ordering = ['display_order', 'price_monthly']

    class SynaraMeta:
        event_domain = 'metering.plan'
        emit_events = ['created', 'updated', 'archived']
```

### **4.2 TenantSubscription Model**

```python
class TenantSubscription(SynaraEntity):
    """
    Tenant's active subscription per METER-001 §4.2.

    Links tenant to their subscription plan with status tracking.
    """

    # Plan Reference
    plan = models.ForeignKey(
        SubscriptionPlan,
        on_delete=models.PROTECT,
        related_name='subscriptions'
    )

    # Billing Period
    billing_cycle = models.CharField(
        max_length=20,
        choices=[
            ('monthly', 'Monthly'),
            ('yearly', 'Yearly'),
        ],
        default='monthly'
    )
    current_period_start = models.DateTimeField()
    current_period_end = models.DateTimeField()

    # Status
    status = models.CharField(
        max_length=20,
        choices=[
            ('active', 'Active'),
            ('trialing', 'Trialing'),
            ('past_due', 'Past Due'),
            ('canceled', 'Canceled'),
            ('paused', 'Paused'),
        ],
        default='active',
        db_index=True
    )

    # Trial
    trial_end = models.DateTimeField(null=True, blank=True)

    # External References
    stripe_subscription_id = models.CharField(
        max_length=100,
        blank=True,
        db_index=True
    )
    stripe_customer_id = models.CharField(
        max_length=100,
        blank=True,
        db_index=True
    )

    # Quota Overrides (tenant-specific)
    quota_overrides = models.JSONField(
        default=dict,
        help_text="Tenant-specific quota overrides"
    )

    # Cancellation
    cancel_at_period_end = models.BooleanField(default=False)
    canceled_at = models.DateTimeField(null=True, blank=True)
    cancellation_reason = models.TextField(blank=True)

    class Meta:
        db_table = 'metering_tenant_subscription'
        indexes = [
            models.Index(fields=['tenant_id', 'status']),
            models.Index(fields=['current_period_end']),
        ]

    class SynaraMeta:
        event_domain = 'metering.subscription'
        emit_events = ['created', 'upgraded', 'downgraded', 'canceled', 'renewed']
```

### **4.3 MeterDefinition Model**

```python
class MeterDefinition(SynaraEntity):
    """
    Definition of a metered resource per METER-001 §4.3.

    Describes what is being measured and how.
    """

    # Identity
    key = models.CharField(
        max_length=100,
        unique=True,
        help_text="Meter key: 'api_calls', 'storage_bytes', 'ai_tokens'"
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    # Measurement
    unit = models.CharField(
        max_length=50,
        help_text="Unit of measurement: 'requests', 'bytes', 'tokens', 'seconds'"
    )
    aggregation_type = models.CharField(
        max_length=20,
        choices=[
            ('count', 'Count'),           # Sum of occurrences
            ('sum', 'Sum'),               # Sum of values
            ('max', 'Maximum'),           # Peak value
            ('unique', 'Unique Count'),   # Distinct values
            ('last', 'Last Value'),       # Most recent
        ],
        default='count'
    )

    # Reset Behavior
    reset_period = models.CharField(
        max_length=20,
        choices=[
            ('never', 'Never'),           # Cumulative
            ('monthly', 'Monthly'),       # Billing cycle aligned
            ('daily', 'Daily'),           # 24-hour windows
            ('hourly', 'Hourly'),         # For rate limiting
        ],
        default='monthly'
    )

    # Display
    display_unit = models.CharField(
        max_length=20,
        blank=True,
        help_text="Human-readable unit: 'GB', 'K requests'"
    )
    display_multiplier = models.FloatField(
        default=1.0,
        help_text="Multiply raw value for display: 1e-9 for bytes→GB"
    )

    # Pricing (for overage billing)
    overage_price = models.DecimalField(
        max_digits=10,
        decimal_places=6,
        default=0,
        help_text="Price per unit over quota"
    )

    # Status
    is_active = models.BooleanField(default=True)
    is_billable = models.BooleanField(
        default=False,
        help_text="Contributes to billing"
    )

    class Meta:
        db_table = 'metering_meter_definition'
        ordering = ['key']
```

### **4.4 UsageRecord Model**

```python
class UsageRecord(models.Model):
    """
    Individual usage event per METER-001 §4.4.

    High-volume table optimized for write throughput.
    Partitioned by timestamp in production.
    """

    # Identity (no UUID for performance)
    id = models.BigAutoField(primary_key=True)

    # Attribution
    tenant_id = models.UUIDField(db_index=True)
    user_id = models.UUIDField(null=True, blank=True, db_index=True)
    domain_id = models.UUIDField(null=True, blank=True)

    # Meter Reference
    meter_key = models.CharField(max_length=100, db_index=True)

    # Value
    quantity = models.BigIntegerField(
        default=1,
        help_text="Usage quantity in meter units"
    )

    # Context
    resource_type = models.CharField(
        max_length=100,
        blank=True,
        help_text="Resource type: 'document', 'api_endpoint'"
    )
    resource_id = models.CharField(
        max_length=100,
        blank=True,
        help_text="Specific resource identifier"
    )

    # Tracing
    correlation_id = models.UUIDField(null=True, blank=True, db_index=True)
    request_id = models.UUIDField(null=True, blank=True)

    # Metadata
    properties = models.JSONField(
        default=dict,
        help_text="Additional context: {'endpoint': '/api/v1/users'}"
    )

    # Timestamp
    recorded_at = models.DateTimeField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Processing
    processed = models.BooleanField(
        default=False,
        db_index=True,
        help_text="Aggregated into meter readings"
    )

    class Meta:
        db_table = 'metering_usage_record'
        indexes = [
            models.Index(fields=['tenant_id', 'meter_key', 'recorded_at']),
            models.Index(fields=['processed', 'created_at']),
        ]
        # Partition by recorded_at month in production
```

### **4.5 MeterReading Model**

```python
class MeterReading(models.Model):
    """
    Aggregated meter value per METER-001 §4.5.

    Pre-computed totals for fast quota checks.
    Updated periodically from UsageRecords.
    """

    # Identity
    id = models.BigAutoField(primary_key=True)

    # Scope
    tenant_id = models.UUIDField(db_index=True)
    meter_key = models.CharField(max_length=100, db_index=True)

    # Period
    period_start = models.DateTimeField()
    period_end = models.DateTimeField()

    # Value
    current_value = models.BigIntegerField(default=0)

    # Quota Reference
    quota_limit = models.BigIntegerField(
        null=True,
        blank=True,
        help_text="Quota for this period (denormalized)"
    )

    # Alert Tracking
    alert_80_sent = models.BooleanField(default=False)
    alert_90_sent = models.BooleanField(default=False)
    alert_100_sent = models.BooleanField(default=False)

    # Timestamps
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'metering_meter_reading'
        unique_together = [['tenant_id', 'meter_key', 'period_start']]
        indexes = [
            models.Index(fields=['tenant_id', 'period_end']),
        ]
```

### **4.6 Quota Model**

```python
class Quota(SynaraEntity):
    """
    Usage quota/limit per METER-001 §4.6.

    Defines limits for meters at plan or tenant level.
    """

    # Scope
    plan = models.ForeignKey(
        SubscriptionPlan,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='quotas',
        help_text="Plan-level quota"
    )
    # If plan is null, this is a tenant-specific override

    # Meter Reference
    meter_key = models.CharField(max_length=100, db_index=True)

    # Limit
    limit_value = models.BigIntegerField(
        help_text="Maximum allowed usage"
    )
    limit_type = models.CharField(
        max_length=20,
        choices=[
            ('hard', 'Hard Limit'),       # Block on exceed
            ('soft', 'Soft Limit'),       # Warn, allow overage
            ('unlimited', 'Unlimited'),   # No limit
        ],
        default='hard'
    )

    # Overage Handling
    allow_overage = models.BooleanField(
        default=False,
        help_text="Allow usage beyond limit (with charges)"
    )
    overage_price = models.DecimalField(
        max_digits=10,
        decimal_places=6,
        null=True,
        blank=True,
        help_text="Override meter overage price"
    )

    # Alert Thresholds (percentage)
    alert_threshold_1 = models.IntegerField(
        default=80,
        help_text="First alert at N% usage"
    )
    alert_threshold_2 = models.IntegerField(
        default=90,
        help_text="Second alert at N% usage"
    )

    class Meta:
        db_table = 'metering_quota'
        unique_together = [['plan', 'meter_key'], ['tenant_id', 'meter_key']]
```

### **4.7 UsageAlert Model**

```python
class UsageAlert(SynaraImmutableLog):
    """
    Usage alert record per METER-001 §4.7.

    Immutable log of quota threshold breaches.
    """

    # Scope
    meter_key = models.CharField(max_length=100, db_index=True)

    # Alert Details
    alert_type = models.CharField(
        max_length=20,
        choices=[
            ('threshold_80', '80% Threshold'),
            ('threshold_90', '90% Threshold'),
            ('threshold_100', '100% Threshold'),
            ('overage', 'Overage'),
            ('quota_reset', 'Quota Reset'),
        ]
    )

    # Values at Alert Time
    current_usage = models.BigIntegerField()
    quota_limit = models.BigIntegerField()
    usage_percentage = models.FloatField()

    # Notification
    notification_sent = models.BooleanField(default=False)
    notification_id = models.UUIDField(null=True, blank=True)

    class Meta:
        db_table = 'metering_usage_alert'
        indexes = [
            models.Index(fields=['tenant_id', 'meter_key', 'created_at']),
        ]
```

---

## **5. METERING SERVICE**

### **5.1 MeteringService Interface**

```python
class MeteringService:
    """
    Core metering service per METER-001 §5.1.

    Handles usage recording, aggregation, and quota enforcement.
    All methods are tenant-aware per SEC-001 §5.2.
    """

    def record_usage(
        self,
        tenant_id: UUID,
        meter_key: str,
        quantity: int = 1,
        *,
        user_id: UUID = None,
        resource_type: str = '',
        resource_id: str = '',
        correlation_id: UUID = None,
        properties: dict = None,
        timestamp: datetime = None,
    ) -> UsageRecord:
        """
        Record a usage event.

        Args:
            tenant_id: Tenant context
            meter_key: Meter to increment
            quantity: Usage amount (default 1)
            user_id: Optional user attribution
            resource_type: Type of resource consumed
            resource_id: Specific resource identifier
            correlation_id: Link to causal chain
            properties: Additional metadata
            timestamp: Override timestamp (for backfill)

        Returns:
            Created UsageRecord
        """
        pass

    def check_quota(
        self,
        tenant_id: UUID,
        meter_key: str,
        requested_quantity: int = 1,
    ) -> QuotaCheckResult:
        """
        Check if usage is within quota.

        Args:
            tenant_id: Tenant context
            meter_key: Meter to check
            requested_quantity: Amount to consume

        Returns:
            QuotaCheckResult with allowed, remaining, limit

        Usage:
            result = metering.check_quota(tenant_id, 'api_calls', 1)
            if not result.allowed:
                raise QuotaExceededException(result.message)
        """
        pass

    def get_usage(
        self,
        tenant_id: UUID,
        meter_key: str,
        *,
        period_start: datetime = None,
        period_end: datetime = None,
    ) -> MeterReading:
        """
        Get current meter reading.

        Args:
            tenant_id: Tenant context
            meter_key: Meter to query
            period_start: Start of period (default: current billing period)
            period_end: End of period

        Returns:
            MeterReading with current value and quota
        """
        pass

    def get_all_usage(
        self,
        tenant_id: UUID,
        period_start: datetime = None,
    ) -> Dict[str, MeterReading]:
        """
        Get all meter readings for a tenant.

        Returns:
            Dictionary of meter_key → MeterReading
        """
        pass

    def get_subscription(
        self,
        tenant_id: UUID,
    ) -> TenantSubscription:
        """
        Get tenant's active subscription.
        """
        pass

    def get_entitlements(
        self,
        tenant_id: UUID,
    ) -> List[str]:
        """
        Get list of entitled features for tenant.

        Returns:
            List of feature keys: ['advanced_analytics', 'sso', ...]
        """
        pass

    def has_entitlement(
        self,
        tenant_id: UUID,
        feature_key: str,
    ) -> bool:
        """
        Check if tenant has specific entitlement.
        """
        pass
```

### **5.2 QuotaCheckResult**

```python
@dataclass
class QuotaCheckResult:
    """Result of quota check per METER-001 §5.2."""

    allowed: bool           # Can proceed with usage
    remaining: int          # Units remaining before quota
    limit: int              # Total quota limit
    current_usage: int      # Current usage in period
    limit_type: str         # 'hard', 'soft', 'unlimited'
    message: str            # Human-readable status
    allow_overage: bool     # Can exceed with charges
    overage_price: Decimal  # Price per unit over quota
```

### **5.3 Usage Recording Pipeline**

```
1. record_usage() called
      │
      ▼
2. Validate meter_key exists
      │
      ▼
3. Create UsageRecord (async write)
      │
      ▼
4. Update MeterReading (atomic increment)
      │
      ▼
5. Check alert thresholds
      │
      ├── 80% → Send warning notification
      ├── 90% → Send urgent notification
      └── 100% → Send limit notification
      │
      ▼
6. Emit metering.usage.recorded event
```

---

## **6. QUOTA ENFORCEMENT**

### **6.1 Enforcement Middleware**

```python
class QuotaEnforcementMiddleware:
    """
    Django middleware for quota enforcement per METER-001 §6.1.

    Checks quotas before expensive operations.
    """

    # Meters checked per endpoint pattern
    ENDPOINT_METERS = {
        '/api/v1/': 'api_calls',
        '/api/v1/documents/': 'document_operations',
        '/api/v1/ai/': 'ai_tokens',
    }

    def __call__(self, request):
        # Skip for unauthenticated requests
        if not hasattr(request, 'tenant'):
            return self.get_response(request)

        # Determine meter from endpoint
        meter_key = self._get_meter_for_path(request.path)
        if not meter_key:
            return self.get_response(request)

        # Check quota
        result = metering_service.check_quota(
            request.tenant.id,
            meter_key,
            requested_quantity=1
        )

        if not result.allowed and not result.allow_overage:
            return JsonResponse({
                'error': 'quota_exceeded',
                'message': result.message,
                'meter': meter_key,
                'limit': result.limit,
                'current': result.current_usage,
            }, status=429)

        # Record usage after successful response
        response = self.get_response(request)
        if response.status_code < 400:
            metering_service.record_usage(
                request.tenant.id,
                meter_key,
                user_id=request.user.id if request.user.is_authenticated else None,
                correlation_id=getattr(request, 'correlation_id', None),
            )

        return response
```

### **6.2 Decorator-Based Enforcement**

```python
def require_quota(meter_key: str, quantity: int = 1):
    """
    Decorator for quota-checked operations per METER-001 §6.2.

    Usage:
        @require_quota('ai_tokens', quantity=100)
        def generate_summary(document):
            ...
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Extract tenant from context
            tenant_id = get_current_tenant_id()

            result = metering_service.check_quota(
                tenant_id, meter_key, quantity
            )

            if not result.allowed:
                raise QuotaExceededException(
                    meter_key=meter_key,
                    limit=result.limit,
                    current=result.current_usage,
                )

            # Execute function
            response = func(*args, **kwargs)

            # Record usage
            metering_service.record_usage(
                tenant_id, meter_key, quantity
            )

            return response
        return wrapper
    return decorator
```

### **6.3 Entitlement Checks**

```python
def require_entitlement(feature_key: str):
    """
    Decorator for entitlement-gated features per METER-001 §6.3.

    Usage:
        @require_entitlement('advanced_analytics')
        def get_advanced_report():
            ...
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            tenant_id = get_current_tenant_id()

            if not metering_service.has_entitlement(tenant_id, feature_key):
                raise EntitlementRequiredException(
                    feature_key=feature_key,
                    message=f"Feature '{feature_key}' requires upgrade"
                )

            return func(*args, **kwargs)
        return wrapper
    return decorator
```

---

## **7. BILLING INTEGRATION**

### **7.1 Stripe Integration**

```python
class StripeIntegration:
    """
    Stripe billing integration per METER-001 §7.1.

    Handles subscription management and usage-based billing.
    """

    def sync_usage_to_stripe(
        self,
        tenant_id: UUID,
        billing_period_end: datetime,
    ) -> List[StripeUsageRecord]:
        """
        Sync usage records to Stripe for invoicing.

        Called at end of billing period or on subscription change.
        """
        pass

    def handle_webhook(self, event: dict) -> None:
        """
        Process Stripe webhook events.

        Events handled:
        - customer.subscription.created
        - customer.subscription.updated
        - customer.subscription.deleted
        - invoice.paid
        - invoice.payment_failed
        """
        pass

    def create_checkout_session(
        self,
        tenant_id: UUID,
        plan_code: str,
        billing_cycle: str,
    ) -> str:
        """
        Create Stripe Checkout session for plan upgrade.

        Returns:
            Checkout session URL
        """
        pass

    def create_portal_session(
        self,
        tenant_id: UUID,
    ) -> str:
        """
        Create Stripe Customer Portal session.

        Returns:
            Portal session URL
        """
        pass
```

### **7.2 Usage Report Generation**

```python
class UsageReport:
    """
    Usage report for billing per METER-001 §7.2.
    """

    tenant_id: UUID
    billing_period_start: datetime
    billing_period_end: datetime
    plan: SubscriptionPlan

    # Usage summary by meter
    meter_usage: Dict[str, MeterUsageSummary]

    # Cost breakdown
    base_cost: Decimal
    overage_cost: Decimal
    total_cost: Decimal

    # Details
    usage_records_count: int
    generated_at: datetime


@dataclass
class MeterUsageSummary:
    """Summary for a single meter."""

    meter_key: str
    meter_name: str
    total_usage: int
    quota_limit: int
    overage_quantity: int
    overage_cost: Decimal
    unit: str
```

---

## **8. EVENT INTEGRATION**

### **8.1 Usage Events (EVT-001 Compliant)**

```yaml
# Event: metering.usage.recorded
domain: metering
entity: usage
action: recorded
version: "1.0"
payload:
  tenant_id: uuid
  meter_key: string
  quantity: integer
  user_id: uuid        # nullable
  resource_type: string
  resource_id: string
  correlation_id: uuid # nullable
  recorded_at: datetime

# Event: metering.quota.exceeded
domain: metering
entity: quota
action: exceeded
version: "1.0"
payload:
  tenant_id: uuid
  meter_key: string
  current_usage: integer
  quota_limit: integer
  limit_type: string
  allow_overage: boolean

# Event: metering.subscription.changed
domain: metering
entity: subscription
action: changed
version: "1.0"
payload:
  tenant_id: uuid
  old_plan: string
  new_plan: string
  change_type: string  # upgrade, downgrade, cancel
  effective_at: datetime
```

---

## **9. STANDARD METERS**

### **9.1 System-Defined Meters**

| Meter Key | Unit | Aggregation | Reset | Description |
|-----------|------|-------------|-------|-------------|
| `api_calls` | requests | count | monthly | Total API requests |
| `storage_bytes` | bytes | sum | never | Storage consumption |
| `document_count` | documents | count | never | Total documents |
| `user_count` | users | unique | never | Active users |
| `ai_tokens` | tokens | sum | monthly | AI/LLM token usage |
| `export_rows` | rows | count | monthly | Data export volume |
| `webhook_calls` | calls | count | monthly | Outbound webhooks |
| `email_sent` | emails | count | monthly | Email notifications |

### **9.2 Standard Plans**

```yaml
plans:
  - code: free
    name: "Free"
    price_monthly: 0
    quotas:
      api_calls: 1000
      storage_bytes: 107374182400  # 100 GB
      document_count: 100
      user_count: 3
      ai_tokens: 0
    entitlements: []

  - code: starter
    name: "Starter"
    price_monthly: 29
    quotas:
      api_calls: 50000
      storage_bytes: 536870912000  # 500 GB
      document_count: 1000
      user_count: 10
      ai_tokens: 100000
    entitlements:
      - api_access
      - email_support

  - code: professional
    name: "Professional"
    price_monthly: 99
    quotas:
      api_calls: 500000
      storage_bytes: 2199023255552  # 2 TB
      document_count: unlimited
      user_count: 50
      ai_tokens: 1000000
    entitlements:
      - api_access
      - priority_support
      - advanced_analytics
      - custom_integrations

  - code: enterprise
    name: "Enterprise"
    price_monthly: custom
    quotas:
      api_calls: unlimited
      storage_bytes: unlimited
      document_count: unlimited
      user_count: unlimited
      ai_tokens: unlimited
    entitlements:
      - api_access
      - dedicated_support
      - advanced_analytics
      - custom_integrations
      - sso
      - audit_logs
      - sla_guarantee
```

---

## **10. IMPLEMENTATION CHECKLIST**

### **Phase 1: Foundation**
- [ ] Create `syn/metering/` Django app
- [ ] Implement SubscriptionPlan model (§4.1)
- [ ] Implement TenantSubscription model (§4.2)
- [ ] Implement MeterDefinition model (§4.3)
- [ ] Implement UsageRecord model (§4.4)
- [ ] Implement MeterReading model (§4.5)
- [ ] Implement Quota model (§4.6)
- [ ] Create MeteringService (§5.1)
- [ ] Seed standard meters and plans (§9)

### **Phase 2: Enforcement**
- [ ] Implement QuotaEnforcementMiddleware (§6.1)
- [ ] Implement @require_quota decorator (§6.2)
- [ ] Implement @require_entitlement decorator (§6.3)
- [ ] Add usage alert generation (§4.7)

### **Phase 3: Billing**
- [ ] Implement StripeIntegration (§7.1)
- [ ] Create checkout/portal endpoints
- [ ] Implement webhook handler
- [ ] Create UsageReport generation (§7.2)

### **Phase 4: UI & API**
- [ ] Create usage dashboard API
- [ ] Create billing settings API
- [ ] Create admin interfaces

---

## **11. CROSS-REFERENCES**

| Section | References |
|---------|------------|
| §4 Data Models | SEC-001 §5.2, SBL-001 §5 |
| §5 Service | SDK-001 §3, EVT-001 §3 |
| §6 Enforcement | GOV-001 §5, FLG-001 §6 |
| §7 Billing | External Stripe API |
| §8 Events | EVT-001 §3-4, CTG-001 §4 |
| §9 Standard Meters | ORG-001 §3-4 |

---

**Document Control:**
- **Author:** Claude (Systems Architect)
- **Reviewers:** Pending
- **Approval:** Pending
- **Next Review:** 2026-06-12
