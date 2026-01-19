⟡ **QUEUE-001: MESSAGE QUEUE PATTERNS STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-18
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- CEL-001 ≥ 1.0 (Celery Task Patterns - Async Task Processing)
- EVT-001 ≥ 1.0 (Event Taxonomy - Event-Driven Architecture)
- ERR-001 ≥ 1.0 (Error Handling - Retry Strategies)
- LOG-001 ≥ 1.0 (General Logging - Distributed Operations)
- SBL-001 ≥ 1.0 (Biological Layering - Async Layer)
- DOC-001 ≥ 2.0 (Canonical Documentation Structure)
- ISO 9001:2015 §8.5 (Production Process Control)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

QUEUE-001 defines the **Message Queue Patterns Standard** for Synara—a comprehensive framework for asynchronous message processing using queues to decouple services, enable background processing, and support event-driven architectures.

This standard establishes:
- **Queue types** (task queues, event queues, priority queues)
- **Message patterns** (point-to-point, pub/sub, request-reply)
- **Delivery guarantees** (at-most-once, at-least-once, exactly-once)
- **Error handling** including dead letter queues and retry policies
- **Monitoring and observability** for queue health
- **Integration patterns** with Celery, Redis, and event systems

**Core Principle:**

> Queues enable asynchronous, scalable, and resilient systems. Messages must be processed reliably with appropriate guarantees and visibility.

### **1.2 QUEUE-001 vs. CEL-001**

**QUEUE-001** (this standard) covers **general message queue patterns**:
- Queue architecture and message patterns
- Delivery guarantees and ordering
- Generic queue operations (enqueue, dequeue, acknowledge)
- Queue monitoring and health

**CEL-001** covers **Celery-specific task patterns**:
- Celery task implementation details
- Task decorators and configuration
- Celery-specific features (canvas, workflows)

**Relationship:**
```
CEL-001 implements QUEUE-001 patterns using Celery
```

CEL-001 is the concrete implementation; QUEUE-001 is the architectural pattern.

### **1.3 Scope**

**Applies to:**
- Background task processing (email, reports, data processing)
- Event-driven architectures (pub/sub patterns)
- Inter-service communication (async messaging)
- Work distribution across workers
- Scheduled and periodic tasks

**Does NOT apply to:**
- Synchronous API calls (use API-001)
- Real-time messaging (WebSockets, separate standard)
- Database transactions (use DB-001)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

**CEL-001: Celery Task Patterns**
- Implementation of QUEUE-001 using Celery
- Required for task queue implementation

**EVT-001: Event Taxonomy**
- Event naming and structure
- Required for event-driven queue patterns

**ERR-001: Error Handling Standard**
- §7: Retry Strategies
- Required for queue error handling

**LOG-001: General Logging Standard**
- §6: Correlation and Context
- Required for distributed tracing

**SBL-001: Biological Layering**
- Async processing layer
- Required for architectural alignment

---

## **3. TERMINOLOGY**

### **3.1 Core Queue Terms**

**Message**
- Unit of work sent to queue
- Contains payload (data) and metadata (correlation_id, timestamp)

**Queue**
- FIFO (First-In-First-Out) buffer for messages
- Decouples producers from consumers

**Producer**
- Service that sends messages to queue
- Example: API endpoint creating background task

**Consumer (Worker)**
- Service that receives and processes messages from queue
- Example: Celery worker processing tasks

**Broker**
- Message queue infrastructure (Redis, RabbitMQ)
- Manages queues and message delivery

**Dead Letter Queue (DLQ)**
- Queue for messages that failed processing
- Enables manual review and retry

---

## **4. QUEUE TYPES**

### **4.1 Task Queue**

**Purpose:** Execute background tasks asynchronously.

**Characteristics:**
- Point-to-point (one consumer per message)
- FIFO ordering (within priority level)
- Idempotent processing preferred

**Use Cases:**
- Send emails
- Generate reports
- Process uploaded files
- Data transformations

**Example:**
```python
from celery import shared_task

@shared_task
def send_welcome_email(user_id: str):
    """Send welcome email asynchronously."""
    user = User.objects.get(id=user_id)
    send_email(to=user.email, template="welcome")

# Enqueue task
send_welcome_email.delay(user_id="123")
```

