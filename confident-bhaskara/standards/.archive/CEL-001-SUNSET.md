⟡ **CEL-001: CELERY TASK PATTERNS AND DISTRIBUTED EXECUTION STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-17
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- SBL-001 ≥ 1.0 (Biological Layering - Layer 10 Cascade §6.10)
- PRM-001 ≥ 1.0 (Primitive Architecture - Pure Functions §4)
- SYS-100 ≥ 1.0 (System of Systems - Event Bus §5.1.1)
- SEC-001 ≥ 1.0 (Security Architecture - Tenant Isolation §5.2)
- MOD-001 ≥ 1.0 (Django Model Patterns - Correlation ID §5)
- ISO 9001:2015 §8.5 (Production Process Control)
- SOC 2 (2023 TSC) CC7.2 (Monitoring)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

CEL-001 defines **Celery Task Patterns and Distributed Execution** for Synara—comprehensive strategies for asynchronous task processing, distributed worker coordination, and fault-tolerant execution:

- **Shared task registration** with consistent naming conventions (domain.entity.action)
- **Transaction-aware execution** with atomic operations and automatic rollback
- **Error categorization** for intelligent retry strategies and dead letter queue routing
- **Worker pool management** for isolated execution contexts and resource limits
- **Tenant-aware task routing** for data isolation and compliance (SEC-001 §5.2)
- **Observability integration** with correlation IDs, metrics, and distributed tracing

**Core Principle:**

> Celery tasks are asynchronous primitives—they extend Synara's event-driven architecture beyond the synchronous HTTP request/response cycle while maintaining the same guarantees for atomicity, traceability, and tenant isolation.

### **1.2 What are Celery Task Patterns?**

| Pattern | Problem Solved | Example Use Case |
|---------|---------------|------------------|
| **Named Shared Task** | Task discovery across modules | `@shared_task(name='qms.document.export_pdf')` |
| **Transaction Wrapper** | Partial commit on failure | Wrap task in `@transaction.atomic()` for rollback |
| **Idempotency Key** | Duplicate execution on retry | Store execution hash, skip if already processed |
| **Exponential Backoff** | Thundering herd on transient errors | Retry with delays: 1s, 2s, 4s, 8s, 16s |
| **Error Categorization** | Retry transient, DLQ permanent | Retry on network error, DLQ on validation error |
| **Tenant Context Injection** | Cross-tenant data leakage in workers | Pass tenant_id as task arg, inject into thread-local |
| **Dead Letter Queue** | Lost failed tasks | Route max-retry failures to DLQ for manual review |
| **Task Chaining** | Sequential async workflows | `task_a.apply_async() | task_b.s() | task_c.s()` |

### **1.3 Scope**

**Applies to:** All Celery tasks, async workers, background jobs, scheduled tasks (Celery Beat).

**Does NOT apply to:**
- Synchronous primitives executed via SBL-001 Layer 7 (Executor)
- HTTP request/response handlers (use MID-001 middleware instead)
- Management commands (separate context, manual transaction control)
- Real-time WebSocket handlers (use Django Channels, not Celery)

### **1.4 Celery vs. Primitives vs. Reflexes**

| Concept | Execution Context | Transaction Scope | Event Emission | Use Case |
|---------|------------------|------------------|----------------|----------|
| **Primitive (PRM-001)** | Synchronous, Layer 7 | Within reflex transaction | MUST NOT emit | Pure function, deterministic logic |
| **Reflex (REF-001)** | Synchronous, SBL-001 pipeline | Atomic per reflex | Layer 10 emits after commit | Event-driven workflow |
| **Celery Task (CEL-001)** | Asynchronous, worker pool | Atomic per task | MAY emit after commit | Background job, deferred execution |

**Key Distinction:** Primitives are pure functions executed synchronously. Celery tasks are asynchronous units of work executed outside the HTTP request cycle.

**Integration Point:** Primitives MAY delegate to Celery tasks for long-running operations (e.g., PDF generation, email sending), but MUST NOT block on task completion (violates PRM-001 pure function contract).

---

## **2. NORMATIVE REFERENCES**

### **2.1 Foundation Standards**

**SBL-001: Biological Layering**
- **§6.10** - Layer 10 (Cascade) emits events that MAY trigger Celery tasks
- **§6.7** - Primitives MUST NOT emit events; Celery tasks MUST NOT execute at Layer 7
- **§5** - PipelinePacket includes correlation_id passed to async tasks
- **§6.2** - Layer 2 (Governance) does NOT evaluate Celery tasks (separate context)

**PRM-001: Primitive Architecture**
- **§4.1** - Pure function contract: Primitives MUST NOT block on Celery task results
- **§4.3** - Primitives MAY delegate to Celery tasks via `.apply_async()` but return immediately
- **§10** - Primitives MUST NOT emit events; Celery tasks MAY emit events after commit

**SYS-100: System of Systems**
- **§5.1.1** - Event Bus contract: Celery tasks subscribe to events for async processing
- **§5.1.6** - Background Processing System defined in SYS-100 maps to Celery workers
- **§13.3** - Audit trail requirements: Celery tasks MUST log correlation_id

**MOD-001: Django Model Patterns**
- **§5** - Correlation ID Architecture: Celery tasks MUST propagate correlation_id
- **§8** - Model signals MAY trigger Celery tasks (e.g., post_save → send_notification.delay())

### **2.2 Component Standards**

**SEC-001** - §5.2.1 Tenant isolation requires tenant_id passed to every Celery task
**MGR-001** - §4.2 TenantMiddleware does NOT apply to workers; use manual tenant context
**EVT-001** - Event payloads passed to Celery tasks MUST include correlation_id
**AUD-001** - Audit trails MUST include task_id for Celery task execution tracking

### **2.3 External Standards**

**ISO 9001:2015 §8.5** - Production process control requires retry limits and DLQ routing
**SOC 2 CC7.2** - Monitoring and observability require task metrics and failure alerting

---

## **3. TERMINOLOGY**

**Celery Task** - Asynchronous unit of work executed by distributed worker pool. Defined with `@shared_task` decorator.

**Shared Task** - Task registered with explicit name for cross-module discovery. Example: `@shared_task(name='qms.document.export')`.

**Worker Pool** - Isolated process pool executing Celery tasks. Configured with concurrency, queue routing, resource limits.

**Broker** - Message queue routing tasks to workers. Synara uses Redis for low latency.

**Result Backend** - Storage for task return values. Synara uses Redis for ephemeral results, PostgreSQL for persistent results.

**Idempotency** - Property ensuring duplicate task execution produces same result. Achieved via idempotency keys or database constraints.

**Transient Error** - Temporary failure (network timeout, DB connection lost). SHOULD retry with exponential backoff.

**Permanent Error** - Non-recoverable failure (validation error, invalid data). MUST route to Dead Letter Queue after single attempt.

**Dead Letter Queue (DLQ)** - Queue for tasks exceeding max retries. Requires manual review and remediation.

**Exponential Backoff** - Retry delay strategy: `delay = base_delay * (2 ** retry_count)`. Prevents thundering herd.

**Soft Time Limit** - Grace period before task termination. Task receives `SoftTimeLimitExceeded` exception for cleanup.

**Hard Time Limit** - Absolute task timeout. Worker process killed via SIGKILL. No cleanup possible.

**Eager Mode** - Synchronous task execution for testing. Bypasses broker and executes in-process.

**Correlation ID** - UUID tracing task execution across workers. Propagated from HTTP request (MID-001) or event (SBL-001).

**Tenant Context** - Thread-local state containing tenant_id for data isolation. Manually injected in workers (no middleware).

**Atomic Transaction** - Database transaction wrapping task execution. Rollback on exception, commit on success.

**Ack Late** - Broker acknowledgment AFTER task completion. Ensures redelivery on worker crash (at-least-once delivery).

**Task Routing** - Queue assignment based on task name, priority, tenant_id. Enables worker specialization.

---

## **4. NAMED SHARED TASKS**

### **4.1 Pattern Overview**

**Problem:** Celery auto-generates task names from module paths (`myapp.tasks.send_email`). Module refactoring breaks task routing.

**Solution:** Explicit task names using `@shared_task(name='...')` with domain.entity.action convention (aligned with EVT-001).

