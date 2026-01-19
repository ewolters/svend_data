⟡ **TASK-002: TASK IMPLEMENTATION STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-27
**Author:** Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 3.0 (Documentation Structure - Mandatory Sections)
- DOC-002 ≥ 1.0 (Cross-Reference & Integration Patterns)
- TASK-001 ≥ 1.0 (Cognitive Task Management - Core Concepts)
- DAT-001 ≥ 2.0 (Data Model Core - Field Types)
- DAT-002 ≥ 1.0 (Data Model Relationships)
- DAT-003 ≥ 1.0 (Data Model Constraints)
- SBL-001 ≥ 1.0 (Synara Business Layer - Pipeline Architecture)
- EVT-001 ≥ 1.0 (Event System Architecture)
- CTG-001 ≥ 1.0 (Causal Trace Graph Integration)
- SEC-001 ≥ 1.0 (Security Architecture)
- TST-001 ≥ 1.0 (Testing Standards)
- MIG-001 ≥ 1.0 (Migration Standards)
- ISO 9001:2015 §7.5 (Documented Information)
- ISO 27001:2022 A.12.4 (Logging)
- SOC 2 CC7.2 (Change Management)
**Machine-Readable:** TASK-002.yaml
**Module Location:** syn/task/

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

<!-- begin: informative -->

TASK-002 defines the **Task Implementation Standard** for Synara—the concrete implementation specifications for the cognitive task management system defined in TASK-001.

<!-- end: informative -->

<!-- begin: normative -->

This standard establishes:
- **Django Model Implementations**: Meta classes, managers, indexes (§4)
- **Signal Handler Patterns**: Post-save event emissions (§5)
- **Reflex Implementation Details**: Full code specifications (§6)
- **Primitive Implementation**: Pure Layer 7 functions (§7)
- **Admin Interface Requirements**: Django admin configuration (§8)
- **Management Commands**: Registry seeding and maintenance (§9)
- **Validators and Evidence**: Event validation and idempotent emission (§10)
- **Testing Requirements**: Unit, integration, and compliance tests (§11)
- **Migration Patterns**: Safe schema evolution (§12)
- **Canon Integration**: Cross-standard dependencies (§13)

**Split Architecture (TASK Dyad):**

<!-- table: integration-mapping -->
| Standard | Focus | Content | Key Sections |
|----------|-------|---------|--------------|
| **TASK-001** | Core Concepts | Philosophy, entity definitions, lifecycle, anti-patterns | §4-14 |
| **TASK-002** | Implementation | Django models, signals, reflexes, admin, testing | §4-12 |

**Core Principle:**

> Implementation details are normative. Every model, signal, and reflex follows the patterns defined here for consistency and auditability.

<!-- end: normative -->

### **1.2 Scope**

**Applies to:**
- Django model implementations in `syn/task/models.py`
- Signal handlers in `syn/task/signals.py`
- Reflex implementations in `syn/task/reflexes.py`
- Primitive implementations in `syn/task/primitives/`
- Admin interface in `syn/task/admin.py`
- Management commands in `syn/task/management/commands/`
- Validators in `syn/task/validators.py`
- Evidence emission in `syn/task/evidence.py`

**Does NOT apply to:**
- Conceptual task definitions (see TASK-001)
- View layer implementations (see API-001)
- URL routing (see URL-001)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Standard | Section | Requirement | TASK-002 Implementation |
|----------|---------|-------------|-------------------------|
| **TASK-001** | §4-8 | Core entity definitions | Implementation follows §4-8 contracts |
| **DAT-001** | §4-9 | Field type patterns | UUID, DateTime, JSONField usage |
| **DAT-002** | §4-5 | Relationship patterns | Registry FKs with PROTECT |
| **DAT-003** | §5-6 | Indexing, constraints | Compound indexes, Meta constraints |
| **SBL-001** | §2-10 | Pipeline architecture | Cortex.publish integration |
| **EVT-001** | §4-6 | Event emission | Signal handlers emit events |
| **CTG-001** | §3-5 | Correlation lineage | correlation_id → parent_correlation_id edges |
| **SEC-001** | §5 | Tenant isolation | TaskManager auto-filtering |
| **TST-001** | §4-6 | Test coverage | Unit, integration tests |
| **MIG-001** | §3-5 | Migration safety | Zero-downtime migrations |
| **LOG-001** | §4 | Logging patterns | Logger configuration |
| **AUD-001** | §3-5 | Audit trails | TaskLog immutability |

<!-- end: normative -->

### **2.2 External Standards**

<!-- begin: normative -->

**Django Framework**
- Django 4.2+ ORM patterns
- Signal framework (post_save, pre_save)
- Admin customization

**Python**
- PEP 8 style guidelines
- Type hints (PEP 484)

<!-- end: normative -->

---

## **3. TERMINOLOGY**

### **3.1 Implementation Terms**

<!-- begin: normative -->

**Manager**
- Custom Django QuerySet/Manager providing tenant-scoped queries
- Implements `TaskManager` per SEC-001 §5.2

**Signal Handler**
- Django signal receiver that reacts to model lifecycle events
- Emits Cortex events per EVT-001

**Reflex**
- Atomic operation that mutates state, logs changes, and emits events
- Transaction-wrapped per SBL-001 §7

**Primitive**
- Pure function that computes results without side effects
- Layer 7 in SBL-001 pipeline

**Evidence Emission**
- Idempotent event publishing with cache-based deduplication
- Prevents duplicate events in Cortex stream

<!-- end: normative -->

---

## **4. DJANGO MODEL IMPLEMENTATIONS**

### **4.1 Model Meta Configuration**

<!-- begin: normative -->
<!-- rule: mandatory -->

All task models MUST include proper Meta configuration per DAT-003 §4:

```python
class Task(models.Model):
    # ... fields ...

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Task"
        verbose_name_plural = "Tasks"
        indexes = [
            models.Index(fields=["correlation_id"], name="task_correlation_id"),
            models.Index(fields=["parent_correlation_id"], name="task_parent_corr_id"),
            models.Index(fields=["tenant_id", "status"], name="task_tenant_status"),
            models.Index(fields=["tenant_id", "assignee"], name="task_tenant_assignee"),
            models.Index(fields=["due_date"], name="task_due_date"),
            models.Index(fields=["created_at"], name="task_created_at"),
            models.Index(fields=["assignee", "status"], name="task_assignee_status"),
            models.Index(fields=["owner", "status"], name="task_owner_status"),
            models.Index(fields=["status", "priority", "due_date"], name="task_status_pri_due"),
        ]
```