### **4.2 Event Queue (Pub/Sub)**

**Purpose:** Distribute events to multiple subscribers.

**Characteristics:**
- Publish-Subscribe pattern
- Multiple consumers receive same message
- Event-driven architecture

**Use Cases:**
- Notify multiple systems of data change
- Trigger multiple workflows from single event
- Fan-out processing

**Example:**
```python
from synara.events import publish_event

# Publisher
publish_event(
    event_type="document.created",
    payload={"document_id": "123", "tenant_id": "tenant-456"}
)

# Subscribers (multiple handlers)
@event_handler("document.created")
def update_search_index(event):
    """Update search index when document created."""
    index_document(event["payload"]["document_id"])

@event_handler("document.created")
def notify_watchers(event):
    """Notify watchers when document created."""
    send_notifications(event["payload"]["document_id"])
```

### **4.3 Priority Queue**

**Purpose:** Process high-priority messages before low-priority.

**Characteristics:**
- Multiple priority levels (critical, high, normal, low)
- High-priority messages jump queue
- Prevents low-priority starvation

**Use Cases:**
- User-facing operations (high priority)
- Batch processing (low priority)
- Emergency tasks (critical priority)

**Example:**
```python
from celery import shared_task

@shared_task
def process_user_request(request_id: str):
    """Process user request with high priority."""
    pass

@shared_task
def generate_analytics_report(report_id: str):
    """Generate analytics with low priority."""
    pass

# Enqueue with priority
process_user_request.apply_async(
    args=[request_id],
    priority=9  # High priority (0-9, 9 is highest)
)

generate_analytics_report.apply_async(
    args=[report_id],
    priority=1  # Low priority
)
```

---

## **5. MESSAGE PATTERNS**

### **5.1 Fire-and-Forget**

**Pattern:** Send message, don't wait for result.

```python
# Producer
send_welcome_email.delay(user_id="123")
# Returns immediately, doesn't wait for email to send
```

**Delivery Guarantee:** At-most-once (message may be lost)

**Use Cases:**
- Non-critical notifications
- Logging, analytics
- Best-effort operations

### **5.2 Request-Reply**

**Pattern:** Send message, wait for result.

```python
# Producer
result = generate_report.apply_async(args=[report_id])

# Wait for result (blocking)
report_data = result.get(timeout=60)
```

**Delivery Guarantee:** At-least-once (with retries)

**Use Cases:**
- Generate reports and return data
- Data transformations
- External API calls

**Caution:** Blocking wait negates async benefits. Use sparingly.

### **5.3 Delayed Processing**

**Pattern:** Schedule message for future processing.

```python
from datetime import timedelta

# Send email in 1 hour
send_reminder_email.apply_async(
    args=[user_id],
    countdown=3600  # Delay in seconds
)

# Send email at specific time
from datetime import datetime
send_reminder_email.apply_async(
    args=[user_id],
    eta=datetime(2025, 11, 19, 10, 0, 0)  # Execute at 10 AM
)
```

**Use Cases:**
- Scheduled reminders
- Delayed retries
- Time-based workflows

### **5.4 Batching**

**Pattern:** Accumulate messages, process in batch.

```python
from celery import shared_task
from collections import deque

# Accumulator (in-memory or Redis)
batch_buffer = deque()

def add_to_batch(item):
    """Add item to batch buffer."""
    batch_buffer.append(item)

    # Process batch when full
    if len(batch_buffer) >= 100:
        process_batch.delay(list(batch_buffer))
        batch_buffer.clear()


@shared_task
def process_batch(items: list):
    """Process batch of items efficiently."""
    # Bulk database insert, API call, etc.
    BulkModel.objects.bulk_create(items)
```

**Use Cases:**
- Bulk database operations
- Batch API calls
- Aggregations

---

## **6. DELIVERY GUARANTEES**

### **6.1 At-Most-Once**

**Guarantee:** Message delivered 0 or 1 times (may be lost).

**Implementation:** No acknowledgment, no retries.

```python
@shared_task(acks_late=False, reject_on_worker_lost=False)
def low_priority_task():
    """Task with at-most-once delivery."""
    pass
```

**Use Cases:**
- Non-critical logging
- Best-effort notifications
- Performance-critical, tolerate loss

### **6.2 At-Least-Once**