**Benefit:** Task names stable across module reorganization. Cross-module task invocation without import coupling.

### **4.2 Task Naming Convention**

**Format:** `domain.entity.action[.qualifier]`

**Examples:**
- `qms.document.export_pdf` - Export document to PDF
- `qms.audit.generate_report` - Generate audit compliance report
- `qms.notification.send_email` - Send email notification
- `core.system.cleanup_temp_files` - System maintenance task
- `integration.sfdc.sync_account` - External system integration

**Alignment with EVT-001:** Task names mirror event names for consistency. Event `qms.document.exported` may trigger task `qms.document.export_pdf`.

### **4.3 Task Registration**

**Mandatory @shared_task with explicit name:**

```python
# syn/tasks/document.py
from celery import shared_task
from django.db import transaction
import logging

logger = logging.getLogger(__name__)

@shared_task(
    name='qms.document.export_pdf',
    bind=True,  # Pass task instance as first arg
    max_retries=3,
    autoretry_for=(ConnectionError, TimeoutError),  # Transient errors
    retry_backoff=True,  # Exponential backoff
    retry_backoff_max=600,  # 10 minutes max delay
    retry_jitter=True,  # Add randomness to prevent thundering herd
    acks_late=True,  # Acknowledge after completion
    time_limit=3600,  # 1 hour hard limit
    soft_time_limit=3300,  # 55 minutes soft limit
)
@transaction.atomic
def export_pdf(self, document_id, tenant_id, correlation_id):
    """
    Export document to PDF asynchronously.

    Args:
        document_id (UUID): Document primary key
        tenant_id (UUID): Tenant for isolation (SEC-001 §5.2)
        correlation_id (UUID): Trace ID from request (MOD-001 §5)

    Returns:
        dict: {'pdf_url': str, 'size_bytes': int}

    Raises:
        DocumentNotFound: Permanent error, route to DLQ
        ExternalServiceError: Transient error, retry with backoff
    """
    from syn.middleware.tenant import set_current_tenant, clear_current_tenant

    try:
        set_current_tenant(tenant_id)
        logger.info(f"Task started: {correlation_id} | document={document_id}")

        document = Document.tenant_objects.get(id=document_id)
        pdf_data = generate_pdf(document)
        pdf_url = upload_to_storage(pdf_data, f"{document_id}.pdf")

        document.pdf_url = pdf_url
        document.save()

        logger.info(f"Task completed: {correlation_id}")
        return {'pdf_url': pdf_url, 'size_bytes': len(pdf_data)}

    finally:
        clear_current_tenant()
```

### **4.4 Task Invocation**

**Asynchronous execution (recommended):**
```python
from syn.tasks.document import export_pdf

# From primitive or view
result = export_pdf.apply_async(
    args=[document_id, tenant_id, correlation_id],
    countdown=10,  # Delay 10 seconds
    expires=3600,  # Expire after 1 hour if not executed
)

# Do NOT block on result in primitives (violates PRM-001)
```

**Synchronous execution (testing only):**
```python
# In tests with CELERY_TASK_ALWAYS_EAGER=True
result = export_pdf(document_id, tenant_id, correlation_id)
assert result['pdf_url'].endswith('.pdf')
```

### **4.5 Task Metadata**

**All tasks MUST include:**
- `tenant_id` (UUID) - For data isolation (SEC-001 §5.2.1)
- `correlation_id` (UUID) - For distributed tracing (MOD-001 §5)
- `triggered_by` (str, optional) - Event name or user ID triggering task

**Example payload:**
```python
export_pdf.apply_async(
    args=[document_id],
    kwargs={
        'tenant_id': str(tenant_id),
        'correlation_id': str(correlation_id),
        'triggered_by': 'qms.document.created',
    }
)
```

### **4.6 Task Routing**

**Route tasks to specialized queues:**

```python
# celeryconfig.py
task_routes = {
    'qms.document.export_pdf': {'queue': 'document_processing'},
    'qms.notification.*': {'queue': 'notifications'},
    'qms.audit.*': {'queue': 'compliance'},
    'integration.*': {'queue': 'external_apis'},
}

# Start workers with specific queues
# celery -A synara worker -Q document_processing -c 4
# celery -A synara worker -Q notifications -c 10
```

**Benefits:**
- Resource isolation (PDF workers with high memory)
- Priority handling (notifications high priority)
- Tenant-specific workers (dedicated queue per tenant)

---

## **5. TRANSACTION WRAPPING**

### **5.1 Pattern Overview**

**Problem:** Task failure leaves database in inconsistent state (partial commits).

**Solution:** Wrap task body in `@transaction.atomic()` for automatic rollback on exception.

**Guarantees:**
- Atomicity: All-or-nothing database changes
- Isolation: Concurrent tasks see committed state
- Durability: Committed changes survive worker crashes

### **5.2 Transaction-Wrapped Task**

**Mandatory pattern for tasks modifying database:**

```python
from celery import shared_task
from django.db import transaction
import logging

logger = logging.getLogger(__name__)

@shared_task(name='qms.document.approve', bind=True, max_retries=3)
@transaction.atomic  # CRITICAL: Wrap entire task body
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    """Approve document with atomic transaction."""
    from syn.middleware.tenant import set_current_tenant, clear_current_tenant

    try:
        set_current_tenant(tenant_id)
        document = Document.tenant_objects.get(id=document_id)

        # Validation (raises exception on failure → rollback)
        if document.status != 'pending_approval':
            raise InvalidStateTransition(f"Document {document_id} not pending")

        # Update document
        document.status = 'approved'
        document.approved_by_id = approver_id
        document.approved_at = timezone.now()
        document.save()

        # Create audit trail (part of same transaction)
        AuditLog.objects.create(
            tenant_id=tenant_id,
            entity_type='document',
            entity_id=document_id,
            action='approved',
            user_id=approver_id,
            correlation_id=correlation_id,
        )

        # Transaction commits HERE (on successful return)
        logger.info(f"Document approved: {document_id} | {correlation_id}")
        return {'document_id': document_id, 'status': 'approved'}

    except InvalidStateTransition as e:
        logger.error(f"Invalid state transition: {e} | {correlation_id}")
        raise  # Transaction rolls back, routes to DLQ

    except Exception as e:
        logger.warning(f"Task failed, retrying: {e} | {correlation_id}")
        raise self.retry(exc=e, countdown=60 * (2 ** self.request.retries))

    finally:
        clear_current_tenant()
```

### **5.3 Transaction Anti-Patterns**

**ANTI-PATTERN: Transaction before task decorator**
```python
# WRONG: Transaction commits before retry logic executes
@transaction.atomic
@shared_task(name='qms.document.approve')
def approve_document(...):
    pass  # Transaction commits on return, then retry logic runs
```

**CORRECT: Task decorator first**
```python
@shared_task(name='qms.document.approve', bind=True, max_retries=3)
@transaction.atomic
def approve_document(self, ...):
    pass  # Retry logic wraps transaction, sees fresh state on each attempt
```

**ANTI-PATTERN: Emitting events before transaction commit**
```python
@shared_task(name='qms.document.approve')
@transaction.atomic
def approve_document(...):
    document.status = 'approved'
    document.save()

    # WRONG: Event emitted BEFORE transaction commit
    Cortex.publish('qms.document.approved', {'id': document.id})
```

**CORRECT: Emit events in on_commit hook**
```python
@shared_task(name='qms.document.approve')
@transaction.atomic
def approve_document(...):
    document.status = 'approved'
    document.save()

    # CORRECT: Event emitted AFTER successful commit
    transaction.on_commit(
        lambda: Cortex.publish('qms.document.approved', {'id': document.id})
    )
```

### **5.4 Nested Transactions with Savepoints**

**Use savepoints for partial rollback:**

```python
@shared_task(name='qms.document.bulk_import')
@transaction.atomic  # Outer transaction
def bulk_import(file_path, tenant_id, correlation_id):
    """Import documents with savepoints for partial success."""
    documents = parse_file(file_path)
    imported = []
    errors = []

    for doc_data in documents:
        try:
            with transaction.atomic():  # Inner transaction = savepoint
                document = Document.objects.create(
                    tenant_id=tenant_id,
                    title=doc_data['title'],
                    content=doc_data['content'],
                )
                imported.append(document.id)
        except Exception as e:
            errors.append({'data': doc_data, 'error': str(e)})

    logger.info(f"Imported {len(imported)} documents, {len(errors)} errors")
    return {'imported': imported, 'errors': errors}
```