**Index Naming Convention:**
- Format: `{model_name}_{field_names_joined}`
- Maximum length: 30 characters (PostgreSQL limit)

<!-- end: normative -->

### **4.2 TaskManager Implementation**

<!-- begin: normative -->
<!-- rule: mandatory -->

The `TaskManager` MUST implement tenant isolation per SEC-001 §5.2:

```python
from django.db import models
from syn.synara.middleware.tenant import get_current_tenant


class TaskQuerySet(models.QuerySet):
    """QuerySet with tenant-scoped filtering."""

    def _filter_by_tenant(self, queryset):
        """Apply tenant filter if tenant context exists."""
        tenant = get_current_tenant()
        if tenant:
            return queryset.filter(tenant_id=tenant.id)
        return queryset

    def all(self):
        """Return all tasks for current tenant."""
        return self._filter_by_tenant(super().all())

    def filter(self, *args, **kwargs):
        """Filter tasks within current tenant scope."""
        return self._filter_by_tenant(super().filter(*args, **kwargs))

    def create(self, **kwargs):
        """Create task with current tenant_id auto-injected."""
        tenant = get_current_tenant()
        if tenant and "tenant_id" not in kwargs:
            kwargs["tenant_id"] = tenant.id
        return super().create(**kwargs)

    def bulk_create(self, objs, **kwargs):
        """Bulk create tasks with tenant_id auto-injected."""
        tenant = get_current_tenant()
        if tenant:
            for obj in objs:
                if not obj.tenant_id:
                    obj.tenant_id = tenant.id
        return super().bulk_create(objs, **kwargs)


class TaskManager(models.Manager):
    """Manager with tenant-scoped operations."""

    def get_queryset(self):
        return TaskQuerySet(self.model, using=self._db)

    def create(self, **kwargs):
        tenant = get_current_tenant()
        if tenant and "tenant_id" not in kwargs:
            kwargs["tenant_id"] = tenant.id
        return super().create(**kwargs)
```

**Requirements:**
- All queryset methods MUST call `_filter_by_tenant()`
- Create operations MUST auto-inject `tenant_id` if not provided
- Bulk operations MUST iterate and inject tenant_id

<!-- end: normative -->

### **4.3 TaskLog Immutability Enforcement**

<!-- begin: normative -->
<!-- rule: mandatory -->

The `TaskLog` model MUST enforce immutability per AUD-001 §5:

```python
class TaskLog(models.Model):
    # ... fields ...

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Task Log"
        verbose_name_plural = "Task Logs"
        permissions = [
            ("cannot_change_tasklog", "Cannot change task log entries"),
            ("cannot_delete_tasklog", "Cannot delete task log entries"),
        ]

    def save(self, *args, **kwargs):
        """Allow saves only for new records (immutability enforcement)."""
        if self.pk:
            raise ValidationError("TaskLog entries are immutable and cannot be updated")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """Prevent deletion (immutability enforcement)."""
        raise ValidationError("TaskLog entries cannot be deleted (audit compliance requirement)")
```

**Immutability Contract:**
- `save()` MUST raise `ValidationError` if `self.pk` exists
- `delete()` MUST always raise `ValidationError`
- Admin permissions MUST be defined for audit trail

<!-- end: normative -->

### **4.4 Registry Model Pattern**

<!-- begin: normative -->

Registry models (TaskStatus, TaskPriority, TaskType) MUST follow this pattern:

```python
class TaskStatus(models.Model):
    """Registry model with soft delete and ordering."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True, db_index=True)
    slug = models.SlugField(max_length=100, unique=True, db_index=True)
    description = models.TextField(blank=True)
    color = models.CharField(max_length=7, default="#808080")

    # Domain-specific fields
    is_terminal = models.BooleanField(default=False)

    # Standard registry fields
    display_order = models.IntegerField(default=0, db_index=True)
    is_active = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        indexes = [
            models.Index(fields=["is_active", "display_order"], name="task_status_active_order"),
        ]

    def __str__(self):
        return self.name

    def clean(self):
        self.full_clean()

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
```

**Registry Contract:**
- UUID primary key (not auto-increment)
- `name` and `slug` fields (both unique, indexed)
- `display_order` for UI ordering
- `is_active` for soft delete
- `created_at` and `updated_at` for audit

<!-- end: normative -->

---

## **5. SIGNAL HANDLER PATTERNS**

### **5.1 Post-Save Signal Handler**

<!-- begin: normative -->
<!-- rule: mandatory -->

Task signal handlers MUST emit events per EVT-001:

```python
import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

from syn.task.models import Task

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Task)
def task_post_save_handler(sender, instance, created, **kwargs):
    """
    Handle Task post-save events.

    Emits Cortex events for task changes:
    1. Always emit "task.created" or "task.updated"
    2. If status is terminal, emit "task.completed"
    3. If high priority + overdue, emit "task.overdue.high_priority"
    """
    try:
        from syn.engine import Cortex

        # Build event payload
        payload = {
            "task_id": str(instance.id),
            "correlation_id": str(instance.correlation_id),
            "parent_correlation_id": str(instance.parent_correlation_id) if instance.parent_correlation_id else None,
            "title": instance.title,
            "status": instance.status.name,
            "status_is_terminal": instance.status.is_terminal,
            "priority": instance.priority.name,
            "priority_weight": instance.priority.weight,
            "task_type": instance.task_type.name,
            "assignee": instance.assignee,
            "owner": instance.owner,
            "due_date": instance.due_date.isoformat() if instance.due_date else None,
            "tenant_id": str(instance.tenant_id) if instance.tenant_id else None,
            "_event_source": "task.signals",
        }

        # 1. Emit created/updated event
        event_name = "task.created" if created else "task.updated"
        Cortex.publish(event_name, payload)

        logger.info(f"[TASK SIGNAL] Emitted {event_name}: task_id={instance.id}")

        # 2. If terminal status, emit completion event
        if instance.status.is_terminal:
            Cortex.publish("task.completed", {
                **payload,
                "completion_reason": "terminal_status",
            })
            logger.info(f"[TASK SIGNAL] TASK COMPLETED: task_id={instance.id}")

        # 3. If high priority + overdue, emit alert
        if instance.due_date and instance.due_date < timezone.now():
            if instance.priority.weight >= 75 and not instance.status.is_terminal:
                Cortex.publish("task.overdue.high_priority", {
                    **payload,
                    "alert_reason": "overdue_high_priority",
                    "days_overdue": (timezone.now() - instance.due_date).days,
                })
                logger.warning(f"[TASK SIGNAL] OVERDUE HIGH PRIORITY: task_id={instance.id}")

    except ImportError:
        logger.warning("[TASK SIGNAL] Cortex not available, skipping event emission")
    except Exception as e:
        logger.error(f"[TASK SIGNAL] Error emitting task events: {e}", exc_info=True)
```