**Guarantee:** Message delivered 1+ times (duplicates possible).

**Implementation:** Acknowledge after processing, retry on failure.

```python
@shared_task(acks_late=True, retry_backoff=True, max_retries=3)
def important_task():
    """Task with at-least-once delivery."""
    pass
```

**Use Cases:**
- Idempotent operations (safe to retry)
- Most background tasks
- Event processing

**Requirement:** Tasks must be idempotent (ERR-001 §7).

### **6.3 Exactly-Once**

**Guarantee:** Message delivered exactly 1 time (no loss, no duplicates).

**Implementation:** Idempotency keys + deduplication.

```python
from django.db import transaction
from django.core.cache import cache

@shared_task(acks_late=True)
def exactly_once_task(task_id: str, data: dict):
    """Task with exactly-once semantics via deduplication."""
    # Check if already processed
    processed_key = f"task_processed:{task_id}"
    if cache.get(processed_key):
        logger.info(f"Task {task_id} already processed, skipping")
        return

    with transaction.atomic():
        # Process task
        result = process_data(data)

        # Mark as processed (24-hour window)
        cache.set(processed_key, True, timeout=86400)

    return result
```

**Use Cases:**
- Financial transactions
- Critical data operations
- Non-idempotent tasks

---

## **7. ERROR HANDLING**

### **7.1 Retry Policy**

```python
from celery import shared_task

@shared_task(
    bind=True,
    autoretry_for=(TransientError,),
    retry_backoff=True,  # Exponential backoff
    retry_backoff_max=600,  # Max 10 minutes
    retry_jitter=True,  # Add randomness
    max_retries=5
)
def retriable_task(self, data):
    """Task with automatic retry on transient errors."""
    try:
        result = risky_operation(data)
        return result
    except TransientError as e:
        # Auto-retry via decorator
        raise
    except PermanentError as e:
        # Don't retry, log and fail
        logger.error(f"Permanent error: {e}")
        raise
```

**Retry Decision Matrix:**

| Error Type | Retry | Max Retries | Backoff |
|-----------|-------|-------------|---------|
| Network timeout | Yes | 5 | Exponential |
| Database unavailable | Yes | 3 | Exponential |
| Invalid input | No | 0 | N/A |
| External API 5xx | Yes | 5 | Exponential |
| External API 4xx | No | 0 | N/A |

### **7.2 Dead Letter Queue (DLQ)**

**Pattern:** Move failed messages to DLQ for manual review.

```python
from celery import shared_task
from celery.exceptions import MaxRetriesExceededError

@shared_task(bind=True, max_retries=3)
def task_with_dlq(self, data):
    """Task that sends failures to DLQ."""
    try:
        process_data(data)
    except Exception as e:
        try:
            # Retry
            raise self.retry(exc=e, countdown=60)
        except MaxRetriesExceededError:
            # Max retries exceeded - send to DLQ
            send_to_dlq.delay(
                task_name=self.name,
                task_id=self.request.id,
                payload=data,
                error=str(e)
            )
            raise


@shared_task
def send_to_dlq(task_name: str, task_id: str, payload: dict, error: str):
    """Send failed task to dead letter queue."""
    FailedTask.objects.create(
        task_name=task_name,
        task_id=task_id,
        payload=payload,
        error=error,
        status="failed"
    )

    logger.error(f"Task sent to DLQ: {task_name} ({task_id})", extra={
        "context": {"error": error}
    })
```

### **7.3 Circuit Breaker for External Services**

```python
from synara.errors import CircuitBreaker

external_api_breaker = CircuitBreaker(
    failure_threshold=5,
    recovery_timeout=timedelta(seconds=60)
)

@shared_task
def call_external_api(data):
    """Call external API with circuit breaker."""
    def api_call():
        return requests.post("https://api.example.com", json=data)

    return external_api_breaker.call(api_call)
```

---

## **8. MESSAGE STRUCTURE**

### **8.1 Standard Message Format**

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Optional