---

## **6. ERROR CATEGORIZATION**

### **6.1 Pattern Overview**

**Problem:** Retrying permanent errors (validation failures) wastes resources. Not retrying transient errors (network timeouts) loses data.

**Solution:** Categorize errors into transient (retry), permanent (DLQ), and fatal (alert). Configure retry strategies per category.

**Benefits:**
- Efficient resource usage (no retry for permanent errors)
- Fault tolerance (automatic retry for transient errors)
- Operational visibility (alerts for fatal errors)

### **6.2 Error Categories**

| Category | Description | Retry Strategy | DLQ Routing | Alert |
|----------|-------------|----------------|-------------|-------|
| **Transient** | Network timeout, DB connection lost, rate limit | Exponential backoff, max 3-5 retries | No | No |
| **Permanent** | Validation error, NotFound, invalid state | No retry, route to DLQ immediately | Yes | No |
| **Fatal** | Code bug, unhandled exception, resource exhausted | No retry, route to DLQ, raise alert | Yes | Yes |
| **Retriable** | External API 5xx, temporary file lock | Linear backoff, max 10 retries | After max retries | No |

### **6.3 Transient Error Handling**

**Auto-retry with exponential backoff:**

```python
from celery import shared_task
from requests.exceptions import ConnectionError, Timeout

@shared_task(
    name='integration.sfdc.sync_account',
    bind=True,
    max_retries=5,
    autoretry_for=(ConnectionError, Timeout),  # Transient errors
    retry_backoff=True,  # Exponential: 1s, 2s, 4s, 8s, 16s
    retry_backoff_max=600,  # Cap at 10 minutes
    retry_jitter=True,  # Add ±10% randomness
)
def sync_account(self, account_id, tenant_id, correlation_id):
    """Sync account to Salesforce with transient error retry."""
    try:
        response = sfdc_client.update_account(account_id, data)
        return {'status': 'synced', 'sfdc_id': response['id']}
    except (ConnectionError, Timeout) as e:
        logger.warning(f"Transient error, retrying: {e} | {correlation_id}")
        raise  # Celery auto-retries
    except SalesforceAPIError as e:
        logger.error(f"Permanent SFDC error: {e} | {correlation_id}")
        raise  # No retry, DLQ routing
```

### **6.4 Permanent Error Handling**

**Fail fast without retry:**

```python
@shared_task(
    name='qms.document.validate',
    bind=True,
    max_retries=0,  # No retry for validation errors
    throws=(ValidationError,),  # Expected permanent errors
)
def validate_document(self, document_id, tenant_id, correlation_id):
    """Validate document schema. Permanent errors route to DLQ immediately."""
    try:
        document = Document.objects.get(id=document_id)

        if not document.content:
            raise ValidationError("Content required")

        document.validated = True
        document.save()
        return {'status': 'valid', 'document_id': document_id}

    except ValidationError as e:
        logger.error(f"Validation failed: {e} | {correlation_id}")
        raise  # No retry, DLQ routing
```

### **6.5 Custom Retry Logic**

**Manual retry with custom backoff:**

```python
@shared_task(name='qms.external.fetch_data', bind=True, max_retries=10)
def fetch_data(self, url, tenant_id, correlation_id):
    """Fetch data from external API with custom retry logic."""
    try:
        response = requests.get(url, timeout=30)

        if response.status_code == 429:
            # Rate limited: retry with longer delay
            retry_after = int(response.headers.get('Retry-After', 300))
            logger.warning(f"Rate limited, retrying in {retry_after}s")
            raise self.retry(countdown=retry_after, max_retries=10)

        if 500 <= response.status_code < 600:
            # Server error: exponential backoff
            delay = 60 * (2 ** self.request.retries)
            logger.warning(f"Server error, retrying in {delay}s")
            raise self.retry(countdown=delay, max_retries=5)

        response.raise_for_status()
        return response.json()

    except Exception as e:
        logger.error(f"Fetch failed: {e} | {correlation_id}")
        raise  # Permanent error, DLQ routing
```

### **6.6 Dead Letter Queue (DLQ)**

**Route failed tasks to DLQ for manual review:**

```python
# celeryconfig.py
from kombu import Queue, Exchange

# Define DLQ exchange and queue
dead_letter_exchange = Exchange('dlq', type='topic')
dead_letter_queue = Queue('dead_letter_queue', dead_letter_exchange, routing_key='dlq.#')

# Task queues with DLQ routing
task_queues = (
    Queue('default', Exchange('default'), routing_key='default',
          queue_arguments={
              'x-dead-letter-exchange': 'dlq',
              'x-dead-letter-routing-key': 'dlq.default',
          }),
    dead_letter_queue,
)
```

**Monitor and replay DLQ tasks:**
```python
from celery import current_app

def inspect_dlq():
    """List tasks in dead letter queue."""
    with current_app.connection_or_acquire() as conn:
        queue = conn.SimpleQueue('dead_letter_queue')
        messages = []
        while True:
            msg = queue.get(block=False, timeout=1)
            if msg is None:
                break
            messages.append(msg.payload)
        return messages

def replay_dlq_task(task_payload):
    """Manually replay task from DLQ after fixing root cause."""
    task_name = task_payload['task']
    task = current_app.tasks[task_name]
    task.apply_async(args=task_payload['args'], kwargs=task_payload['kwargs'])
```

### **6.7 Error Monitoring and Alerting**

**Integrate with Sentry for fatal error alerting:**

```python
from celery.signals import task_failure
import sentry_sdk

@task_failure.connect
def handle_task_failure(sender=None, task_id=None, exception=None, **kwargs):
    """Capture fatal task failures in Sentry."""
    # Ignore transient errors (will retry)
    if isinstance(exception, (ConnectionError, TimeoutError)):
        return

    # Fatal error: capture in Sentry
    sentry_sdk.capture_exception(exception)

    # Alert on-call engineer for critical tasks
    if sender.name.startswith('qms.compliance.'):
        alert_oncall(f"Critical task failed: {sender.name} | {task_id}")
```

---

## **7. TESTING**

### **7.1 Test Scope**

**All Celery tasks MUST have:**
- Unit tests with eager mode (synchronous execution)
- Retry logic tests (simulate transient errors)
- Transaction rollback tests (simulate failures)
- Tenant isolation tests (prevent cross-tenant leakage)

### **7.2 Eager Mode Testing**

**Synchronous task execution for fast unit tests:**

```python
# conftest.py
import pytest
from django.conf import settings

@pytest.fixture
def celery_eager_mode():
    """Run Celery tasks synchronously in tests."""
    settings.CELERY_TASK_ALWAYS_EAGER = True
    settings.CELERY_TASK_EAGER_PROPAGATES = True
    yield
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_TASK_EAGER_PROPAGATES = False
```

```python
# test_document_tasks.py
import pytest

@pytest.mark.django_db
def test_export_pdf_success(celery_eager_mode, tenant, document):
    """Test successful PDF export in eager mode."""
    result = export_pdf(document.id, tenant.id, correlation_id='test-123')

    assert result['pdf_url'].endswith('.pdf')
    assert result['size_bytes'] > 0

    document.refresh_from_db()
    assert document.pdf_generated is True
```

### **7.3 Transaction Rollback Testing**

**Verify rollback on task failure:**

```python
@pytest.mark.django_db
def test_approve_document_rollback_on_error(celery_eager_mode, tenant, document):
    """Test transaction rollback on validation error."""
    document.status = 'draft'  # Not pending_approval
    document.save()

    initial_audit_count = AuditLog.objects.count()

    with pytest.raises(InvalidStateTransition):
        approve_document(document.id, user.id, tenant.id, 'test-123')

    # Verify: no database changes (rollback)
    document.refresh_from_db()
    assert document.status == 'draft'
    assert AuditLog.objects.count() == initial_audit_count
```

### **7.4 Retry Logic Testing**

**Simulate transient errors and verify retry:**