**Signal Handler Requirements:**
- MUST import Cortex lazily (inside handler) to avoid circular imports
- MUST build complete payload with all task fields
- MUST log all emissions per LOG-001
- MUST handle import errors gracefully
- MUST NOT raise exceptions (best-effort event emission)

<!-- end: normative -->

### **5.2 Event Payload Structure**

<!-- begin: normative -->

All task event payloads MUST include:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `task_id` | string (UUID) | Yes | Task primary key |
| `correlation_id` | string (UUID) | Yes | CTG correlation identifier |
| `parent_correlation_id` | string (UUID) | No | Parent entity correlation |
| `title` | string | Yes | Task title |
| `status` | string | Yes | Current status name |
| `status_is_terminal` | boolean | Yes | Is status terminal? |
| `priority` | string | Yes | Priority name |
| `priority_weight` | integer | Yes | Priority weight (0-100) |
| `task_type` | string | Yes | Task type name |
| `assignee` | string | No | Assignee identifier |
| `owner` | string | No | Owner identifier |
| `due_date` | string (ISO) | No | Due date |
| `tenant_id` | string | No | Tenant identifier |
| `_event_source` | string | Yes | Source identifier |

<!-- end: normative -->

---

## **6. REFLEX IMPLEMENTATION DETAILS**

### **6.1 Reflex Structure**

<!-- begin: normative -->
<!-- rule: mandatory -->

All reflexes MUST follow this structure per SBL-001 §7:

```python
from django.db import transaction
from django.core.exceptions import ValidationError

from syn.engine import Cortex
from syn.task.models import Task, TaskLog


def _ensure_uuid(value):
    """Convert string/UUID to UUID object."""
    if value is None:
        return uuid.uuid4()
    if isinstance(value, uuid.UUID):
        return value
    try:
        return uuid.UUID(str(value))
    except (ValueError, TypeError):
        return uuid.uuid4()


def _create_task_snapshot(task: Task) -> dict:
    """Create JSON snapshot of task state for audit logging."""
    return {
        "id": str(task.id),
        "correlation_id": str(task.correlation_id),
        "parent_correlation_id": str(task.parent_correlation_id) if task.parent_correlation_id else None,
        "title": task.title,
        "description": task.description,
        "status": {
            "id": str(task.status.id),
            "name": task.status.name,
            "is_terminal": task.status.is_terminal,
        },
        "priority": {
            "id": str(task.priority.id),
            "name": task.priority.name,
            "weight": task.priority.weight,
        },
        "task_type": {
            "id": str(task.task_type.id),
            "name": task.task_type.name,
        },
        "assignee": task.assignee,
        "owner": task.owner,
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "started_at": task.started_at.isoformat() if task.started_at else None,
        "completed_at": task.completed_at.isoformat() if task.completed_at else None,
        "attributes": task.attributes,
        "metadata": task.metadata,
        "tenant_id": task.tenant_id,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
    }


@transaction.atomic
def task_create(
    title: str,
    status_slug: str,
    priority_slug: str,
    task_type_slug: str,
    actor: str,
    correlation_id: Optional[str] = None,
    parent_correlation_id: Optional[str] = None,
    # ... additional params
) -> Task:
    """
    Create new task with full audit trail and event emission.

    Contract:
    1. Resolve correlation IDs
    2. Check idempotency (return existing if correlation_id exists)
    3. Resolve registry references
    4. Create task
    5. Emit event via Cortex
    6. Return task instance
    """
    # 1. Resolve correlation IDs
    corr_id = _ensure_uuid(correlation_id)
    parent_corr_id = _ensure_uuid(parent_correlation_id) if parent_correlation_id else None

    # 2. Idempotency check
    if correlation_id:
        existing = Task.objects.filter(correlation_id=corr_id).first()
        if existing:
            return existing

    # 3. Resolve registry references
    try:
        status = TaskStatus.objects.get(slug=status_slug, is_active=True)
    except TaskStatus.DoesNotExist:
        raise ValidationError(f"TaskStatus '{status_slug}' not found or inactive")

    # ... resolve priority and task_type similarly

    # 4. Create task
    task = Task.objects.create(
        correlation_id=corr_id,
        parent_correlation_id=parent_corr_id,
        title=title,
        status=status,
        # ... other fields
    )

    # 5. Emit event
    Cortex.publish("task.created", {
        "task_id": str(task.id),
        "correlation_id": str(task.correlation_id),
        "actor": actor,
        # ... other payload fields
    })

    return task
```

**Reflex Contract:**
- MUST be decorated with `@transaction.atomic`
- MUST resolve correlation IDs via `_ensure_uuid()`
- MUST implement idempotency for explicit correlation_id
- MUST resolve registry references with `is_active=True` filter
- MUST emit events via `Cortex.publish()`
- MUST return the created/updated model instance

<!-- end: normative -->

### **6.2 Snapshot Helper Function**

<!-- begin: normative -->

The `_create_task_snapshot()` function MUST capture complete task state:

```python
def _create_task_snapshot(task: Task) -> dict:
    """
    Create JSON-serializable snapshot of task state.

    Used for TaskLog before_snapshot and after_snapshot fields.
    All values MUST be JSON-serializable (no datetime, UUID objects).
    """
    return {
        "id": str(task.id),
        "correlation_id": str(task.correlation_id),
        "parent_correlation_id": str(task.parent_correlation_id) if task.parent_correlation_id else None,
        "title": task.title,
        "description": task.description,
        "status": {
            "id": str(task.status.id),
            "name": task.status.name,
            "is_terminal": task.status.is_terminal,
        },
        "priority": {
            "id": str(task.priority.id),
            "name": task.priority.name,
            "weight": task.priority.weight,
        },
        "task_type": {
            "id": str(task.task_type.id),
            "name": task.task_type.name,
        },
        "assignee": task.assignee,
        "owner": task.owner,
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "started_at": task.started_at.isoformat() if task.started_at else None,
        "completed_at": task.completed_at.isoformat() if task.completed_at else None,
        "attributes": task.attributes,
        "metadata": task.metadata,
        "tenant_id": task.tenant_id,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
    }
```

**Snapshot Requirements:**
- All UUIDs MUST be converted to strings
- All datetimes MUST be converted to ISO format strings
- Related objects MUST be nested with id, name, and key attributes
- JSONFields MUST be included directly (already serializable)

<!-- end: normative -->

---

## **7. PRIMITIVE IMPLEMENTATION**

### **7.1 Pure Primitive Pattern**

<!-- begin: normative -->
<!-- rule: mandatory -->

Primitives MUST be pure functions per SBL-001 §7 (Layer 7):

```python
from typing import Any, Dict
from django.core.exceptions import ValidationError
from django.utils import timezone


def task_update_status(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Calculate task status update with auto-completion logic (Layer 7 primitive - PURE).

    This primitive calculates status transition logic and timestamps
    without database operations. The actual update is delegated to
    a persistence primitive.

    Args:
        params: dict with keys:
            - task_id: str
            - task_correlation_id: str
            - old_status_name: str
            - new_status_slug: str
            - new_status_name: str
            - is_terminal: bool
            - current_completed_at: str (ISO format or None)
            - current_started_at: str (ISO format or None)
            - actor: str
            - tenant_id: str (optional)
        context: dict (Event context)

    Returns:
        dict: {
            'model': 'task.Task',
            'instance_id': str,
            'updates': dict,
            'correlation_id': str,
            'old_status': str,
            'new_status': str,
            'is_terminal': bool,
            'completed_at': str or None,
            'started_at': str or None,
        }

    Raises:
        ValidationError: If required parameters missing
    """
    # Extract parameters
    task_id = params.get('task_id')
    task_correlation_id = params.get('task_correlation_id')
    new_status_slug = params.get('new_status_slug')
    is_terminal = params.get('is_terminal', False)
    current_completed_at = params.get('current_completed_at')
    current_started_at = params.get('current_started_at')

    # Validate required parameters
    if not task_id or not task_correlation_id:
        raise ValidationError("task_id and task_correlation_id are required")
    if not new_status_slug:
        raise ValidationError("new_status_slug is required")

    # Calculate timestamps (pure logic - no DB operations)
    now_iso = timezone.now().isoformat()

    completed_at = current_completed_at
    started_at = current_started_at

    # Auto-set completed_at if terminal and not already set
    if is_terminal and not current_completed_at:
        completed_at = now_iso

    # Auto-set started_at if in_progress and not already set
    if new_status_slug == "in_progress" and not current_started_at:
        started_at = now_iso

    # Prepare update data
    updates = {'status_slug': new_status_slug}
    if completed_at != current_completed_at:
        updates['completed_at'] = completed_at
    if started_at != current_started_at:
        updates['started_at'] = started_at

    return {
        'model': 'task.Task',
        'instance_id': str(task_id),
        'updates': updates,
        'correlation_id': str(task_correlation_id),
        'old_status': params.get('old_status_name'),
        'new_status': params.get('new_status_name'),
        'is_terminal': is_terminal,
        'completed_at': completed_at,
        'started_at': started_at,
    }
```

**Primitive Requirements:**
- MUST accept `params` and `context` as keyword-only arguments
- MUST NOT perform database operations
- MUST NOT emit events
- MUST return computed result as dict
- MUST raise `ValidationError` for invalid input
- MUST document all parameters and return structure

<!-- end: normative -->

### **7.2 Validation Primitive**

<!-- begin: normative -->

```python
def validate_task_due_date(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Validate task due date constraints (Layer 7 primitive).

    Args:
        params: dict with keys:
            - due_date: str (ISO format) or None
            - is_new_task: bool
        context: dict (Event context)

    Returns:
        dict: {
            'is_valid': bool,
            'error_message': str or None,
            'due_date': str or None,
        }
    """
    due_date_str = params.get('due_date')
    is_new_task = params.get('is_new_task', False)

    if not due_date_str:
        return {'is_valid': True, 'error_message': None, 'due_date': None}

    # Parse due date
    try:
        due_date = timezone.datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
    except (ValueError, AttributeError):
        return {
            'is_valid': False,
            'error_message': f"Invalid due date format: {due_date_str}",
            'due_date': None,
        }

    # Due date cannot be in past for new tasks
    if is_new_task and due_date < timezone.now():
        return {
            'is_valid': False,
            'error_message': "Due date cannot be in the past for new tasks",
            'due_date': due_date_str,
        }

    return {'is_valid': True, 'error_message': None, 'due_date': due_date_str}
```

<!-- end: normative -->

---

## **8. ADMIN INTERFACE REQUIREMENTS**

### **8.1 Registry Admin Configuration**

<!-- begin: normative -->
<!-- rule: mandatory -->

Registry admins MUST provide enhanced display and management:

```python
from django.contrib import admin
from django.utils.html import format_html


@admin.register(TaskStatus)
class TaskStatusAdmin(admin.ModelAdmin):
    """Admin for TaskStatus registry."""

    list_display = [
        "name",
        "slug",
        "colored_label",
        "is_terminal",
        "display_order",
        "is_active",
        "task_count",
    ]
    list_filter = ["is_terminal", "is_active"]
    search_fields = ["name", "slug", "description"]
    ordering = ["display_order", "name"]
    readonly_fields = ["id", "created_at", "updated_at"]

    fieldsets = (
        ("Basic Information", {"fields": ("name", "slug", "description")}),
        ("Display Settings", {"fields": ("color", "display_order")}),
        ("Behavior", {"fields": ("is_terminal", "is_active")}),
        ("Metadata", {
            "fields": ("id", "created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )

    def colored_label(self, obj):
        """Display status with color."""
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; '
            'border-radius: 3px;">{}</span>',
            obj.color,
            obj.name,
        )
    colored_label.short_description = "Label Preview"

    def task_count(self, obj):
        """Count of tasks with this status."""
        return obj.tasks.count()
    task_count.short_description = "Tasks"
```

**Registry Admin Requirements:**
- MUST display color preview
- MUST show related task count
- MUST organize fields into logical fieldsets
- MUST make system fields readonly (id, created_at, updated_at)

<!-- end: normative -->

### **8.2 TaskLog Admin (Read-Only)**

<!-- begin: normative -->
<!-- rule: mandatory -->

TaskLog admin MUST enforce immutability:

```python
@admin.register(TaskLog)
class TaskLogAdmin(admin.ModelAdmin):
    """Read-only admin for TaskLog (audit compliance)."""

    list_display = [
        "event_name",
        "parent_task_link",
        "actor",
        "created_at",
        "view_changes",
    ]
    list_filter = ["event_name", "created_at", "tenant_id"]
    search_fields = ["event_name", "actor", "correlation_id", "reason"]
    readonly_fields = [
        "id", "correlation_id", "parent_correlation_id",
        "event_name", "actor", "before_snapshot", "after_snapshot",
        "changes", "reason", "metadata", "tenant_id", "created_at",
    ]
    date_hierarchy = "created_at"

    def has_add_permission(self, request):
        """Prevent manual creation (use reflexes only)."""
        return False

    def has_change_permission(self, request, obj=None):
        """Prevent edits (immutable for audit compliance)."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Prevent deletion (immutable for audit compliance)."""
        return False

    def formatted_changes(self, obj):
        """Formatted HTML display of changes."""
        if not obj.changes:
            return "No changes recorded"

        html = "<table style='width: 100%; border-collapse: collapse;'>"
        html += "<tr><th>Field</th><th>Old Value</th><th>New Value</th></tr>"

        for field, change in obj.changes.items():
            if isinstance(change, dict) and "old" in change and "new" in change:
                old_val = str(change.get("old", "—"))[:100]
                new_val = str(change.get("new", "—"))[:100]
            else:
                old_val = "—"
                new_val = str(change)[:100]

            html += f"<tr><td><strong>{field}</strong></td>"
            html += f"<td style='color: #c00;'>{old_val}</td>"
            html += f"<td style='color: #0a0;'>{new_val}</td></tr>"

        html += "</table>"
        return format_html(html)
    formatted_changes.short_description = "Changes Summary"
```

**TaskLog Admin Requirements:**
- `has_add_permission()` MUST return `False`
- `has_change_permission()` MUST return `False`
- `has_delete_permission()` MUST return `False`
- MUST provide formatted change display

<!-- end: normative -->

---

## **9. MANAGEMENT COMMANDS**

### **9.1 Registry Seeding Command**

<!-- begin: normative -->
<!-- rule: mandatory -->

A management command MUST be provided for seeding registries:

```python
from django.core.management.base import BaseCommand
from django.db import transaction

from syn.task.models import TaskPriority, TaskStatus, TaskType


class Command(BaseCommand):
    """Seed Task Repository registries with default values."""

    help = "Seed TaskStatus, TaskPriority, and TaskType registries"

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete existing entries before seeding (WARNING: destructive)",
        )

    def handle(self, *args, **options):
        reset = options.get("reset", False)

        if reset:
            self.stdout.write(self.style.WARNING("Deleting existing entries..."))
            TaskStatus.objects.all().delete()
            TaskPriority.objects.all().delete()
            TaskType.objects.all().delete()

        with transaction.atomic():
            self._seed_statuses()
            self._seed_priorities()
            self._seed_types()

        self.stdout.write(self.style.SUCCESS("Task Registry seeding complete!"))

    def _seed_statuses(self):
        statuses = [
            {"name": "Open", "slug": "open", "color": "#3498db", "is_terminal": False, "display_order": 1},
            {"name": "In Progress", "slug": "in_progress", "color": "#f39c12", "is_terminal": False, "display_order": 2},
            {"name": "Blocked", "slug": "blocked", "color": "#e74c3c", "is_terminal": False, "display_order": 3},
            {"name": "Review", "slug": "review", "color": "#9b59b6", "is_terminal": False, "display_order": 4},
            {"name": "Completed", "slug": "completed", "color": "#2ecc71", "is_terminal": True, "display_order": 5},
            {"name": "Cancelled", "slug": "cancelled", "color": "#95a5a6", "is_terminal": True, "display_order": 6},
        ]
        for data in statuses:
            obj, created = TaskStatus.objects.get_or_create(slug=data["slug"], defaults=data)
            self.stdout.write(f"  {'Created' if created else 'Exists'}: {obj.name}")
```

**Command Requirements:**
- MUST use `get_or_create()` for idempotency
- MUST wrap in `transaction.atomic()`
- MUST support `--reset` flag for development
- MUST log all operations

<!-- end: normative -->

---

## **10. VALIDATORS AND EVIDENCE**

### **10.1 Event Validator**

<!-- begin: normative -->

```python
def validate_task_event(event: dict) -> tuple[bool, list[str]]:
    """
    Validate task event schema before publishing to Cortex.

    Args:
        event: Event dict with 'name' and 'context' keys

    Returns:
        (is_valid, errors): Tuple of validation result and error list
    """
    errors = []

    if not isinstance(event, dict):
        return False, ["Event must be a dictionary"]

    name = event.get("name")
    context = event.get("context")

    # Validate name
    if not name:
        errors.append("Event 'name' is required")
    elif not isinstance(name, str):
        errors.append("Event 'name' must be a string")
    elif not name.startswith("task."):
        errors.append("Task event name must start with 'task.' prefix")

    # Validate context
    if context is None:
        errors.append("Event 'context' is required")
    elif not isinstance(context, dict):
        errors.append("Event 'context' must be a dictionary")
    else:
        if "task_id" not in context:
            errors.append("Task event context must include 'task_id'")

    return len(errors) == 0, errors
```