@dataclass
class QueueMessage:
    """Standard queue message structure."""

    # Message identification
    message_id: str  # UUID v4
    correlation_id: str  # For distributed tracing
    timestamp: datetime  # When message created

    # Message content
    event_type: str  # EVT-001 event name
    payload: dict[str, Any]  # Message data

    # Message metadata
    tenant_id: Optional[str] = None  # Tenant context
    user_id: Optional[str] = None  # User context
    priority: int = 5  # Priority (0-9, 9 highest)
    ttl: Optional[int] = None  # Time-to-live in seconds

    # Retry tracking
    attempt: int = 1  # Attempt number
    max_attempts: int = 3  # Max retry attempts


# Usage
message = QueueMessage(
    message_id=str(uuid.uuid4()),
    correlation_id=get_correlation_id(),
    timestamp=datetime.utcnow(),
    event_type="document.created",
    payload={"document_id": "123"},
    tenant_id="tenant-456",
    priority=7
)
```

### **8.2 Message Serialization**

```python
import json
from datetime import datetime


class MessageEncoder(json.JSONEncoder):
    """JSON encoder for queue messages."""

    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        if isinstance(obj, UUID):
            return str(obj)
        return super().default(obj)


# Serialize
message_json = json.dumps(message.__dict__, cls=MessageEncoder)

# Deserialize
message_dict = json.loads(message_json)
message = QueueMessage(**message_dict)
```

---

## **9. QUEUE MONITORING**

### **9.1 Queue Health Metrics**

**Key Metrics:**

```python
from dataclasses import dataclass


@dataclass
class QueueMetrics:
    """Queue health metrics."""

    # Queue depth
    messages_pending: int  # Messages waiting
    messages_processing: int  # Messages being processed

    # Throughput
    messages_enqueued_per_sec: float
    messages_processed_per_sec: float

    # Latency
    avg_wait_time_ms: float  # Time in queue
    avg_processing_time_ms: float  # Time to process

    # Errors
    failed_messages: int
    dlq_size: int  # Dead letter queue size

    # Workers
    active_workers: int
    idle_workers: int
```

**Alerting Thresholds:**

| Metric | Warning | Critical |
|--------|---------|----------|
| Queue depth | > 1000 | > 5000 |
| Wait time | > 30s | > 60s |
| Failed messages | > 10/min | > 50/min |
| DLQ size | > 100 | > 500 |
| Active workers | < 50% capacity | < 25% capacity |

### **9.2 Queue Monitoring Implementation**

```python
from celery import Celery
import logging

logger = logging.getLogger(__name__)

def monitor_queue_health():
    """Monitor and log queue health metrics."""
    app = Celery()
    inspector = app.control.inspect()

    # Get queue stats
    stats = inspector.stats()
    active = inspector.active()
    reserved = inspector.reserved()

    for worker, worker_stats in stats.items():
        metrics = {
            "worker": worker,
            "tasks_active": len(active.get(worker, [])),
            "tasks_reserved": len(reserved.get(worker, [])),
            "pool_size": worker_stats.get("pool", {}).get("max-concurrency"),
        }

        logger.info("Queue health", extra={"context": metrics})

        # Alert on high queue depth
        if metrics["tasks_reserved"] > 1000:
            logger.warning("High queue depth", extra={"context": metrics})
```

---

## **10. INTEGRATION PATTERNS**

### **10.1 Event-Driven Queue Integration**

```python
from synara.events import event_handler

@event_handler("document.created")
def queue_document_processing(event):
    """Queue document processing on creation event."""
    process_document.delay(
        document_id=event["payload"]["document_id"],
        tenant_id=event["payload"]["tenant_id"],
        correlation_id=event.get("correlation_id")
    )


@shared_task
def process_document(document_id: str, tenant_id: str, correlation_id: str):
    """Process document asynchronously."""
    # Set correlation context for logging
    set_correlation_id(correlation_id)

    logger.info("Processing document", extra={
        "context": {"document_id": document_id, "tenant_id": tenant_id}
    })

    # Process...