```python
from unittest.mock import patch, MagicMock

@pytest.mark.django_db
def test_sync_account_retries_on_connection_error(celery_eager_mode):
    """Test retry on transient ConnectionError."""
    mock_client = MagicMock()
    mock_client.update_account.side_effect = [
        ConnectionError("Connection timeout"),
        ConnectionError("Connection timeout"),
        {'id': 'sfdc-123', 'status': 'synced'},  # Success on 3rd attempt
    ]

    with patch('syn.tasks.integration.sfdc_client', mock_client):
        result = sync_account('account-123', tenant.id, 'test-123')

    assert result['status'] == 'synced'
    assert mock_client.update_account.call_count == 3
```

### **7.5 Tenant Isolation Testing**

**Verify tenant context prevents cross-tenant access:**

```python
@pytest.mark.django_db
def test_task_enforces_tenant_isolation(celery_eager_mode, tenant_a, tenant_b):
    """Test task cannot access cross-tenant data."""
    doc_a = Document.objects.create(tenant_id=tenant_a.id, title="Doc A")

    with pytest.raises(Document.DoesNotExist):
        # Task sets tenant_b context, queries tenant_objects (auto-filtered)
        approve_document(doc_a.id, user.id, tenant_b.id, 'test-123')
```

### **7.6 Test Coverage Requirements**

**Minimum coverage per task:**
- 100% line coverage for task body
- 100% branch coverage for error handling
- All retry paths tested (transient, permanent, max retries)
- All transaction boundaries tested (commit, rollback)
- Tenant isolation verified

---

## **7. ANTI-PATTERNS**

### **7.1 Overview**

This section documents **forbidden patterns** in Celery task implementation that violate CEL-001 requirements, compromise data integrity, or create security vulnerabilities. Each anti-pattern includes:

- ❌ **FORBIDDEN:** The incorrect implementation
- ✅ **CORRECT:** The compliant alternative
- **Why This is Wrong:** Technical explanation of the violation
- **Why This is Better:** Benefits of the correct approach
- **Enforcement:** Detection and prevention mechanisms

**Anti-Pattern Categories:**
- Task definition and registration failures
- Transaction boundary violations
- Tenant context leakage
- Retry and error handling misconfigurations
- Event emission timing violations
- Performance anti-patterns

---

### **7.2 Missing @transaction.atomic Wrapper**

❌ **FORBIDDEN: Task modifies database without transaction wrapper**

```python
@shared_task(name='qms.document.approve', bind=True)
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    """Approve document WITHOUT transaction wrapper (WRONG)."""
    document = Document.objects.get(id=document_id)
    document.status = 'approved'
    document.save()  # Partial commit if audit log fails!

    AuditLog.objects.create(
        entity_id=document_id,
        action='approved',
        user_id=approver_id,
    )  # If this fails, document remains approved but no audit trail
```

✅ **CORRECT: Wrap task in @transaction.atomic**

```python
@shared_task(name='qms.document.approve', bind=True)
@transaction.atomic  # CRITICAL: All-or-nothing commit
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    """Approve document with atomic transaction."""
    document = Document.objects.get(id=document_id)
    document.status = 'approved'
    document.save()

    AuditLog.objects.create(
        entity_id=document_id,
        action='approved',
        user_id=approver_id,
    )  # Both save() and create() commit together or rollback together
```

**Why This is Wrong:**
- Partial commits leave database in inconsistent state (approved document without audit trail)
- Retry logic sees incorrect state (document already approved, audit missing)
- Violates CEL-001 §5.2 transaction wrapping requirement
- Compliance violation: AUD-001 requires complete audit trails

**Why This is Better:**
- Atomic guarantee: Either both operations succeed or both roll back
- Retry safety: Each retry sees clean state
- Audit compliance: No approved documents without audit trail
- Data integrity: Consistent state across related entities

**Enforcement:**
- Pre-commit hook: `scripts/check_celery_transactions.py` detects DB-modifying tasks without `@transaction.atomic`
- Code review checklist: Verify all tasks with `.save()`, `.create()`, `.update()` have transaction wrapper
- CI/CD: Fails build if task modifies database without `@transaction.atomic` decorator

---

### **7.3 Transaction Decorator in Wrong Order**

❌ **FORBIDDEN: @transaction.atomic before @shared_task**

```python
@transaction.atomic  # WRONG ORDER: Transaction commits before retry logic!
@shared_task(name='qms.document.approve', bind=True, max_retries=3)
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    document = Document.objects.get(id=document_id)
    document.status = 'approved'
    document.save()

    raise Exception("Simulated failure")  # Transaction already committed!
```

✅ **CORRECT: @shared_task first, then @transaction.atomic**

```python
@shared_task(name='qms.document.approve', bind=True, max_retries=3)
@transaction.atomic  # CORRECT: Retry logic wraps transaction
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    document = Document.objects.get(id=document_id)
    document.status = 'approved'
    document.save()

    raise Exception("Simulated failure")  # Transaction rolls back, retry sees clean state
```

**Why This is Wrong:**
- Decorator order matters: `@transaction.atomic` before `@shared_task` means transaction executes first, commits on return, THEN retry logic runs
- Retry sees committed state from previous attempt (duplicate approvals)
- Violates CEL-001 §5.3 anti-pattern prohibition
- Database corruption: Retries compound instead of replacing previous attempts

**Why This is Better:**
- Correct decorator order: Retry logic wraps transaction, each retry gets fresh transaction
- Retry safety: Rollback on failure ensures clean state for next attempt
- Idempotency: Each retry operates on same initial state
- Compliance: Follows CEL-001 §5.2 transaction wrapper pattern

**Enforcement:**
- Pre-commit hook: AST analysis detects `@transaction.atomic` above `@shared_task`
- Code review: Verify decorator order in all transaction-wrapped tasks
- CI linter: `celery-lint` enforces `@shared_task` → `@transaction.atomic` order

---

### **7.4 Missing Tenant Context Cleanup**

❌ **FORBIDDEN: Setting tenant context without finally block**

```python
@shared_task(name='qms.document.export_pdf', bind=True)
@transaction.atomic
def export_pdf(self, document_id, tenant_id, correlation_id):
    set_current_tenant(tenant_id)  # Set context

    document = Document.tenant_objects.get(id=document_id)
    pdf_data = generate_pdf(document)

    clear_current_tenant()  # NOT executed if exception occurs!
    return {'pdf_url': upload_to_storage(pdf_data)}
```

✅ **CORRECT: Always use try/finally for tenant context**

```python
@shared_task(name='qms.document.export_pdf', bind=True)
@transaction.atomic
def export_pdf(self, document_id, tenant_id, correlation_id):
    set_current_tenant(tenant_id)

    try:
        document = Document.tenant_objects.get(id=document_id)
        pdf_data = generate_pdf(document)
        return {'pdf_url': upload_to_storage(pdf_data)}
    finally:
        clear_current_tenant()  # CRITICAL: Always executes
```

**Why This is Wrong:**
- Exception during task execution leaves tenant context active in worker thread
- Next task in same worker thread inherits wrong tenant context (cross-tenant data leakage)
- Violates SEC-001 §5.2 tenant isolation requirement
- Security vulnerability: Tenant A's task may access Tenant B's data

**Why This is Better:**
- `finally` block guarantees tenant context cleanup even on exception
- Thread safety: Each task starts with clean context
- Security compliance: Prevents cross-tenant data leakage
- Worker pool hygiene: Threads return to neutral state

**Enforcement:**
- Pre-commit hook: Detects `set_current_tenant()` without matching `finally: clear_current_tenant()`
- Security audit: Tenant isolation tests verify context cleanup (CEL-001 §7.5)
- CI/CD: Blocks PR merge if tenant context not cleared in finally block

---

### **7.5 Auto-Generated Task Names**

❌ **FORBIDDEN: Letting Celery auto-generate task names from module paths**

```python
# syn/tasks/document.py
from celery import shared_task

@shared_task  # Auto-generated name: "syn.tasks.document.export_pdf"
def export_pdf(document_id, tenant_id, correlation_id):
    """Export document to PDF."""
    pass

# Problem: Refactoring to syn/tasks/documents/export.py breaks task routing!
```

✅ **CORRECT: Explicit task names with domain.entity.action convention**