<!-- end: normative -->

### **10.2 Idempotent Evidence Emission**

<!-- begin: normative -->

```python
from django.core.cache import cache

EVIDENCE_CACHE_TTL = 86400  # 24 hours


def emit_task_evidence_once(
    correlation_id: str,
    event_name: str,
    context: dict,
    cache_ttl: int = EVIDENCE_CACHE_TTL,
) -> bool:
    """
    Emit task evidence event exactly once per correlation_id.

    Uses Django cache as idempotency store.

    Args:
        correlation_id: Unique identifier for this evidence emission
        event_name: Event name (must start with 'task.')
        context: Event payload dict
        cache_ttl: Cache TTL in seconds (default 24h)

    Returns:
        True if event was emitted, False if already exists
    """
    if not correlation_id:
        raise ValueError("correlation_id is required")

    cache_key = f"task_evidence:{correlation_id}"

    # Idempotency check
    if cache.get(cache_key):
        return False

    # Validate event
    is_valid, errors = validate_task_event({"name": event_name, "context": context})
    if not is_valid:
        raise ValueError(f"Invalid task event: {', '.join(errors)}")

    # Publish to Cortex
    from syn.synara.cortex import Cortex
    result = Cortex.publish(name=event_name, context=context, correlation_id=correlation_id)

    if result:
        cache.set(cache_key, True, cache_ttl)
        return True
    return False
```

**Evidence Emission Requirements:**
- MUST use cache-based idempotency
- MUST validate event before publishing
- MUST return boolean indicating emission status
- Cache TTL SHOULD be 24 hours by default

<!-- end: normative -->

---

## **11. TESTING REQUIREMENTS**

### **11.1 Unit Test Coverage**

<!-- begin: normative -->
<!-- rule: mandatory -->

The following unit tests MUST be implemented per TST-001:

<!-- table: test-coverage -->
| Test Case | Description | Assertions |
|-----------|-------------|------------|
| `test_task_create_reflex` | Create task via reflex | Task created, event emitted |
| `test_task_create_idempotent` | Duplicate correlation_id | Returns existing task |
| `test_task_update_status` | Status transition | Status updated, timestamps set |
| `test_task_terminal_sets_completed_at` | Terminal status | completed_at auto-set |
| `test_task_in_progress_sets_started_at` | In progress status | started_at auto-set |
| `test_tasklog_immutable_save` | Update existing log | ValidationError raised |
| `test_tasklog_immutable_delete` | Delete log | ValidationError raised |
| `test_task_manager_tenant_filter` | Tenant isolation | Only tenant tasks returned |
| `test_validate_task_event` | Event validation | Errors for invalid events |
| `test_emit_evidence_idempotent` | Duplicate emission | False on second call |

**Test Example:**

```python
from django.test import TestCase
from django.core.exceptions import ValidationError

from syn.task.models import TaskLog
from syn.task.reflexes import task_create


class TaskLogImmutabilityTests(TestCase):
    def test_tasklog_cannot_be_updated(self):
        """TaskLog entries are immutable."""
        log = TaskLog.objects.create(
            parent_correlation_id=uuid.uuid4(),
            event_name="task.created",
            actor="test@example.com",
            after_snapshot={"test": "data"},
        )

        log.reason = "Updated reason"
        with self.assertRaises(ValidationError) as context:
            log.save()

        self.assertIn("immutable", str(context.exception))

    def test_tasklog_cannot_be_deleted(self):
        """TaskLog entries cannot be deleted."""
        log = TaskLog.objects.create(
            parent_correlation_id=uuid.uuid4(),
            event_name="task.created",
            actor="test@example.com",
            after_snapshot={"test": "data"},
        )

        with self.assertRaises(ValidationError) as context:
            log.delete()

        self.assertIn("cannot be deleted", str(context.exception))
```

<!-- end: normative -->

### **11.2 Integration Test Requirements**

<!-- begin: normative -->

Integration tests MUST verify:

1. **Reflex → Event → Log chain**: Reflex creates task, emits event, logs audit
2. **Signal → Cortex integration**: Post-save signals emit Cortex events
3. **Tenant isolation end-to-end**: Tenant A cannot see Tenant B tasks
4. **Registry PROTECT cascade**: Deleting used registry raises error

<!-- end: normative -->

---

## **12. MIGRATION PATTERNS**

### **12.1 Safe Migration Practices**

<!-- begin: normative -->

Per MIG-001, task migrations MUST:

1. **Add indexes with CONCURRENTLY**:
```python
from django.contrib.postgres.operations import AddIndexConcurrently

class Migration(migrations.Migration):
    atomic = False  # Required for CONCURRENTLY

    operations = [
        AddIndexConcurrently(
            model_name='task',
            index=models.Index(fields=['correlation_id'], name='task_correlation_id'),
        ),
    ]
```

2. **Add nullable columns before making required**:
```python
# Step 1: Add nullable
migrations.AddField(
    model_name='task',
    name='new_field',
    field=models.CharField(max_length=255, null=True, blank=True),
),
# Step 2: Backfill data (data migration)
# Step 3: Make non-nullable in separate migration
```

3. **Never drop columns with data**:
- Mark as deprecated
- Remove from code
- Drop in future release after verification

<!-- end: normative -->

---

## **13. CANON INTEGRATION**

### **13.1 Cross-Standard Dependencies**

<!-- begin: normative -->

<!-- table: integration-mapping -->
| Standard | Integration Point | TASK-002 Implementation |
|----------|------------------|-------------------------|
| **SBL-001** | Cortex.publish | Signal handlers, reflexes |
| **EVT-001** | Event schemas | JSON Schema in `schemas/` |
| **CTG-001** | Correlation lineage | `parent_correlation_id` → `correlation_id` edges |
| **SEC-001** | Tenant isolation | TaskManager._filter_by_tenant() |
| **AUD-001** | Audit trails | TaskLog immutability |
| **LOG-001** | Logging | `logger.info/warning/error` |
| **TST-001** | Testing | Unit/integration test coverage |
| **MIG-001** | Migrations | CONCURRENTLY, nullable-first |
| **DAT-001** | Field types | UUID, DateTime, JSONField |
| **DAT-002** | Relationships | Registry FKs with PROTECT |
| **DAT-003** | Indexes | Compound indexes in Meta |