```

### **10.2 API → Queue Pattern**

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["POST"])
def create_document_async(request):
    """Create document asynchronously via queue."""
    # Validate input
    serializer = DocumentSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # Generate correlation ID
    correlation_id = str(uuid.uuid4())

    # Queue creation task
    create_document_task.delay(
        data=serializer.validated_data,
        tenant_id=request.user.tenant_id,
        user_id=str(request.user.id),
        correlation_id=correlation_id
    )

    # Return immediately with task tracking ID
    return Response({
        "status": "queued",
        "correlation_id": correlation_id,
        "message": "Document creation queued"
    }, status=202)  # 202 Accepted


@shared_task
def create_document_task(data: dict, tenant_id: str, user_id: str, correlation_id: str):
    """Create document in background."""
    set_correlation_id(correlation_id)

    document = Document.objects.create(
        tenant_id=tenant_id,
        created_by_id=user_id,
        **data
    )

    # Publish event
    publish_event(
        event_type="document.created",
        payload={"document_id": str(document.id)},
        correlation_id=correlation_id
    )

    return {"document_id": str(document.id)}
```

---

## **11. ANTI-PATTERNS**

### **11.1 Synchronous Wait for Async Task**

**Anti-Pattern:**
```python
# ❌ BAD: Defeats async purpose
result = long_task.apply_async(args=[data])
output = result.get(timeout=300)  # Blocks for 5 minutes
```

**Correct Pattern:**
```python
# ✅ GOOD: Truly async with callback
task_id = long_task.apply_async(args=[data]).id
# Return task_id to client, poll /status/{task_id} endpoint
```

### **11.2 Large Message Payloads**

**Anti-Pattern:**
```python
# ❌ BAD: 50MB payload in queue
process_file.delay(file_contents=large_file_bytes)
```

**Correct Pattern:**
```python
# ✅ GOOD: Reference, not content
process_file.delay(file_path="s3://bucket/file.csv")
```

**Rule:** Keep messages < 1MB. Store large data externally, pass reference.

### **11.3 Non-Idempotent Tasks**

**Anti-Pattern:**
```python
# ❌ BAD: Duplicate charge if retried
@shared_task
def charge_customer(user_id: str, amount: float):
    stripe.charge(user_id, amount)  # Duplicate charge on retry!
```

**Correct Pattern:**
```python
# ✅ GOOD: Idempotent via deduplication key
@shared_task
def charge_customer(charge_id: str, user_id: str, amount: float):
    if already_charged(charge_id):
        return

    stripe.charge(user_id, amount, idempotency_key=charge_id)
    mark_as_charged(charge_id)
```

---

## **12. TESTING REQUIREMENTS**

### **12.1 Queue Testing Utilities**

```python
from celery import current_app


class QueueTestMixin:
    """Mixin for queue testing."""

    def setUp(self):
        """Configure eager mode for tests."""
        current_app.conf.task_always_eager = True
        current_app.conf.task_eager_propagates = True

    def assertTaskQueued(self, task_name: str):
        """Assert task was queued."""
        # Implementation depends on test framework
        pass


# Usage
class DocumentTaskTest(QueueTestMixin, TestCase):
    def test_document_creation_queued(self):
        """Verify document creation queues task."""
        create_document_task.delay(data={})
        # Task executes immediately in eager mode
        self.assertEqual(Document.objects.count(), 1)
```

---

## **13. COMPLIANCE MAPPING**

### **13.1 ISO 9001:2015 Integration**

| ISO Clause | QUEUE-001 Section | Compliance Evidence |
|------------|------------------|-------------------|
| 8.5 Production Control | §9 Queue Monitoring | Queue metrics tracked |

---

## **14. ACCEPTANCE CRITERIA**

### **14.1 Implementation Completeness**

- [ ] Message queue broker configured (Redis/RabbitMQ)
- [ ] Celery workers deployed with appropriate concurrency
- [ ] Dead letter queue implemented
- [ ] Retry policies configured per task type
- [ ] Queue monitoring dashboards created
- [ ] Correlation IDs propagated through queue messages

### **14.2 Quality Gates**

- [ ] Message processing latency P95 < 5s
- [ ] Failed message rate < 1%
- [ ] DLQ processed within 24 hours
- [ ] All tasks idempotent or use deduplication
- [ ] 100% test coverage for queue tasks

---

## **END OF QUEUE-001**

**Document Status:** APPROVED
**Implementation Timeline:** 3 weeks
**Next Review Date:** 2026-05-18

---

**Related Standards:**
- CEL-001: Celery Task Patterns (implementation)
- EVT-001: Event Taxonomy (event-driven queues)
- ERR-001: Error Handling (retry strategies)
- LOG-001: General Logging (distributed tracing)
- SBL-001: Biological Layering (async architecture)