```python
from celery import shared_task

@shared_task(name='qms.document.export_pdf')  # Stable, explicit name
def export_pdf(document_id, tenant_id, correlation_id):
    """Export document to PDF."""
    pass

# Safe refactoring: Module path can change, task name remains stable
```

**Why This is Wrong:**
- Auto-generated names couple task routing to module structure
- Refactoring breaks task invocation (tasks queued with old name fail)
- Violates CEL-001 §4.2 explicit naming requirement
- Operational risk: Module reorganization causes production outages

**Why This is Better:**
- Explicit names decouple task identity from implementation location
- Refactoring-safe: Move files freely without breaking task routing
- Consistency: Aligned with EVT-001 event naming (domain.entity.action)
- Discovery: Task registry shows human-readable names

**Enforcement:**
- Pre-commit hook: Detects `@shared_task` without `name=` parameter
- Code review checklist: Verify all tasks have explicit names following domain.entity.action convention
- CI/CD: `python manage.py check_celery_tasks --validate-names` fails build on auto-generated names

---

### **7.6 Blocking on Task Results in Primitives**

❌ **FORBIDDEN: Blocking on task.get() in primitives**

```python
# PRM-001 Primitive (Layer 7: Executor)
def document_export_primitive(document_id, tenant_id, correlation_id):
    """Primitive delegates to Celery task and BLOCKS (WRONG)."""
    result = export_pdf.apply_async([document_id, tenant_id, correlation_id])

    pdf_url = result.get(timeout=60)  # BLOCKS for up to 60 seconds!
    return {'pdf_url': pdf_url}  # Violates PRM-001 pure function contract
```

✅ **CORRECT: Primitives delegate without blocking**

```python
def document_export_primitive(document_id, tenant_id, correlation_id):
    """Primitive delegates to Celery task asynchronously."""
    export_pdf.apply_async([document_id, tenant_id, correlation_id])

    # Return immediately, task runs asynchronously
    return {'status': 'export_queued', 'document_id': document_id}
```

**Why This is Wrong:**
- Primitives MUST be pure functions (PRM-001 §4.1) - blocking violates contract
- HTTP request hangs while waiting for task completion (poor UX)
- Worker pool exhaustion: Blocking ties up worker threads
- Cascading failures: Task failure propagates to HTTP response

**Why This is Better:**
- Asynchronous delegation: Primitive returns immediately, task runs in background
- Scalability: HTTP workers not blocked waiting for background jobs
- Fault tolerance: Task failures don't affect HTTP response
- User experience: Fast response, poll for completion or use webhooks

**Enforcement:**
- Pre-commit hook: Detects `.get()`, `.wait()`, `.result()` on AsyncResult in primitives
- Code review: Flag any `result.get()` in SBL-001 Layer 7 code
- CI linter: `primitive-lint` enforces async task delegation without blocking

---

### **7.7 Missing Retry Configuration for Transient Errors**

❌ **FORBIDDEN: No retry configuration for network/API tasks**

```python
@shared_task(name='integration.sfdc.sync_account')
def sync_account(account_id, tenant_id, correlation_id):
    """Sync account to Salesforce WITHOUT retry config (WRONG)."""
    response = sfdc_client.update_account(account_id, data)

    # Problem: ConnectionError fails task permanently, lost sync!
    return {'sfdc_id': response['id']}
```

✅ **CORRECT: Configure retry for transient errors**

```python
@shared_task(
    name='integration.sfdc.sync_account',
    bind=True,
    max_retries=5,
    autoretry_for=(ConnectionError, Timeout, requests.HTTPError),  # Transient errors
    retry_backoff=True,  # Exponential backoff
    retry_backoff_max=600,  # 10 minutes max
    retry_jitter=True,  # Add randomness
)
def sync_account(self, account_id, tenant_id, correlation_id):
    """Sync account to Salesforce with retry for transient errors."""
    try:
        response = sfdc_client.update_account(account_id, data)
        return {'sfdc_id': response['id']}
    except (ConnectionError, Timeout) as e:
        logger.warning(f"Transient error, retrying: {e}")
        raise  # Celery auto-retries
```

**Why This is Wrong:**
- Transient errors (network timeouts, rate limits) fail tasks permanently
- Lost work: Data sync never completes even though error is temporary
- Violates CEL-001 §6.3 transient error handling requirement
- Operational burden: Manual task replay required

**Why This is Better:**
- Automatic retry with exponential backoff handles transient failures gracefully
- Fault tolerance: Temporary network issues resolve without manual intervention
- Efficient retries: Exponential backoff prevents thundering herd
- Compliance: CEL-001 §6.2 error categorization

**Enforcement:**
- Code review: Verify all tasks calling external APIs have retry configuration
- CI linter: Detects tasks making HTTP requests without `autoretry_for`
- Monitoring: Alert on tasks with 0% retry rate (likely missing retry config)

---

### **7.8 Emitting Events Before Transaction Commit**

❌ **FORBIDDEN: Publishing events before transaction commits**

```python
@shared_task(name='qms.document.approve', bind=True)
@transaction.atomic
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    document = Document.objects.get(id=document_id)
    document.status = 'approved'
    document.save()

    # WRONG: Event emitted BEFORE transaction commits
    Cortex.publish('qms.document.approved', {'id': document.id})

    raise Exception("Simulated failure")  # Transaction rolls back, but event already sent!
```

✅ **CORRECT: Emit events in on_commit hook**

```python
@shared_task(name='qms.document.approve', bind=True)
@transaction.atomic
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    document = Document.objects.get(id=document_id)
    document.status = 'approved'
    document.save()

    # CORRECT: Event emitted AFTER successful commit
    transaction.on_commit(
        lambda: Cortex.publish('qms.document.approved', {'id': document.id})
    )

    # If exception occurs, transaction rolls back and on_commit hook NOT executed
```

**Why This is Wrong:**
- Event published before database commit creates phantom events
- Downstream subscribers process event, query database, see stale state
- Transaction rollback leaves event consumers with incorrect data
- Violates CEL-001 §5.3 event emission timing requirement
- Data integrity violation: Events claim changes that never persisted

**Why This is Better:**
- `transaction.on_commit()` guarantees event emission only after successful commit
- Consistency: Events always reflect actual persisted state
- Reliability: Transaction rollback prevents phantom event publication
- Compliance: SBL-001 §6.10 Layer 10 (Cascade) emits after commit

**Enforcement:**
- Pre-commit hook: Detects `Cortex.publish()`, `emit_event()` outside `transaction.on_commit()` in tasks
- Code review: Verify all event emissions wrapped in `on_commit()` hook
- CI linter: AST analysis flags event publication in transaction-wrapped tasks without `on_commit()`

---

### **7.9 Anti-Pattern Detection Checklist**

**Before deploying Celery tasks, verify:**

- [ ] All tasks have explicit names: `@shared_task(name='domain.entity.action')`
- [ ] All tasks modifying database wrapped in `@transaction.atomic`
- [ ] Transaction decorator AFTER task decorator: `@shared_task` → `@transaction.atomic`
- [ ] All tasks include `tenant_id` and `correlation_id` arguments
- [ ] All tasks set tenant context with `set_current_tenant()` in `try` block
- [ ] All tasks clear tenant context with `clear_current_tenant()` in `finally` block
- [ ] All events emitted in `transaction.on_commit()` hook (not before commit)
- [ ] All tasks calling external APIs configured with `autoretry_for` transient errors
- [ ] No primitives blocking on task results (`.get()`, `.wait()`, `.result()`)
- [ ] All tasks have `max_retries`, `time_limit`, `soft_time_limit` configured
- [ ] Permanent errors raise exception without retry (`max_retries=0` or not in `autoretry_for`)
- [ ] Dead Letter Queue (DLQ) configured for failed tasks
- [ ] All tasks have unit tests with eager mode (CEL-001 §7.2)
- [ ] All tasks have transaction rollback tests (CEL-001 §7.3)
- [ ] All tasks have tenant isolation tests (CEL-001 §7.5)

**Automated detection:**

```bash
# Run anti-pattern detection script
python scripts/check_celery_antipatterns.py

# Checks:
# - Missing explicit task names
# - Missing @transaction.atomic on DB-modifying tasks
# - Wrong decorator order (@transaction.atomic before @shared_task)
# - Missing tenant context cleanup (no finally block)
# - Event emission outside transaction.on_commit()
# - Missing retry configuration on external API tasks
# - Primitives blocking on task results
```