<!-- end: normative -->

---

## **14. ANTI-PATTERNS**

### **14.1 Blocking Signal Handlers**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
@receiver(post_save, sender=Task)
def task_post_save_handler(sender, instance, created, **kwargs):
    # Blocking HTTP call in signal handler
    requests.post("https://external-api.com/webhook", json={...})
```

✅ **CORRECT:**
```python
@receiver(post_save, sender=Task)
def task_post_save_handler(sender, instance, created, **kwargs):
    # Emit event to Cortex - async processing via reflexes
    Cortex.publish("task.created", {...})
```

<!-- end: normative -->

### **14.2 Direct ORM in Reflexes**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
def task_create(...):
    # Direct query without tenant filter
    existing = Task.objects.filter(title=title).first()
```

✅ **CORRECT:**
```python
def task_create(...):
    # Query via TaskManager with tenant isolation
    existing = Task.objects.filter(correlation_id=corr_id).first()
```

<!-- end: normative -->

### **14.3 Raising Exceptions in Signals**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
@receiver(post_save, sender=Task)
def task_post_save_handler(sender, instance, created, **kwargs):
    if error_condition:
        raise ValueError("Something went wrong")  # Breaks save transaction!
```

✅ **CORRECT:**
```python
@receiver(post_save, sender=Task)
def task_post_save_handler(sender, instance, created, **kwargs):
    try:
        # Event emission logic
    except Exception as e:
        logger.error(f"Error in signal: {e}", exc_info=True)
        # Do NOT re-raise - best-effort event emission
```

<!-- end: normative -->

---

## **15. ACCEPTANCE CRITERIA**

### **15.1 Implementation Compliance**

<!-- begin: normative -->

<!-- table: acceptance-criteria -->
| Criterion | Metric | Method |
|-----------|--------|--------|
| TaskManager tenant filter | 100% queries filtered | Code review |
| TaskLog immutability | save/delete raise error | Unit test |
| Signal event emission | All saves emit events | Integration test |
| Reflex atomic transactions | All reflexes in @transaction.atomic | Code review |
| Primitive purity | No DB ops in primitives | Code review |
| Admin read-only TaskLog | has_add/change/delete return False | Unit test |
| Seed command idempotent | get_or_create used | Code review |
| Evidence idempotency | Cache-based dedup | Unit test |

<!-- end: normative -->

---

## **16. COMPLIANCE MAPPING**

### **16.1 SOC 2**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Control | Requirement | TASK-002 Implementation |
|---------|-------------|-------------------------|
| CC7.2 | Change management | TaskLog immutability, signal emissions |
| CC6.1 | Logical access | TaskManager tenant isolation |
| CC7.1 | Monitoring | Cortex event emissions |

<!-- end: normative -->

### **16.2 ISO 27001:2022**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Clause | Requirement | TASK-002 Implementation |
|--------|-------------|-------------------------|
| A.12.4.1 | Event logging | Signal handlers, TaskLog |
| A.12.4.2 | Protection of logs | TaskLog immutability |
| A.9.4.1 | Access restriction | TaskManager auto-filtering |

<!-- end: normative -->

---

## **17. PROJECT MODEL IMPLEMENTATION**

### **17.1 Project Model**

<!-- begin: normative -->

Per **TASK-001 §17.2**, the Project model implementation:

```python
# syn/task/models.py

class Project(TenantScopedModel):
    """Project entity per TASK-001 §17.2."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    correlation_id = models.UUIDField(default=uuid.uuid4, db_index=True)
    parent_correlation_id = models.UUIDField(null=True, blank=True, db_index=True)

    code = models.CharField(max_length=32)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    status = models.ForeignKey(
        'ProjectStatus',
        on_delete=models.PROTECT,
        related_name='projects'
    )
    priority = models.ForeignKey(
        'ProjectPriority',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='projects'
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='owned_projects'
    )

    start_date = models.DateField(null=True, blank=True)
    target_date = models.DateField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    is_deleted = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'code'],
                name='unique_project_code_per_tenant'
            )
        ]
        indexes = [
            models.Index(fields=['tenant_id', 'status']),
            models.Index(fields=['tenant_id', 'owner']),
        ]

    objects = ProjectManager()
```

<!-- end: normative -->

### **17.2 Project Registry Models**

<!-- begin: normative -->

```python
class ProjectStatus(models.Model):
    """Project status registry per TASK-001 §17.3.1."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=32, unique=True)
    label = models.CharField(max_length=64)
    color = models.CharField(max_length=7, blank=True)
    weight = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_terminal = models.BooleanField(default=False)

    class Meta:
        ordering = ['weight', 'label']
        verbose_name_plural = 'Project Statuses'


class ProjectPriority(models.Model):
    """Project priority registry per TASK-001 §17.3.2."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=32, unique=True)
    label = models.CharField(max_length=64)
    color = models.CharField(max_length=7, blank=True)
    weight = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['weight', 'label']
        verbose_name_plural = 'Project Priorities'
```

<!-- end: normative -->

### **17.3 Task-Project Relationship**

<!-- begin: normative -->

Add `project` field to Task model:

```python
class Task(TenantScopedModel):
    # ... existing fields ...

    project = models.ForeignKey(
        'Project',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tasks'
    )
```

<!-- end: normative -->

---

## **18. TASK LINK IMPLEMENTATION**

### **18.1 TaskLink Model**

<!-- begin: normative -->

Per **TASK-001 §18.2**:

```python
class TaskLink(TenantScopedModel):
    """Task relationship link per TASK-001 §18.2."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    correlation_id = models.UUIDField(default=uuid.uuid4, db_index=True)

    source_task = models.ForeignKey(
        'Task',
        on_delete=models.CASCADE,
        related_name='outgoing_links'
    )
    target_task = models.ForeignKey(
        'Task',
        on_delete=models.CASCADE,
        related_name='incoming_links'
    )
    link_type = models.ForeignKey(
        'TaskLinkType',
        on_delete=models.PROTECT,
        related_name='links'
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='created_task_links'
    )
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['source_task', 'target_task', 'link_type'],
                name='unique_task_link'
            ),
            models.CheckConstraint(
                check=~models.Q(source_task=models.F('target_task')),
                name='no_self_link'
            )
        ]
        indexes = [
            models.Index(fields=['source_task']),
            models.Index(fields=['target_task']),
        ]