---

## **9. COMPLIANCE MAPPING**

### **9.1 Compliance Matrix**

| Standard | Requirement | Implementation | Evidence |
|----------|-------------|----------------|----------|
| CEL-001 §4.2 | **Named Tasks** | `@shared_task(name='domain.entity.action')` | Code review, task registry inspection |
| CEL-001 §5.2 | **Transaction Wrapping** | `@transaction.atomic` on all DB-modifying tasks | Unit test rollback verification |
| SEC-001 §5.2 | **Tenant Isolation** | `tenant_id` arg + `set_current_tenant()` | Tenant isolation tests §7.5 |
| MOD-001 §5 | **Correlation Tracing** | `correlation_id` arg in all tasks | Log inspection, trace verification |
| CEL-001 §6 | **Error Categorization** | `autoretry_for`, `max_retries`, DLQ routing | Retry tests §7.4 |
| CEL-001 §4.5 | **Idempotency** | Idempotency keys or DB constraints | Duplicate execution tests |
| ISO 9001 §8.5 | **Task Timeout** | `time_limit`, `soft_time_limit` | Long-running task monitoring |
| AUD-001 | **Audit Logging** | `task_id`, `correlation_id` in audit logs | Audit trail inspection |

### **9.2 Mandatory Task Attributes**

**All Celery tasks MUST include:**

```python
@shared_task(
    name='domain.entity.action',  # REQUIRED: Explicit name (§4.2)
    bind=True,  # REQUIRED: Access to task instance (for retries)
    max_retries=N,  # REQUIRED: Retry limit (§6)
    autoretry_for=(TransientErrorA, TransientErrorB),  # REQUIRED: Transient errors
    retry_backoff=True,  # RECOMMENDED: Exponential backoff
    acks_late=True,  # RECOMMENDED: Acknowledge after completion
    time_limit=N,  # REQUIRED: Hard timeout (seconds)
    soft_time_limit=N,  # RECOMMENDED: Grace period for cleanup
)
@transaction.atomic  # REQUIRED if task modifies database (§5.2)
def task_name(self, entity_id, tenant_id, correlation_id, **kwargs):
    """
    Task docstring MUST include:
    - Purpose
    - Args with types
    - Returns with type
    - Raises (permanent vs transient errors)
    """
    from syn.middleware.tenant import set_current_tenant, clear_current_tenant
    set_current_tenant(tenant_id)

    try:
        # Task logic
        pass
    finally:
        clear_current_tenant()  # REQUIRED: Clear tenant context
```

### **9.3 Code Review Checklist**

**Before merging Celery task code, verify:**

- [ ] Task has explicit name (`@shared_task(name='...')`) following domain.entity.action convention
- [ ] Task includes `tenant_id` and `correlation_id` arguments
- [ ] Task sets tenant context with `set_current_tenant()` and clears in `finally` block
- [ ] Task wrapped in `@transaction.atomic` if modifying database
- [ ] Events emitted in `transaction.on_commit()` hook (not before commit)
- [ ] Transient errors listed in `autoretry_for`
- [ ] Permanent errors raise exception without retry
- [ ] Task has `time_limit` and `soft_time_limit` configured
- [ ] Task has unit tests with eager mode (§7.2)
- [ ] Task has transaction rollback tests (§7.3)
- [ ] Task has retry logic tests (§7.4)
- [ ] Task has tenant isolation tests (§7.5)
- [ ] Task docstring documents args, returns, raises

### **9.4 Operational Compliance**

**Production deployments MUST:**

- Configure dead letter queue (DLQ) with alerting (§6.6)
- Enable task result backend for debugging (Redis or PostgreSQL)
- Configure worker pools with resource limits (memory, CPU, concurrency)
- Enable task monitoring (Flower, Prometheus, Datadog)
- Configure log aggregation with correlation_id indexing
- Establish DLQ review cadence (daily for critical queues)
- Define SLAs for task execution time and retry limits
- Implement circuit breakers for external API integrations

### **9.5 Monitoring and Observability**

**Required metrics:**

| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| `celery_task_success_total` | Successful task completions | - |
| `celery_task_failure_total` | Failed tasks (after max retries) | >10/min for critical tasks |
| `celery_task_retry_total` | Task retries by error type | >100/min (potential incident) |
| `celery_task_duration_seconds` | Task execution time (p50, p95, p99) | p95 > 5min (review timeout) |
| `celery_worker_pool_utilization` | Worker concurrency usage | >80% (scale workers) |
| `celery_queue_length` | Tasks waiting in queue | >1000 (backlog alert) |
| `celery_dlq_length` | Tasks in dead letter queue | >0 (manual review needed) |

**Required logs:**

```python
# At task start
logger.info(f"Task started: {self.name} | {correlation_id} | tenant={tenant_id}")

# At task completion
logger.info(f"Task completed: {self.name} | {correlation_id} | duration={duration}s")

# On retry
logger.warning(f"Task retry {self.request.retries}/{self.max_retries}: {self.name} | {correlation_id}")

# On DLQ routing
logger.error(f"Task failed, routing to DLQ: {self.name} | {correlation_id}")
```

### **9.6 Audit Trail Requirements**

**All tasks modifying regulated data MUST create audit logs:**

```python
@shared_task(name='qms.document.approve', bind=True)
@transaction.atomic
def approve_document(self, document_id, approver_id, tenant_id, correlation_id):
    document.status = 'approved'
    document.save()

    # REQUIRED: Audit trail with task_id and correlation_id
    AuditLog.objects.create(
        tenant_id=tenant_id,
        entity_type='document',
        entity_id=document_id,
        action='approved',
        user_id=approver_id,
        correlation_id=correlation_id,
        task_id=self.request.id,  # Celery task ID
        metadata={'task_name': self.name, 'retries': self.request.retries}
    )
```

### **9.7 Security Compliance**

**Tenant isolation (SEC-001 §5.2):**
- All tasks MUST accept `tenant_id` as argument
- All tasks MUST call `set_current_tenant(tenant_id)` before queries
- All tasks MUST call `clear_current_tenant()` in finally block
- All tasks MUST use `tenant_objects` manager (not `objects`)

**Sensitive data handling:**
- Tasks processing PII MUST log generic messages (no PII in logs)
- Tasks with credentials MUST use environment variables or secrets manager
- Tasks MUST NOT store sensitive data in result backend (set `ignore_result=True`)

**Example:**
```python
@shared_task(
    name='qms.user.send_password_reset',
    bind=True,
    ignore_result=True,  # CRITICAL: Don't store email/token in result backend
)
def send_password_reset(self, user_id, tenant_id, correlation_id):
    logger.info(f"Sending password reset | user={user_id} | {correlation_id}")
    user = User.objects.get(id=user_id)
    send_email(user.email, reset_token)  # Email not in task signature
```

### **9.8 Compliance Validation**

**Automated validation in CI pipeline:**

```bash
# Validate task naming convention
python manage.py check_celery_tasks --validate-names

# Validate task attributes (max_retries, time_limit, etc.)
python manage.py check_celery_tasks --validate-attributes

# Validate test coverage
pytest --cov=syn/tasks --cov-fail-under=95

# Validate transaction wrapping
python manage.py check_celery_tasks --validate-transactions
```

**Manual validation (quarterly):**
- Review DLQ tasks for systemic issues
- Audit task execution times for timeout tuning
- Review retry rates for transient vs permanent error classification
- Validate worker pool sizing and queue routing

---

## **10. MIGRATION PATH**

### **10.1 Overview**

This section defines the **phased rollout strategy** for adopting CEL-001 Celery task patterns across Synara. The migration prioritizes critical async workflows first, validates transaction safety, and ensures zero data loss during deployment.

**Migration Objectives:**
- Convert existing async processing to CEL-001-compliant Celery tasks
- Implement transaction wrapping and tenant isolation for all tasks
- Configure retry strategies, DLQs, and monitoring infrastructure
- Achieve ≥95% task coverage with comprehensive testing
- Maintain backward compatibility during rollout

**Timeline:** 8 weeks (Phases 1-5)

---

### **10.2 Phase 1: Audit and Planning (Week 1)**

**Objective:** Identify existing async processing patterns and assess migration complexity.

**Activities:**
1. **Inventory Async Processing:**
   - Audit existing Celery tasks (auto-generated names, missing transaction wrappers)
   - Identify background jobs executed via threading, multiprocessing, subprocess
   - Document management commands performing async operations
   - Survey cron jobs, scheduled tasks, and deferred execution patterns

2. **Gap Analysis:**
   - Compare existing tasks against CEL-001 requirements (§4-6)
   - Identify tasks without explicit names (§4.2 violation)
   - Identify tasks without `@transaction.atomic` (§5.2 violation)
   - Identify tasks without tenant context management (SEC-001 §5.2 violation)
   - Identify tasks without retry configuration (§6 violation)

3. **Prioritization:**
   - **Critical:** Tasks modifying financial data, compliance records, audit trails
   - **High:** Tasks handling tenant data, external API integrations, notifications
   - **Medium:** Analytics, reporting, data exports
   - **Low:** Housekeeping, log rotation, cache warming

4. **Risk Assessment:**
   - Identify tasks with existing production issues (timeouts, failures, data loss)
   - Document tasks requiring downtime for migration
   - Plan rollback strategy for each task migration

**Success Criteria:**
- [ ] Complete inventory of all async processing patterns (≥95% coverage)
- [ ] Gap analysis report with CEL-001 compliance violations
- [ ] Prioritized migration backlog (Critical > High > Medium > Low)
- [ ] Risk mitigation plan for high-risk migrations

---

### **10.3 Phase 2: Infrastructure and Pilot Tasks (Weeks 2-3)**

**Objective:** Deploy Celery infrastructure and migrate 3-5 pilot tasks to validate migration approach.

**Activities:**
1. **Celery Infrastructure:**
   - Configure Redis broker with persistence and replication
   - Deploy Celery workers with queue routing (document_processing, notifications, compliance)
   - Configure Dead Letter Queue (DLQ) with alerting
   - Enable result backend (Redis for ephemeral, PostgreSQL for persistent)
   - Deploy Flower for task monitoring (or Prometheus + Grafana)
   - Configure log aggregation with `correlation_id` indexing

2. **Pilot Task Selection:**
   - Select 3-5 low-risk, high-value tasks for initial migration
   - Example pilots: `qms.notification.send_email`, `qms.document.export_pdf`, `qms.audit.generate_report`
   - Ensure mix of task types: transactional, idempotent, external API calls

3. **Pilot Migration:**
   - Refactor pilot tasks following CEL-001 patterns:
     - Explicit task names (`@shared_task(name='domain.entity.action')`)
     - Transaction wrapping (`@transaction.atomic`)
     - Tenant context injection (`set_current_tenant()` + `finally: clear_current_tenant()`)
     - Retry configuration (`autoretry_for`, `max_retries`, exponential backoff)
     - Timeout configuration (`time_limit`, `soft_time_limit`)
   - Write comprehensive tests (§7.2-7.5)
   - Deploy to staging environment
   - Run load tests (1000+ concurrent tasks)

4. **Validation:**
   - Verify transaction rollback on failures
   - Verify tenant isolation (no cross-tenant leakage)
   - Verify retry behavior for transient errors
   - Verify DLQ routing for permanent errors
   - Validate monitoring dashboards and alerting

**Success Criteria:**
- [ ] Celery infrastructure operational (workers, broker, DLQ, monitoring)
- [ ] 3-5 pilot tasks migrated and deployed to staging
- [ ] Pilot tasks pass all tests (§7.2-7.5) with ≥95% coverage
- [ ] Load tests successful (1000+ tasks, <5% failure rate)
- [ ] Monitoring dashboards operational (§9.5 metrics)

---

### **10.4 Phase 3: Critical Task Migration (Weeks 4-5)**

**Objective:** Migrate all critical and high-priority tasks to CEL-001 patterns.

**Activities:**
1. **Critical Task Migration:**
   - Migrate tasks handling financial transactions, compliance data, audit trails
   - Example: `qms.document.approve`, `qms.audit.record_access`, `qms.compliance.generate_report`
   - Deploy each task individually with canary rollout (10% → 50% → 100%)
   - Monitor error rates, retry rates, DLQ volume

2. **High-Priority Task Migration:**
   - Migrate tasks handling tenant data, external API integrations, notifications
   - Example: `integration.sfdc.sync_account`, `qms.notification.send_sms`, `qms.document.version_control`
   - Batch deploy related tasks (e.g., all SFDC integration tasks together)

3. **Testing and Validation:**
   - Run regression tests for all migrated tasks
   - Validate transaction rollback behavior in production (use staging replica)
   - Verify tenant isolation with production-like data volumes
   - Load test with peak traffic patterns (2x normal load)

4. **Documentation:**
   - Update developer documentation with CEL-001 task patterns
   - Create task migration runbook for remaining tasks
   - Document DLQ review procedures and remediation playbooks

**Success Criteria:**
- [ ] 100% of critical tasks migrated to CEL-001 patterns
- [ ] ≥80% of high-priority tasks migrated to CEL-001 patterns
- [ ] Zero production incidents related to migrated tasks
- [ ] DLQ volume ≤1% of total task executions
- [ ] P95 task latency ≤200ms (excluding long-running tasks)

---

### **10.5 Phase 4: Full Migration and Optimization (Weeks 6-7)**

**Objective:** Complete migration of all remaining tasks and optimize worker pool configuration.

**Activities:**
1. **Medium and Low-Priority Migration:**
   - Migrate analytics, reporting, data export tasks
   - Migrate housekeeping, maintenance, cache-warming tasks
   - Batch deploy by domain (e.g., all analytics tasks, all maintenance tasks)

2. **Decommission Legacy Async Patterns:**
   - Disable threading-based background jobs (replace with Celery)
   - Remove subprocess-based task execution (replace with Celery)
   - Migrate cron jobs to Celery Beat scheduled tasks

3. **Worker Pool Optimization:**
   - Analyze queue lengths and worker utilization
   - Right-size worker pools (CPU, memory, concurrency)
   - Configure autoscaling for variable workloads
   - Optimize queue routing for resource isolation

4. **Performance Tuning:**
   - Optimize task execution time (P95 ≤500ms for fast tasks)
   - Reduce retry overhead (tune backoff parameters)
   - Implement task result caching where applicable
   - Configure connection pooling for database and Redis

**Success Criteria:**
- [ ] 100% of async processing migrated to Celery (zero legacy patterns)
- [ ] Worker pool utilization 60-80% under normal load
- [ ] Queue backlog ≤100 tasks during peak hours
- [ ] P95 task latency ≤500ms for fast tasks, ≤5min for long-running tasks
- [ ] Task success rate ≥99%

---

### **10.6 Phase 5: Compliance Validation and Handoff (Week 8)**

**Objective:** Validate full CEL-001 compliance and transition to operational support.

**Activities:**
1. **Compliance Audit:**
   - Run automated compliance validation (§9.8)
   - Verify all tasks have explicit names (`python manage.py check_celery_tasks --validate-names`)
   - Verify transaction wrapping on DB-modifying tasks (`--validate-transactions`)
   - Verify test coverage ≥95% (`pytest --cov=syn/tasks --cov-fail-under=95`)
   - Review anti-pattern detection results (`scripts/check_celery_antipatterns.py`)

2. **Documentation Review:**
   - Validate all tasks documented with args, returns, raises
   - Verify code review checklist (§9.3) integrated into PR templates
   - Update operational runbooks for DLQ review, task replay, worker scaling

3. **Training:**
   - Train development team on CEL-001 task patterns
   - Train operations team on monitoring, alerting, DLQ remediation
   - Conduct tabletop exercise for task failure scenarios

4. **Handoff to Operations:**
   - Document SLAs (task execution time, retry limits, DLQ review cadence)
   - Configure alerting thresholds (§9.5)
   - Establish on-call rotation for critical task failures
   - Schedule quarterly compliance validation (§9.8)

**Success Criteria:**
- [ ] 100% of tasks pass automated compliance validation
- [ ] Test coverage ≥95% for all tasks
- [ ] Zero anti-pattern violations detected
- [ ] Operational runbooks complete and validated
- [ ] Team training complete (≥90% attendance)
- [ ] SLAs documented and monitoring configured

---