```

<!-- end: normative -->

### **18.2 TaskLinkType Registry**

<!-- begin: normative -->

```python
class TaskLinkType(models.Model):
    """Task link type registry per TASK-001 §18.3."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=32, unique=True)
    label = models.CharField(max_length=64)
    reverse_label = models.CharField(max_length=64)
    is_blocking = models.BooleanField(default=False)
    is_hierarchical = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['label']
```

<!-- end: normative -->

### **18.3 Blocking Link Validation**

<!-- begin: normative -->

Add to `task_update_status` reflex:

```python
def task_update_status(
    task_id: UUID,
    new_status_code: str,
    actor_id: UUID,
    correlation_id: UUID | None = None,
    reason: str = ""
) -> Task:
    """Update task status with blocking link validation."""
    with transaction.atomic():
        task = Task.objects.select_for_update().get(id=task_id)
        new_status = TaskStatus.objects.get(code=new_status_code)

        # Check blocking links if transitioning to terminal
        if new_status.is_terminal:
            blocking_links = TaskLink.objects.filter(
                source_task=task,
                link_type__is_blocking=True
            ).select_related('target_task', 'target_task__status')

            blockers = [
                link.target_task for link in blocking_links
                if not link.target_task.status.is_terminal
            ]

            if blockers:
                Cortex.publish('task.blocked', {
                    'task_id': str(task.id),
                    'blocking_task_ids': [str(t.id) for t in blockers],
                    'correlation_id': str(task.correlation_id)
                })
                raise ValidationError(
                    f"Task blocked by {len(blockers)} incomplete task(s)"
                )

        # ... continue with status update ...
```

<!-- end: normative -->

---

## **19. TASK TYPE EVENT BINDING IMPLEMENTATION**

### **19.1 TaskTypeEventBinding Model**

<!-- begin: normative -->

Per **TASK-001 §19.2**:

```python
class TaskTypeEventBinding(TenantScopedModel):
    """Task type event binding per TASK-001 §19.2."""

    TRIGGER_PHASES = [
        ('created', 'Created'),
        ('assigned', 'Assigned'),
        ('started', 'Started'),
        ('completed', 'Completed'),
        ('overdue', 'Overdue'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task_type = models.ForeignKey(
        'TaskType',
        on_delete=models.CASCADE,
        related_name='event_bindings'
    )
    event_type = models.CharField(max_length=128)
    trigger_phase = models.CharField(max_length=32, choices=TRIGGER_PHASES)
    payload_template = models.JSONField(default=dict, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'task_type', 'event_type', 'trigger_phase'],
                name='unique_task_type_event_binding'
            )
        ]
```

<!-- end: normative -->

### **19.2 Event Binding Signal Handler**

<!-- begin: normative -->

```python
# syn/task/signals.py

def emit_type_bound_events(task: Task, phase: str):
    """Emit events bound to task type for given phase."""
    bindings = TaskTypeEventBinding.objects.filter(
        task_type=task.task_type,
        trigger_phase=phase,
        is_active=True,
        tenant_id=task.tenant_id
    )

    for binding in bindings:
        payload = {
            'task_id': str(task.id),
            'correlation_id': str(task.correlation_id),
            'parent_correlation_id': str(task.parent_correlation_id) if task.parent_correlation_id else None,
            'task_type': task.task_type.code,
            'event_source': 'task_type_binding',
        }
        payload.update(binding.payload_template or {})

        try:
            Cortex.publish(binding.event_type, payload)
        except Exception as e:
            logger.error(f"Failed to emit bound event {binding.event_type}: {e}")


@receiver(post_save, sender=Task)
def task_post_save_handler(sender, instance, created, **kwargs):
    # ... existing event emission ...

    # Emit type-bound events
    if created:
        emit_type_bound_events(instance, 'created')

    # Check for phase transitions
    if hasattr(instance, '_previous_status'):
        if instance.status.code == 'in_progress':
            emit_type_bound_events(instance, 'started')
        if instance.status.is_terminal:
            emit_type_bound_events(instance, 'completed')
```

<!-- end: normative -->

---

## **20. ADMIN EXTENSIONS**

### **20.1 Project Admin**

<!-- begin: normative -->

```python
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'status', 'priority', 'owner', 'task_count']
    list_filter = ['status', 'priority', 'is_deleted']
    search_fields = ['code', 'name']
    readonly_fields = ['correlation_id', 'completed_at']
    date_hierarchy = 'created_at'

    def task_count(self, obj):
        return obj.tasks.count()
    task_count.short_description = 'Tasks'


@admin.register(ProjectStatus)
class ProjectStatusAdmin(admin.ModelAdmin):
    list_display = ['code', 'colored_label', 'weight', 'is_terminal', 'is_active']
    list_editable = ['weight', 'is_active']


@admin.register(TaskLink)
class TaskLinkAdmin(admin.ModelAdmin):
    list_display = ['source_task', 'link_type', 'target_task', 'created_by']
    list_filter = ['link_type']
    readonly_fields = ['correlation_id']


@admin.register(TaskTypeEventBinding)
class TaskTypeEventBindingAdmin(admin.ModelAdmin):
    list_display = ['task_type', 'event_type', 'trigger_phase', 'is_active']
    list_filter = ['task_type', 'trigger_phase', 'is_active']
```

<!-- end: normative -->

---

## **21. REVISION HISTORY**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-11-27 | Claude | Initial release |
| 1.1 | 2025-11-29 | Claude | Added Project (§17), TaskLink (§18), TaskTypeEventBinding (§19), Admin (§20) |