### **10.7 Rollback Strategy**

**Per-Task Rollback:**
- Maintain legacy task implementation in parallel during migration
- Use feature flags to toggle between legacy and CEL-001 task execution
- Monitor error rates for 48 hours post-deployment
- Rollback if error rate >2% or DLQ volume >5%

**Infrastructure Rollback:**
- Maintain ability to disable Celery workers and revert to legacy async processing
- Snapshot Redis broker data before major changes
- Document rollback procedure for each migration phase

**Example Rollback Procedure:**
```python
# Feature flag toggle
if settings.USE_CEL001_TASK_PATTERNS:
    export_pdf.apply_async([document_id, tenant_id, correlation_id])
else:
    legacy_export_pdf(document_id)  # Fallback to legacy implementation
```

---

### **10.8 Post-Migration Monitoring**

**Monitor for 30 days post-migration:**

| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Task success rate | ≥99% | <98% |
| DLQ volume | ≤1% of tasks | >5% |
| P95 task latency | ≤500ms (fast tasks) | >1s |
| Worker pool utilization | 60-80% | >90% |
| Queue backlog | ≤100 tasks | >1000 tasks |
| Retry rate | ≤10% of tasks | >25% |

**Incident Response:**
- Alert on-call engineer for DLQ volume >5%
- Auto-scale workers if utilization >85% for >5 minutes
- Page engineering lead if task success rate <95%

---

## **11. ACCEPTANCE CRITERIA**

### **11.1 Implementation Completeness**

CEL-001 is considered **fully implemented** when:

- [ ] Celery infrastructure deployed (Redis broker, workers, DLQ, result backend)
- [ ] ≥95% of async processing uses CEL-001-compliant Celery tasks
- [ ] All tasks have explicit names following `domain.entity.action` convention (§4.2)
- [ ] All DB-modifying tasks wrapped in `@transaction.atomic` (§5.2)
- [ ] All tasks include `tenant_id` and `correlation_id` arguments (§4.5)
- [ ] All tasks set/clear tenant context with `try/finally` pattern (SEC-001 §5.2)
- [ ] All tasks calling external APIs configured with retry for transient errors (§6.3)
- [ ] Dead Letter Queue (DLQ) operational with alerting (§6.6)
- [ ] Task monitoring dashboards deployed (Flower, Prometheus, or equivalent)
- [ ] Anti-pattern detection scripts operational (≥8 checks) via pre-commit hooks (§7.9)

---

### **11.2 Quality Gates**

**Security:**
- [ ] Zero cross-tenant data leakage vulnerabilities (tenant isolation tests §7.5)
- [ ] All tasks validate tenant context before database queries
- [ ] No sensitive data stored in result backend (`ignore_result=True` for PII tasks)
- [ ] Tenant context cleared in `finally` block for 100% of tasks

**Performance:**
- [ ] P95 task latency ≤500ms for fast tasks (<1min expected duration)
- [ ] P95 task latency ≤5min for long-running tasks (PDF generation, reports)
- [ ] Queue backlog ≤100 tasks during peak hours
- [ ] Worker pool utilization 60-80% under normal load
- [ ] Task success rate ≥99%
- [ ] DLQ volume ≤1% of total task executions

**Code Quality:**
- [ ] Test coverage ≥95% for all Celery tasks (`pytest --cov=syn/tasks --cov-fail-under=95`)
- [ ] 100% of tasks have transaction rollback tests (§7.3)
- [ ] 100% of tasks have retry logic tests (§7.4)
- [ ] 100% of tasks have tenant isolation tests (§7.5)
- [ ] Zero anti-pattern violations (`scripts/check_celery_antipatterns.py`)
- [ ] Code review checklist integrated into PR templates (§9.3)

**Documentation:**
- [ ] All tasks documented with args, returns, raises in docstrings
- [ ] Task migration runbook complete and validated
- [ ] DLQ review procedures documented
- [ ] Operational runbooks for monitoring, alerting, worker scaling
- [ ] Developer training materials complete (≥10 task pattern examples)

---

### **11.3 Validation Evidence**

**Automated Validation:**

```bash
# Task naming convention
python manage.py check_celery_tasks --validate-names
# Expected: PASS - All tasks have explicit names

# Transaction wrapping
python manage.py check_celery_tasks --validate-transactions
# Expected: PASS - All DB-modifying tasks use @transaction.atomic

# Anti-pattern detection
python scripts/check_celery_antipatterns.py
# Expected: 0 violations

# Test coverage
pytest --cov=syn/tasks --cov-fail-under=95
# Expected: PASS - Coverage ≥95%
```

**Manual Validation:**

- [ ] Review Celery task registry: `python manage.py celery inspect registered`
- [ ] Inspect DLQ volume: ≤1% of task executions over 7-day period
- [ ] Review monitoring dashboards: All §9.5 metrics within SLA thresholds
- [ ] Audit log inspection: All task executions include `task_id` and `correlation_id`
- [ ] Load test results: 1000+ concurrent tasks with <5% failure rate

---

### **11.4 Operational Readiness**

**Production Deployment:**
- [ ] Celery workers deployed with autoscaling (min 3, max 20 workers)
- [ ] Redis broker configured with persistence and replication (HA)
- [ ] DLQ alerting configured (PagerDuty, Slack, email)
- [ ] Monitoring dashboards operational (§9.5 metrics)
- [ ] Log aggregation with `correlation_id` indexing (Elasticsearch, Splunk)
- [ ] SLAs documented (task execution time, retry limits, DLQ review cadence)

**Team Readiness:**
- [ ] Development team trained on CEL-001 task patterns (≥90% attendance)
- [ ] Operations team trained on DLQ remediation, worker scaling (≥90% attendance)
- [ ] On-call rotation established for critical task failures
- [ ] Incident response playbooks validated via tabletop exercise

**Compliance:**
- [ ] All tasks pass automated compliance validation (§9.8)
- [ ] Quarterly compliance audit scheduled (review DLQ, tune timeouts, validate coverage)
- [ ] Security audit confirms zero tenant isolation vulnerabilities
- [ ] Audit trails complete for all regulatory tasks (ISO 9001, SOC 2)

---

### **11.5 Success Metrics (30 Days Post-Deployment)**

| Metric | Target | Measurement Method |
|--------|--------|-------------------|
| **Task Coverage** | ≥95% of async processing uses Celery | Inventory audit vs Celery task registry |
| **Task Success Rate** | ≥99% | Prometheus: `celery_task_success_total / celery_task_total` |
| **DLQ Volume** | ≤1% of executions | `celery_dlq_length / celery_task_total` over 30 days |
| **P95 Task Latency (Fast)** | ≤500ms | Prometheus: `histogram_quantile(0.95, celery_task_duration_seconds)` |
| **P95 Task Latency (Long)** | ≤5min | Same metric, filtered by long-running task names |
| **Worker Utilization** | 60-80% | `celery_worker_pool_utilization` average over 30 days |
| **Queue Backlog** | ≤100 tasks (peak) | `celery_queue_length` P95 over 30 days |
| **Test Coverage** | ≥95% | `pytest --cov=syn/tasks` report |
| **Retry Rate** | ≤10% of tasks | `celery_task_retry_total / celery_task_total` |
| **Zero Production Incidents** | 0 critical incidents | Incident tracking system (PagerDuty, Jira) |

---

### **11.6 Sign-Off Criteria**

CEL-001 is considered **APPROVED** and ready for production when:

1. ✅ All implementation completeness criteria met (§11.1)
2. ✅ All quality gates passed (§11.2)
3. ✅ Validation evidence complete (§11.3)
4. ✅ Operational readiness confirmed (§11.4)
5. ✅ Success metrics achieved for 30 consecutive days (§11.5)
6. ✅ Quarterly compliance audit scheduled
7. ✅ Engineering lead sign-off on migration completion
8. ✅ Operations lead sign-off on monitoring and alerting
9. ✅ Security lead sign-off on tenant isolation validation
10. ✅ Compliance lead sign-off on audit trail completeness

**Final Approval Authority:** Director of Engineering, VP of Product

---

## **DOCUMENT HISTORY**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-11-17 | Claude (Systems Architect) | Initial APPROVED version. Comprehensive Celery patterns standard. |

---

**END OF STANDARD CEL-001**
