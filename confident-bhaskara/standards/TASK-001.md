⟡ **TASK-001: COGNITIVE TASK MANAGEMENT STANDARD**

**Version:** 1.3
**Status:** APPROVED
**Date:** 2025-12-08
**Supersedes:** TASK-001 v1.2 (Added source_module to TaskType)
**Author:** Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 3.0 (Documentation Structure - Mandatory Sections)
- DOC-002 ≥ 1.0 (Cross-Reference & Integration Patterns)
- DAT-001 ≥ 2.0 (Data Model Core - Field Types, Audit Fields)
- DAT-002 ≥ 1.0 (Data Model Relationships - Cascade Behavior)
- SBL-001 ≥ 1.0 (Synara Business Layer - Pipeline Architecture)
- SEC-001 ≥ 1.0 (Security Architecture - Tenant Isolation)
- ISO 9001:2015 §7.5 (Documented Information)
- ISO 27001:2022 A.9.4 (Access Control)
- SOC 2 CC7.2 (Automated Lifecycle Management)
**Machine-Readable:** TASK-001.yaml
**Module Location:** syn/task/
**Related Standards:**
- TASK-002 ≥ 1.0 (Task Implementation Standard)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

<!-- begin: informative -->

TASK-001 defines the **Cognitive Task Management Standard** for Synara—a philosophical and technical framework for human-executable work items that function as an action item register within the cognitive system.

<!-- end: informative -->

<!-- begin: normative -->

This standard establishes:
- **Task Entity Definition**: Correlation-first task model with audit compliance (§4)
- **Registry Architecture**: Configurable status, priority, and type registries (§5)
- **Lifecycle Management**: Status transitions with automatic timestamp logic (§6)
- **Reflex Operations**: Deterministic, idempotent task mutations (§7)
- **Audit Trail Requirements**: SOC2/ISO 27001 compliant immutable logging (§8)
- **Event Schema Definitions**: CTG-integrated event emission patterns (§9)
- **Multi-Tenancy Support**: Tenant-scoped task isolation (§10)

**Split Architecture (TASK Dyad):**

<!-- table: integration-mapping -->
| Standard | Focus | Content | Key Sections |
|----------|-------|---------|--------------|
| **TASK-001** | Core Concepts | Philosophy, entity definitions, lifecycle, anti-patterns | §4-14 |
| **TASK-002** | Implementation | Django models, signals, reflexes, admin, testing | §4-12 |

**Core Principle:**

> Tasks are the human interface to Synara's cognitive architecture. Every task is correlation-identified, every mutation is logged, every state change is an event.

<!-- end: normative -->

### **1.2 Philosophical Foundation**

<!-- begin: informative -->

The Cognitive Task Management system embodies several key principles:

1. **Correlation-First Architecture**: Tasks are identified by `correlation_id`, not foreign keys. This enables CTG (Causal Trace Graph) edge creation without cross-module coupling.

2. **Registry-Based Configurability**: Status, priority, and type are not hardcoded enums but configurable registries that adapt to domain requirements (manufacturing, healthcare, defense, corporate).

3. **Immutable Audit**: Every task operation creates an immutable log entry, enabling complete reconstruction of task history for compliance audits.

4. **Event-Driven Integration**: All mutations emit deterministic events via Cortex, enabling downstream automation via reflexes.

5. **Domain-Agnostic Design**: The task model accommodates any domain through extensible JSONFields (attributes, metadata) without schema changes.

<!-- end: informative -->

### **1.3 Scope**

**Applies to:**
- All human-executable work items in Synara
- Action items, defects, features, investigations, compliance tasks
- Tasks linked to any parent entity (projects, kaizens, events) via correlation
- Multi-tenant SaaS deployments

**Does NOT apply to:**
- Automated scheduler tasks (see SCH-001)
- System-internal batch jobs (see SCH-002)
- AI/ML model execution (see SCH-003)
- Governance rule definitions (see GOV-001)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Standard | Section | Requirement | TASK-001 Implementation |
|----------|---------|-------------|-------------------------|
| **DOC-001** | §4 | Mandatory sections | Document structure |
| **DOC-002** | §4-5 | Cross-reference syntax | § notation throughout |
| **DAT-001** | §4-5 | Field type definitions | UUID, DateTime, JSONField patterns |
| **DAT-001** | §9 | Audit fields | created_at, updated_at, is_deleted |
| **DAT-002** | §4-5 | Relationship patterns | Registry ForeignKeys, PROTECT cascade |
| **DAT-003** | §5 | Indexing strategy | Correlation, tenant, status indexes |
| **SBL-001** | §7 | Layer 7 primitives | Pure business logic in primitives |
| **SEC-001** | §5.2 | Tenant isolation | TaskManager auto-filtering |

**Reference:** All task operations MUST emit events per SBL-001 pipeline architecture.

<!-- end: normative -->

### **2.2 External Standards**

<!-- begin: normative -->

**ISO 9001:2015 - Quality Management Systems**
- §7.5 Documented Information - Audit trail requirements

**ISO 27001:2022 - Information Security Management**
- A.9.4 Access Control - Task assignment validation
- A.12.4 Logging - Immutable audit logs

**SOC 2 - Service Organization Control**
- CC7.2 Change Management - Status transition logging
- CC6.1 Access Control - Tenant-scoped queries

**JSON Schema Draft-07**
- Event schema validation

<!-- end: normative -->

---

## **3. TERMINOLOGY**

### **3.1 Core Definitions**

<!-- begin: normative -->

**Task**
- A human-executable work item identified by `correlation_id`
- Contains status, priority, type, ownership, and temporal metadata
- Linked to parent entities via `parent_correlation_id` (not FK)

**Correlation ID**
- UUID primary identifier for CTG (Causal Trace Graph) integration
- Enables cross-module references without foreign keys
- Immutable once assigned

**Parent Correlation ID**
- UUID linking task to parent entity (project, kaizen, event, parent task)
- Creates directed edge in CTG: parent → child
- Null for root-level tasks

**Terminal Status**
- A status with `is_terminal=True` (e.g., Completed, Cancelled)
- Automatically sets `completed_at` timestamp
- Prevents further state changes

**Reflex**
- Deterministic, idempotent operation that mutates task state
- Always writes audit log and emits event
- Atomic transaction boundary

**TaskLog**
- Write-only, immutable audit entry
- Captures before/after snapshots, actor, timestamp, reason
- Cannot be updated or deleted (compliance requirement)

<!-- end: normative -->

### **3.2 Polymorphic Taxonomy Principle**

<!-- begin: normative -->

> **Core Principle (SYS-100 §8.6):** All task taxonomies (statuses, priorities, types) are **user-defined via registries**, not hardcoded enums. Users can customize labels and add new values without code deployment.

**Pattern Reference:** MOD-001 §4 (Registry Pattern)

**Capabilities:**
- **Custom Labels**: Organizations can rename "In Progress" to "Active" if desired
- **Runtime Addition**: Add new statuses, priorities, or types without code deployment
- **Tenant-Specific**: Each tenant can have unique task taxonomies
- **Display Ordering**: Business users reorder dropdowns via `display_order`
- **Soft Delete**: Deactivate values while preserving historical references

**Registry Models:**

| Registry | Purpose | Fields |
|----------|---------|--------|
| `TaskStatusRegistry` | User-defined status classifications | `code`, `label`, `color`, `is_terminal`, `display_order`, `is_active`, `tenant_id` |
| `TaskPriorityRegistry` | User-defined priority classifications | `code`, `label`, `color`, `weight`, `display_order`, `is_active`, `tenant_id` |
| `TaskTypeRegistry` | User-defined type classifications with module tracking | `code`, `label`, `icon`, `color`, `source_module`, `display_order`, `is_active`, `tenant_id` |

> **Source Module Tracking (§5.3):** The `source_module` field in `TaskTypeRegistry` identifies which Synara module created/owns the task type. This enables filtering task types by owning module and tracing tasks to their originating system. Default value: `task`. Future modules will register their own task types with their module name.

<!-- end: normative -->

### **3.3 Status Definitions (Suggested Seed Data)**

<!-- begin: normative -->

**Task Statuses (Labels Customizable):**

<!-- table: type-enumeration -->
| Code | Suggested Label | Terminal | Description |
|------|-----------------|----------|-------------|
| `open` | Open | No | Task is ready to be worked on |
| `in_progress` | In Progress | No | Work is actively underway |
| `blocked` | Blocked | No | Task blocked by external dependency |
| `completed` | Completed | Yes | Task successfully completed |
| `cancelled` | Cancelled | Yes | Task cancelled or obsolete |

> **Note:** Per TASK-001 §3.2, statuses are stored in `TaskStatusRegistry` and fully user-customizable. Values above are suggested seed data.

<!-- end: normative -->

### **3.4 Priority Definitions (Suggested Seed Data)**

<!-- begin: normative -->

**Task Priorities (Labels Customizable):**

<!-- table: type-enumeration -->
| Code | Suggested Label | Weight | Description |
|------|-----------------|--------|-------------|
| `critical` | Critical | 100 | Immediate attention required |
| `high` | High | 75 | Important, should be prioritized |
| `medium` | Medium | 50 | Normal priority |
| `low` | Low | 25 | Can be deferred |

> **Note:** Per TASK-001 §3.2, priorities are stored in `TaskPriorityRegistry` and fully user-customizable. Weight enables numeric sorting.

<!-- end: normative -->

---

## **4. TASK ENTITY DEFINITION**

### **4.1 Core Fields**

<!-- begin: normative -->
<!-- rule: mandatory -->

The `Task` model MUST include the following fields:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Auto | Primary key (internal) |
| `correlation_id` | UUID | Auto | CTG identifier (immutable) |
| `parent_correlation_id` | UUID | No | Parent entity correlation |
| `title` | CharField(500) | Yes | Short, actionable title |
| `description` | TextField | No | Detailed description |
| `status` | FK(TaskStatus) | Yes | Current status |
| `priority` | FK(TaskPriority) | Yes | Task priority |
| `task_type` | FK(TaskType) | Yes | Task category |
| `assignee` | CharField(255) | No | Assignee identifier |
| `owner` | CharField(255) | No | Owner/creator identifier |
| `due_date` | DateTimeField | No | Target completion date |
| `started_at` | DateTimeField | No | Work start timestamp |
| `completed_at` | DateTimeField | No | Completion timestamp |
| `attributes` | JSONField | No | Domain-specific data |
| `metadata` | JSONField | No | System metadata |
| `tenant_id` | CharField(255) | No | Multi-tenant identifier |
| `created_at` | DateTimeField | Auto | Creation timestamp |
| `updated_at` | DateTimeField | Auto | Last update timestamp |

<!-- end: normative -->

### **4.2 Correlation Architecture**

<!-- begin: normative -->

**Correlation-First Rule:**

Tasks MUST use `correlation_id` for all cross-module references:

```python
# ✅ CORRECT: Pure correlation semantics
task = task_create(
    title="Fix bug",
    parent_correlation_id=project.correlation_id,  # Links via correlation
    ...
)

# ❌ WRONG: Cross-module foreign key
class Task(models.Model):
    project = models.ForeignKey(Project, ...)  # FORBIDDEN
```

**CTG Edge Creation:**

```
parent_correlation_id → correlation_id
```

This creates a directed edge in the Causal Trace Graph without schema coupling.

<!-- end: normative -->

### **4.3 Index Strategy**

<!-- begin: normative -->

The `Task` model MUST include the following indexes per DAT-003 §5:

<!-- table: index-definitions -->
| Index Name | Fields | Purpose |
|------------|--------|---------|
| `task_correlation_id` | `[correlation_id]` | Correlation lookup |
| `task_parent_corr_id` | `[parent_correlation_id]` | Parent tracing |
| `task_tenant_status` | `[tenant_id, status]` | Tenant dashboard |
| `task_tenant_assignee` | `[tenant_id, assignee]` | Assignment queries |
| `task_due_date` | `[due_date]` | Due date filtering |
| `task_created_at` | `[created_at]` | Time-based queries |
| `task_assignee_status` | `[assignee, status]` | My tasks |
| `task_owner_status` | `[owner, status]` | Created tasks |
| `task_status_pri_due` | `[status, priority, due_date]` | Dashboard sorting |

<!-- end: normative -->

---

## **5. REGISTRY ARCHITECTURE**

### **5.1 TaskStatus Registry**

<!-- begin: normative -->

The `TaskStatus` model MUST include:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Auto | Primary key |
| `name` | CharField(100) | Yes | Display name |
| `slug` | SlugField(100) | Yes | URL-safe identifier |
| `description` | TextField | No | Status description |
| `color` | CharField(7) | No | Hex color code |
| `is_terminal` | BooleanField | Yes | Prevents further transitions |
| `display_order` | IntegerField | Yes | UI ordering |
| `is_active` | BooleanField | Yes | Soft delete flag |
| `created_at` | DateTimeField | Auto | Creation timestamp |
| `updated_at` | DateTimeField | Auto | Update timestamp |

**Invariant:** If `is_terminal=True`, the task cannot transition to other statuses and `completed_at` MUST be set.

<!-- end: normative -->

### **5.2 TaskPriority Registry**

<!-- begin: normative -->

The `TaskPriority` model MUST include:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Auto | Primary key |
| `name` | CharField(100) | Yes | Display name |
| `slug` | SlugField(100) | Yes | URL-safe identifier |
| `description` | TextField | No | Priority description |
| `color` | CharField(7) | No | Hex color code |
| `weight` | IntegerField | Yes | Numeric weight (0-100) |
| `display_order` | IntegerField | Yes | UI ordering |
| `is_active` | BooleanField | Yes | Soft delete flag |

**Usage:** `weight` enables numeric sorting and urgency calculations.

<!-- end: normative -->

### **5.3 TaskType Registry**

<!-- begin: normative -->

The `TaskType` model MUST include:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Auto | Primary key |
| `name` | CharField(100) | Yes | Display name |
| `slug` | SlugField(100) | Yes | URL-safe identifier |
| `description` | TextField | No | Type description |
| `icon` | CharField(50) | No | Icon identifier |
| `color` | CharField(7) | No | Hex color code |
| `display_order` | IntegerField | Yes | UI ordering |
| `is_active` | BooleanField | Yes | Soft delete flag |

**Default Types:** Defect, Feature, Investigation, Documentation, Compliance

<!-- end: normative -->

---

## **6. LIFECYCLE MANAGEMENT**

### **6.1 Status Lifecycle**

<!-- begin: normative -->

Tasks follow a defined state machine:

<!-- diagram: state-transition | standards: TASK-001 -->
```
      ┌──────────────────────────────────────┐
      │                                      │
      v                                      │
   [OPEN] ──────► [IN_PROGRESS] ──────► [COMPLETED]
      │                │                     ^
      │                │                     │
      │                v                     │
      │           [BLOCKED] ─────────────────┤
      │                │                     │
      │                v                     │
      └──────────────────────────────► [CANCELLED]
```

**Transition Rules:**

| From | To | Automatic Action |
|------|----|-----------------|
| Any | `in_progress` | Set `started_at` if null |
| Any | Terminal | Set `completed_at` to now() |

<!-- end: normative -->

### **6.2 Temporal Field Logic**

<!-- begin: normative -->

**started_at:**
- Set automatically when status transitions to `in_progress`
- Only set if currently null (preserves original start time)

**completed_at:**
- Set automatically when status transitions to terminal (`is_terminal=True`)
- Required for terminal statuses
- Enables duration calculation: `completed_at - created_at`

**Implementation (Primitive):**

```python
# syn/task/primitives/lifecycle.py
def task_update_status(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Calculate status update with auto-completion logic (Layer 7 - PURE).
    """
    if is_terminal and not current_completed_at:
        completed_at = timezone.now().isoformat()

    if new_status_slug == "in_progress" and not current_started_at:
        started_at = timezone.now().isoformat()

    return {
        'updates': {'status_slug': new_status_slug, ...},
        'completed_at': completed_at,
        'started_at': started_at,
    }
```

<!-- end: normative -->

---

## **7. REFLEX OPERATIONS**

### **7.1 Reflex Requirements**

<!-- begin: normative -->
<!-- rule: mandatory -->

All task mutations MUST go through reflexes (never direct ORM):

```python
# ✅ CORRECT: Use reflex
from syn.task.reflexes import task_create
task = task_create(title="Fix bug", status_slug="open", ...)

# ❌ WRONG: Direct ORM (no audit trail, no events)
task = Task.objects.create(title="Fix bug", ...)
```

**Reflex Contract:**

1. Accept `correlation_id` and optional `parent_correlation_id`
2. Mutate database state within atomic transaction
3. Write immutable TaskLog entry with before/after snapshots
4. Emit deterministic Synara event via Cortex
5. Maintain idempotency where applicable

<!-- end: normative -->

### **7.2 Available Reflexes**

<!-- begin: normative -->

<!-- table: reflex-definitions -->
| Reflex | Purpose | Event Emitted |
|--------|---------|---------------|
| `task_create` | Create new task | `task.created` |
| `task_assign` | Change assignee | `task.assigned` |
| `task_update_status` | Status transition | `task.status_changed`, `task.completed` |
| `task_comment` | Add comment | `task.commented` |
| `task_update` | Update fields | `task.updated` |

**Idempotency:**

- `task_create`: If explicit `correlation_id` provided and exists, returns existing task
- `task_comment`: If explicit `comment_correlation_id` provided and exists, returns existing comment

<!-- end: normative -->

### **7.3 Reflex Signatures**

<!-- begin: normative -->

**task_create:**

```python
def task_create(
    title: str,
    status_slug: str,
    priority_slug: str,
    task_type_slug: str,
    actor: str,
    correlation_id: Optional[str] = None,
    parent_correlation_id: Optional[str] = None,
    description: str = "",
    assignee: str = "",
    owner: str = "",
    due_date: Optional[datetime] = None,
    attributes: Optional[Dict] = None,
    metadata: Optional[Dict] = None,
    tenant_id: Optional[str] = None,
    reason: str = "",
) -> Task:
```

**task_update_status:**

```python
def task_update_status(
    task_correlation_id: str,
    status_slug: str,
    actor: str,
    reason: str = "",
) -> Task:
```

<!-- end: normative -->

---

## **8. AUDIT TRAIL REQUIREMENTS**

### **8.1 TaskLog Model**

<!-- begin: normative -->
<!-- rule: mandatory -->

The `TaskLog` model provides immutable audit entries:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Auto | Primary key |
| `correlation_id` | UUID | Auto | Log entry identifier |
| `parent_correlation_id` | UUID | Yes | Task correlation_id |
| `event_name` | CharField(100) | Yes | Event type |
| `actor` | CharField(255) | Yes | Who performed action |
| `before_snapshot` | JSONField | No | State before change |
| `after_snapshot` | JSONField | Yes | State after change |
| `changes` | JSONField | No | Field-level changes |
| `reason` | TextField | No | Change justification |
| `metadata` | JSONField | No | Additional context |
| `tenant_id` | CharField(255) | No | Tenant identifier |
| `created_at` | DateTimeField | Auto | Timestamp |

**Immutability Enforcement:**

```python
def save(self, *args, **kwargs):
    if self.pk:
        raise ValidationError("TaskLog entries are immutable")
    super().save(*args, **kwargs)

def delete(self, *args, **kwargs):
    raise ValidationError("TaskLog entries cannot be deleted")
```

<!-- end: normative -->

### **8.2 Event Names**

<!-- begin: normative -->

Standard event names for TaskLog entries:

<!-- table: type-enumeration -->
| Event Name | Trigger | Before Snapshot |
|------------|---------|-----------------|
| `task.created` | New task | Null |
| `task.assigned` | Assignee change | Yes |
| `task.status_changed` | Status transition | Yes |
| `task.completed` | Terminal status | Yes |
| `task.commented` | Comment added | Null |
| `task.updated` | Field update | Yes |

<!-- end: normative -->

### **8.3 Snapshot Format**

<!-- begin: normative -->

TaskLog `before_snapshot` and `after_snapshot` MUST include:

```json
{
  "id": "uuid",
  "correlation_id": "uuid",
  "parent_correlation_id": "uuid or null",
  "title": "string",
  "description": "string",
  "status": {
    "id": "uuid",
    "name": "string",
    "is_terminal": true/false
  },
  "priority": {
    "id": "uuid",
    "name": "string",
    "weight": number
  },
  "task_type": {
    "id": "uuid",
    "name": "string"
  },
  "assignee": "string",
  "owner": "string",
  "due_date": "ISO datetime or null",
  "started_at": "ISO datetime or null",
  "completed_at": "ISO datetime or null",
  "attributes": {},
  "metadata": {},
  "tenant_id": "string or null",
  "created_at": "ISO datetime",
  "updated_at": "ISO datetime"
}
```

<!-- end: normative -->

---

## **9. EVENT SCHEMA DEFINITIONS**

### **9.1 Event Schema Requirements**

<!-- begin: normative -->

All task events MUST have JSON Schema definitions in `syn/task/schemas/`:

<!-- table: schema-mapping -->
| Event | Schema File | Required Fields |
|-------|-------------|-----------------|
| `task.created` | `task_created.json` | task_id, correlation_id, title, status, priority, actor |
| `task.assigned` | `task_assigned.json` | task_id, correlation_id, old_assignee, new_assignee, actor |
| `task.status_changed` | `task_status_changed.json` | task_id, correlation_id, previous_status, status, actor |
| `task.completed` | `task_completed.json` | task_id, correlation_id, completed_at, duration_seconds |
| `task.commented` | `task_commented.json` | task_id, correlation_id, comment_correlation_id, body_preview, author |
| `task.updated` | `task_updated.json` | task_id, correlation_id, fields_updated, actor |

<!-- end: normative -->

### **9.2 Schema Example**

<!-- begin: informative -->

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://synara.io/schemas/task.created.json",
  "title": "task.created Event Schema",
  "type": "object",
  "required": ["task_id", "correlation_id", "title", "status", "priority", "actor"],
  "properties": {
    "task_id": { "type": "string", "format": "uuid" },
    "correlation_id": { "type": "string", "format": "uuid" },
    "parent_correlation_id": { "type": ["string", "null"], "format": "uuid" },
    "title": { "type": "string", "maxLength": 500 },
    "status": { "type": "string" },
    "priority": { "type": "string" },
    "actor": { "type": "string" }
  }
}
```

<!-- end: informative -->

---

## **10. MULTI-TENANCY SUPPORT**

### **10.1 Tenant Isolation**

<!-- begin: normative -->
<!-- rule: mandatory -->

Task queries MUST be automatically scoped to current tenant via `TaskManager`:

```python
class TaskQuerySet(models.QuerySet):
    def _filter_by_tenant(self, queryset):
        tenant = get_current_tenant()
        if tenant:
            return queryset.filter(tenant_id=tenant.id)
        return queryset

    def all(self):
        return self._filter_by_tenant(super().all())

    def filter(self, *args, **kwargs):
        return self._filter_by_tenant(super().filter(*args, **kwargs))
```

**Automatic Tenant Injection:**

```python
def create(self, **kwargs):
    tenant = get_current_tenant()
    if tenant and "tenant_id" not in kwargs:
        kwargs["tenant_id"] = tenant.id
    return super().create(**kwargs)
```

<!-- end: normative -->

### **10.2 Tenant-Scoped Indexes**

<!-- begin: normative -->

Multi-tenant queries MUST use compound indexes per DAT-003 §5:

```python
indexes = [
    models.Index(fields=["tenant_id", "status"], name="task_tenant_status"),
    models.Index(fields=["tenant_id", "assignee"], name="task_tenant_assignee"),
]
```

<!-- end: normative -->

---

## **11. TASK COMMENT MODEL**

### **11.1 TaskComment Definition**

<!-- begin: normative -->

The `TaskComment` model provides correlation-linked comments:

<!-- table: field-definitions -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Auto | Primary key |
| `correlation_id` | UUID | Auto | Comment identifier |
| `parent_correlation_id` | UUID | Yes | Task correlation_id |
| `body` | TextField | Yes | Comment text (markdown) |
| `author` | CharField(255) | Yes | Author identifier |
| `metadata` | JSONField | No | Mentions, attachments |
| `is_deleted` | BooleanField | No | Soft delete flag |
| `deleted_at` | DateTimeField | No | Deletion timestamp |
| `deleted_by` | CharField(255) | No | Who deleted |
| `created_at` | DateTimeField | Auto | Creation timestamp |
| `updated_at` | DateTimeField | Auto | Update timestamp |

**Soft Delete Pattern:**

```python
def soft_delete(self, deleted_by: str):
    self.is_deleted = True
    self.deleted_at = timezone.now()
    self.deleted_by = deleted_by
    self.save(update_fields=["is_deleted", "deleted_at", "deleted_by", "updated_at"])
```

<!-- end: normative -->

---

## **12. PRIMITIVES (SBL-001 LAYER 7)**

### **12.1 Primitive Requirements**

<!-- begin: normative -->

Task primitives MUST be **pure functions** per SBL-001 §7:

- Accept `params` and `context` dictionaries
- Return computed result without side effects
- No direct database operations (delegated to persistence layer)
- Raise `ValidationError` for invalid input

<!-- end: normative -->

### **12.2 Available Primitives**

<!-- begin: normative -->

<!-- table: primitive-definitions -->
| Primitive | Location | Purpose |
|-----------|----------|---------|
| `task_update_status` | `primitives/lifecycle.py` | Calculate status transition logic |
| `task_completion_handler` | `primitives/lifecycle.py` | Calculate completion metadata |
| `validate_task_due_date` | `primitives/validation.py` | Validate due date constraints |

**Example:**

```python
def validate_task_due_date(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Validate task due date constraints (Layer 7 primitive).

    Returns:
        {'is_valid': bool, 'error_message': str or None, 'due_date': str or None}
    """
    due_date_str = params.get('due_date')
    is_new_task = params.get('is_new_task', False)

    if is_new_task and due_date < timezone.now():
        return {
            'is_valid': False,
            'error_message': "Due date cannot be in the past for new tasks",
            'due_date': None,
        }

    return {'is_valid': True, 'error_message': None, 'due_date': due_date_str}
```

<!-- end: normative -->

---

## **13. DOMAIN EXAMPLES**

### **13.1 Manufacturing**

<!-- begin: informative -->

```python
task_create(
    title="Perform routine maintenance on CNC machine",
    status_slug="open",
    priority_slug="high",
    task_type_slug="maintenance",
    actor="supervisor@factory.com",
    parent_correlation_id=work_order.correlation_id,
    attributes={
        "equipment_id": "CNC-001",
        "maintenance_type": "preventive",
        "estimated_downtime_hours": 4,
    },
)
```

<!-- end: informative -->

### **13.2 Healthcare**

<!-- begin: informative -->

```python
task_create(
    title="Review patient discharge summary",
    status_slug="open",
    priority_slug="high",
    task_type_slug="clinical_review",
    actor="admin@hospital.org",
    parent_correlation_id=patient_admission.correlation_id,
    attributes={
        "patient_id": "P123456",
        "review_type": "discharge_summary",
        "requires_physician_signature": True,
    },
)
```

<!-- end: informative -->

### **13.3 Corporate Compliance**

<!-- begin: informative -->

```python
task_create(
    title="Complete Q4 financial audit documentation",
    status_slug="open",
    priority_slug="high",
    task_type_slug="compliance",
    actor="cfo@company.com",
    parent_correlation_id=audit_cycle.correlation_id,
    attributes={
        "fiscal_year": 2025,
        "quarter": "Q4",
        "compliance_framework": "SOX",
    },
)
```

<!-- end: informative -->

---

## **14. ANTI-PATTERNS**

### **14.1 Direct ORM Creation**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
# Direct ORM bypasses audit trail and event emission
task = Task.objects.create(
    title="Fix bug",
    status=open_status,
    priority=high_priority,
    task_type=defect_type,
)
```

✅ **CORRECT:**
```python
# Reflex ensures audit trail and event emission
task = task_create(
    title="Fix bug",
    status_slug="open",
    priority_slug="high",
    task_type_slug="defect",
    actor="user@example.com",
)
```

<!-- end: normative -->

### **14.2 Cross-Module Foreign Keys**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
class Task(models.Model):
    project = models.ForeignKey('project.Project', ...)  # Cross-module FK!
    kaizen = models.ForeignKey('kaizen.Kaizen', ...)     # Cross-module FK!
```

✅ **CORRECT:**
```python
class Task(models.Model):
    parent_correlation_id = models.UUIDField(null=True, blank=True, db_index=True)
    # Links via correlation - no schema coupling
```

<!-- end: normative -->

### **14.3 Missing Actor**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
task_update_status(
    task_correlation_id=task.correlation_id,
    status_slug="completed",
    actor="",  # Empty actor - WHO did this?!
)
```

✅ **CORRECT:**
```python
task_update_status(
    task_correlation_id=task.correlation_id,
    status_slug="completed",
    actor="engineer@example.com",  # Always identify the actor
    reason="All acceptance criteria met",  # Always explain why
)
```

<!-- end: normative -->

### **14.4 Hardcoded Enums**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
class TaskStatusChoices(models.TextChoices):
    OPEN = 'open', 'Open'
    COMPLETED = 'completed', 'Completed'
    # Hardcoded - can't add new statuses without code change!

class Task(models.Model):
    status = models.CharField(choices=TaskStatusChoices.choices)
```

✅ **CORRECT:**
```python
class Task(models.Model):
    status = models.ForeignKey(TaskStatus, on_delete=models.PROTECT)
    # Registry-based - add new statuses via admin/seed
```

<!-- end: normative -->

### **14.5 Mutable TaskLog**

<!-- begin: normative -->
<!-- rule: prohibited -->

❌ **WRONG:**
```python
log = TaskLog.objects.get(id=log_id)
log.reason = "Updated reason"  # Violates immutability!
log.save()
```

✅ **CORRECT:**
```python
# TaskLog is write-only. Create new entry if needed.
# Original entries are immutable for audit compliance.
```

<!-- end: normative -->

---

## **15. ACCEPTANCE CRITERIA**

### **15.1 Model Compliance**

<!-- begin: normative -->

<!-- table: acceptance-criteria -->
| Criterion | Metric | Method |
|-----------|--------|--------|
| Task correlation_id | 100% tasks have correlation_id | Model inspection |
| Task indexes | All required indexes present | Migration inspection |
| Registry PROTECT | All FKs use PROTECT cascade | Model inspection |
| Audit fields | All models have created_at, updated_at | Model inspection |
| TaskLog immutability | save() blocks updates | Unit test |
| TaskLog delete blocked | delete() raises error | Unit test |

<!-- end: normative -->

### **15.2 Reflex Compliance**

<!-- begin: normative -->

<!-- table: acceptance-criteria -->
| Criterion | Metric | Method |
|-----------|--------|--------|
| Audit trail | 100% operations logged | Integration test |
| Event emission | 100% operations emit events | Integration test |
| Idempotency | Duplicate correlation_id returns existing | Unit test |
| Transaction atomic | All operations in atomic block | Code review |

<!-- end: normative -->

### **15.3 Multi-Tenancy Compliance**

<!-- begin: normative -->

<!-- table: acceptance-criteria -->
| Criterion | Metric | Method |
|-----------|--------|--------|
| Tenant filtering | All queries scoped to tenant | Integration test |
| Tenant injection | Create auto-injects tenant_id | Unit test |
| No cross-tenant leakage | Tenant A cannot see Tenant B | Security test |

<!-- end: normative -->

---

## **16. COMPLIANCE MAPPING**

### **16.1 ISO 9001:2015**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Clause | Requirement | TASK-001 Implementation |
|--------|-------------|-------------------------|
| §7.5.1 | Documented information required | TaskLog provides complete audit trail |
| §7.5.2 | Creating and updating | Reflex operations with before/after snapshots |
| §7.5.3 | Control of documented information | Immutable TaskLog entries |

<!-- end: normative -->

### **16.2 ISO 27001:2022**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Clause | Requirement | TASK-001 Implementation |
|--------|-------------|-------------------------|
| A.9.4.1 | Access restriction | Tenant-scoped TaskManager |
| A.12.4.1 | Event logging | TaskLog with actor, timestamp, changes |
| A.12.4.2 | Protection of log information | TaskLog immutability enforcement |

<!-- end: normative -->

### **16.3 SOC 2**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Control | Requirement | TASK-001 Implementation |
|---------|-------------|-------------------------|
| CC7.2 | Change management | Status transitions logged with reason |
| CC6.1 | Logical access | Tenant isolation via TaskManager |
| CC7.1 | Monitoring | Event emission for all mutations |

<!-- end: normative -->

---

## **17. PROJECT MANAGEMENT**

### **17.1 Purpose**

<!-- begin: informative -->

Projects provide lightweight grouping and coordination for related tasks. Per **SBL-001 §4.2** (Pipeline Architecture), projects enable workflow orchestration across task sets while maintaining individual task autonomy and CTG traceability.

<!-- end: informative -->

### **17.2 Project Entity**

<!-- begin: normative -->

The **Project** entity provides basic project management capabilities:

<!-- table: project-fields -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | ✓ | Primary key (auto-generated) |
| `correlation_id` | UUID | ✓ | CTG node identifier per **CTG-001 §4.1** |
| `parent_correlation_id` | UUID | | Parent correlation for cascading projects |
| `code` | VARCHAR(32) | ✓ | Unique project code (e.g., "PRJ-2025-001") |
| `name` | VARCHAR(255) | ✓ | Human-readable project name |
| `description` | TEXT | | Project description |
| `status` | FK(ProjectStatus) | ✓ | Registry-based status |
| `priority` | FK(ProjectPriority) | | Registry-based priority |
| `owner` | FK(User) | ✓ | Project owner |
| `start_date` | DATE | | Planned start date |
| `target_date` | DATE | | Target completion date |
| `completed_at` | DATETIME | | Actual completion timestamp |
| `tenant_id` | UUID | ✓ | Tenant isolation per **SEC-001 §5.1** |
| `created_at` | DATETIME | ✓ | Audit timestamp |
| `updated_at` | DATETIME | ✓ | Audit timestamp |
| `is_deleted` | BOOLEAN | ✓ | Soft-delete flag |

**Constraints:**
- **UNIQUE**: (`tenant_id`, `code`)
- **INDEX**: (`tenant_id`, `status`), (`tenant_id`, `owner`), (`correlation_id`)
- **FK CASCADE**: `status` uses PROTECT, `priority` uses PROTECT

<!-- end: normative -->

### **17.3 Project Registry Models**

<!-- begin: normative -->

Per **SYS-100 §8.7** (Polymorphic Taxonomy Principle), project taxonomies use registry models:

#### **17.3.1 ProjectStatusRegistry**

<!-- table: project-status-registry -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | ✓ | Primary key |
| `code` | VARCHAR(32) | ✓ | Machine-readable code |
| `label` | VARCHAR(64) | ✓ | Display label |
| `color` | VARCHAR(7) | | Hex color code |
| `weight` | INTEGER | ✓ | Sort order |
| `is_active` | BOOLEAN | ✓ | Can be assigned |
| `is_terminal` | BOOLEAN | ✓ | Marks project completion |

**Default Entries:**
- `draft` (weight: 0) — Project in planning
- `active` (weight: 50) — Project underway
- `on_hold` (weight: 25) — Project paused
- `completed` (weight: 100, is_terminal: true)
- `cancelled` (weight: 100, is_terminal: true)

#### **17.3.2 ProjectPriorityRegistry**

Follows same pattern as **§4.3.2 TaskPriorityRegistry**.

<!-- end: normative -->

### **17.4 Task-Project Relationship**

<!-- begin: normative -->

Tasks link to projects via foreign key:

```python
# Task model extension
class Task(TenantScopedModel):
    project = models.ForeignKey(
        'Project',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tasks'
    )
```

**Correlation Inheritance:**
When a task is added to a project, if `parent_correlation_id` is null, it MAY inherit the project's `correlation_id` as its `parent_correlation_id` per **CTG-001 §4.3** (Edge Formation).

<!-- end: normative -->

### **17.5 Project Events**

<!-- begin: normative -->

Projects emit events per **EVT-001 §4.1**:

<!-- table: project-events -->
| Event Type | Trigger | Payload Keys |
|------------|---------|--------------|
| `project.created` | Project creation | project_id, correlation_id, code, name |
| `project.updated` | Field modification | project_id, correlation_id, changed_fields |
| `project.status_changed` | Status transition | project_id, from_status, to_status |
| `project.completed` | Terminal status | project_id, completed_at, task_count |
| `project.task_added` | Task linked | project_id, task_id, task_correlation_id |
| `project.task_removed` | Task unlinked | project_id, task_id |

<!-- end: normative -->

---

## **18. TASK LINKING**

### **18.1 Purpose**

<!-- begin: informative -->

Task linking enables dependencies, subtasks, and relationships between tasks. This supports workflow orchestration per **SBL-001 §4.2** and maintains causal traceability per **CTG-001 §4.3**.

<!-- end: informative -->

### **18.2 TaskLink Entity**

<!-- begin: normative -->

The **TaskLink** model defines relationships between tasks:

<!-- table: task-link-fields -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | ✓ | Primary key |
| `correlation_id` | UUID | ✓ | CTG node for this link |
| `source_task` | FK(Task) | ✓ | Origin task |
| `target_task` | FK(Task) | ✓ | Destination task |
| `link_type` | FK(TaskLinkType) | ✓ | Registry-based link type |
| `created_by` | FK(User) | ✓ | Actor who created link |
| `notes` | TEXT | | Link description |
| `tenant_id` | UUID | ✓ | Tenant isolation |
| `created_at` | DATETIME | ✓ | Audit timestamp |

**Constraints:**
- **UNIQUE**: (`source_task`, `target_task`, `link_type`)
- **CHECK**: `source_task != target_task`
- **INDEX**: (`source_task`), (`target_task`), (`correlation_id`)

<!-- end: normative -->

### **18.3 TaskLinkTypeRegistry**

<!-- begin: normative -->

Per **SYS-100 §8.7**, link types use registry pattern:

<!-- table: task-link-type-registry -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | ✓ | Primary key |
| `code` | VARCHAR(32) | ✓ | Machine-readable code |
| `label` | VARCHAR(64) | ✓ | Display label |
| `reverse_label` | VARCHAR(64) | ✓ | Label for reverse direction |
| `is_blocking` | BOOLEAN | ✓ | Target blocks source completion |
| `is_hierarchical` | BOOLEAN | ✓ | Creates parent-child relationship |
| `is_active` | BOOLEAN | ✓ | Can be assigned |

**Default Entries:**

<!-- table: link-type-defaults -->
| Code | Label | Reverse Label | Blocking | Hierarchical |
|------|-------|---------------|----------|--------------|
| `blocks` | Blocks | Blocked by | ✓ | |
| `depends_on` | Depends on | Required by | ✓ | |
| `parent_of` | Parent of | Child of | | ✓ |
| `related_to` | Related to | Related to | | |
| `duplicates` | Duplicates | Duplicated by | | |

<!-- end: normative -->

### **18.4 Link Semantics**

<!-- begin: normative -->

#### **18.4.1 Blocking Links**

When `link_type.is_blocking = True`:
- Source task CANNOT transition to terminal status while target is non-terminal
- Validation occurs in `task_update_status` reflex
- Blocked transitions emit `task.blocked` event

#### **18.4.2 Hierarchical Links**

When `link_type.is_hierarchical = True`:
- Creates CTG edge from parent to child
- Child inherits `parent_correlation_id` from parent's `correlation_id`
- Parent completion requires all children complete (if link is also blocking)

#### **18.4.3 Correlation Propagation**

TaskLinks create CTG edges per **CTG-001 §4.3**:
```
source_task.correlation_id → target_task.correlation_id
```

<!-- end: normative -->

### **18.5 Link Events**

<!-- begin: normative -->

<!-- table: link-events -->
| Event Type | Trigger | Payload Keys |
|------------|---------|--------------|
| `task.linked` | Link created | source_task_id, target_task_id, link_type |
| `task.unlinked` | Link removed | source_task_id, target_task_id, link_type |
| `task.blocked` | Blocking link prevents transition | task_id, blocking_task_ids |

<!-- end: normative -->

---

## **19. TASK TYPE EVENT BINDING**

### **19.1 Purpose**

<!-- begin: informative -->

Task Type Event Binding associates specific event types with TaskType registry entries. This enables type-specific automation, similar to **FORM-001 §9** (Form Type Registry) event associations.

<!-- end: informative -->

### **19.2 TaskTypeEventBinding Entity**

<!-- begin: normative -->

<!-- table: task-type-event-binding -->
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | ✓ | Primary key |
| `task_type` | FK(TaskType) | ✓ | Associated task type |
| `event_type` | VARCHAR(128) | ✓ | Event type code per **EVT-001** |
| `trigger_phase` | VARCHAR(32) | ✓ | When to emit (created, updated, completed) |
| `payload_template` | JSONB | | Additional payload fields |
| `is_active` | BOOLEAN | ✓ | Binding enabled |
| `tenant_id` | UUID | ✓ | Tenant isolation |

**Constraints:**
- **UNIQUE**: (`tenant_id`, `task_type`, `event_type`, `trigger_phase`)

<!-- end: normative -->

### **19.3 Trigger Phases**

<!-- begin: normative -->

<!-- table: trigger-phases -->
| Phase | Description | Base Event |
|-------|-------------|------------|
| `created` | Task creation | `task.created` |
| `assigned` | Task assignment | `task.assigned` |
| `started` | Status → in_progress | `task.started` |
| `completed` | Status → terminal | `task.completed` |
| `overdue` | Due date passed | `task.overdue` |

When a task reaches a trigger phase, bound events are emitted in addition to base events.

<!-- end: normative -->

### **19.4 Event Emission Pattern**

<!-- begin: normative -->

```python
# Signal handler pseudocode
def emit_type_bound_events(task, phase):
    bindings = TaskTypeEventBinding.objects.filter(
        task_type=task.task_type,
        trigger_phase=phase,
        is_active=True,
        tenant_id=task.tenant_id
    )
    for binding in bindings:
        payload = build_task_payload(task)
        payload.update(binding.payload_template or {})
        Cortex.publish(binding.event_type, payload)
```

<!-- end: normative -->

### **19.5 Integration with CTG**

<!-- begin: normative -->

Bound events include correlation context per **CTG-001 §4.1**:
- `correlation_id`: Task's correlation_id
- `parent_correlation_id`: Task's parent_correlation_id
- `causation_id`: The base event's correlation_id (creating causal chain)

This enables tracing from task type-specific events back to the originating task operation.

<!-- end: normative -->

---

## **20. CUSTOM TASK EVENTS**

### **20.1 Purpose**

<!-- begin: informative -->

Custom Task Events enable users to define tenant-specific event names that can be emitted when tasks are created from templates or reach specific lifecycle phases. This is the Task domain implementation of **EVT-001 §24** (Custom Event Architecture).

**Use Cases:**
- Trigger reflexes for industry-specific workflows (e.g., `task.custom.compliance_review_needed`)
- Emit domain events for integration purposes (e.g., `task.custom.equipment_inspection_due`)
- Enable custom automation rules per tenant via **REF-001 §5** (Reflex Triggers)

**Cross-References:**
- **EVT-001 §24**: Custom Event Architecture (domain-agnostic standard)
- **EVT-001 §24.6.1**: Task domain custom events specification
- **EVT-001 §24.4**: CTG integration requirements
- **REF-001 §5**: Reflex trigger configuration
- **SEC-001 §5.2**: Tenant isolation requirements

<!-- end: informative -->

### **20.2 Custom Event Naming Convention**

<!-- begin: normative -->
<!-- rule: mandatory -->

Custom task events MUST follow the **EVT-001 §24.2** naming convention with `task` as the domain:

<!-- table: custom-event-naming | standards: TASK-001 §20.2, EVT-001 §4.1 -->
| Rule | Requirement | Standard |
|------|-------------|----------|
| Prefix | MUST be `task.custom.` | **EVT-001 §4.1** |
| Identifier format | Lowercase alphanumeric with underscores | **EVT-001 §4.1** |
| Max identifier length | 64 characters | **DAT-001 §4.3** |
| Max segments | 4 total (task.custom.domain.action) | **EVT-001 §4.1** |

**Pattern:**
```
task.custom.<identifier>
```

**Validation Rules per EVT-001 §4.1:**
- ✅ Prefix MUST be `task.custom.`
- ✅ Identifier MUST be lowercase alphanumeric with underscores only
- ✅ Maximum identifier length: 64 characters
- ✅ Maximum 4 segments total (task.custom.domain.action allowed)
- ❌ Users MAY NOT modify the prefix
- ❌ Users MAY NOT define events outside `task.custom.*` namespace
- ❌ No version numbers, dashes, or special characters in identifier

**Valid Examples:**
```
task.custom.compliance_review_needed
task.custom.equipment_inspection_due
task.custom.audit.quarterly_review
task.custom.capa.effectiveness_check
```

**Invalid Examples:**
```
task.custom.ComplianceReview          # camelCase - violates EVT-001 §4.1
task.custom.compliance-review         # dashes - violates EVT-001 §4.1
compliance.review.needed              # missing task.custom prefix
task.created.custom                   # custom in wrong position
```

<!-- end: normative -->

### **20.3 CustomTaskEvent Entity**

<!-- begin: normative -->
<!-- rule: mandatory -->

The `CustomTaskEvent` model provides tenant-scoped event name registration per **DAT-001 §4** (Field Type Definitions) and **SEC-001 §5.2** (Tenant Isolation):

<!-- table: custom-task-event-entity | standards: TASK-001 §20.3, DAT-001 §4, SEC-001 §5.2, EVT-001 §24.3 -->
| Field | Type | Required | Standard | Description |
|-------|------|----------|----------|-------------|
| `id` | UUID | ✓ | **DAT-001 §4.1** | Primary key |
| `correlation_id` | UUID | ✓ | **CTG-001 §4.1** | CTG correlation identifier |
| `tenant_id` | UUID | ✓ | **SEC-001 §5.2** | Tenant isolation |
| `event_identifier` | VARCHAR(64) | ✓ | **EVT-001 §24.2** | User-defined identifier (without `task.custom.` prefix) |
| `display_name` | VARCHAR(128) | ✓ | **DAT-001 §4.3** | Human-readable name |
| `description` | TEXT | | **DAT-001 §4.5** | Optional description |
| `is_active` | BOOLEAN | ✓ | **DAT-001 §9.2** | Event enabled for selection |
| `ctg_edge_type` | VARCHAR(32) | ✓ | **EVT-001 §24.4** | CTG edge classification (default: `user_signal`) |
| `created_at` | TIMESTAMP | ✓ | **DAT-001 §9.1** | Creation timestamp |
| `created_by` | VARCHAR(255) | ✓ | **DAT-001 §9.1** | Creating user |
| `updated_at` | TIMESTAMP | ✓ | **DAT-001 §9.1** | Last modification |
| `updated_by` | VARCHAR(255) | | **DAT-001 §9.1** | Modifying user |

**CTG Integration per EVT-001 §24.4:**

Custom task events maintain CTG lineage for causal reasoning:

<!-- table: ctg-fields | standards: TASK-001 §20.3, EVT-001 §24.4, CTG-001 §4 -->
| Field | Purpose | Default | Description |
|-------|---------|---------|-------------|
| `ctg_edge_type` | Edge classification | `user_signal` | How CTG categorizes this custom event |

When emitted, the event payload includes:
- `ctg_parent_event_id`: UUID of the triggering system event (e.g., `task.created`)
- `ctg_edge_type`: Edge type from CustomTaskEvent model

**Constraints per DAT-003 §5:**
- **UNIQUE**: (`tenant_id`, `event_identifier`)
- **CHECK**: `event_identifier` matches pattern `^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*){0,2}$`
- **CHECK**: `ctg_edge_type` IN (`user_signal`, `domain_extension`)

**Computed Property:**
- `full_event_name`: Returns `f"task.custom.{event_identifier}"` per **EVT-001 §24.2**

<!-- end: normative -->

### **20.4 Template Event Emission**

<!-- begin: normative -->
<!-- rule: mandatory -->

TaskTemplate MAY reference CustomTaskEvent entries for automatic emission per **SBL-001 §4.2** (Pipeline Architecture):

<!-- table: template-event-fields | standards: TASK-001 §20.4, DAT-002 §4 -->
| Field | Type | Standard | Description |
|-------|------|----------|-------------|
| `emit_on_instantiate` | M2M(CustomTaskEvent) | **DAT-002 §4.3** | Events to emit when template is instantiated |

**Emission Behavior per SBL-001 §4.2:**
1. When `TaskTemplate.instantiate()` creates a task:
2. For each event in `emit_on_instantiate`:
   - Build standard task payload (task_id, correlation_id, title, etc.) per **EVT-001 §5**
   - Emit event with `full_event_name` via **Cortex.publish()** per **SBL-001 §4.1**
3. Events are emitted AFTER task creation, within the same transaction per **DAT-001 §8**

**Example:**
```python
# Template configuration
template = TaskTemplate.objects.get(code="AUDIT-Q")
custom_event = CustomTaskEvent.objects.get(event_identifier="audit.quarterly_due")
template.emit_on_instantiate.add(custom_event)

# On instantiation - emits via Cortex per SBL-001 §4.1
task = template.instantiate(actor="system@synara.io")
# Emits: task.custom.audit.quarterly_due
```

<!-- end: normative -->

### **20.5 UI Requirements**

<!-- begin: normative -->
<!-- rule: mandatory -->

Custom events MUST be selectable in both **Task Template** and **Direct Task Creation** interfaces per **UI-001 §6** (Form Patterns):

#### **20.5.1 Task Template Interface**

The Task Template creation/edit interface MUST provide:

1. **Event Selection Section**: Multi-select field for choosing registered custom events
2. **Event Registration**: Link/button to create new custom event (modal or inline)
3. **Read-Only Event Name**: Display full event name (user cannot edit prefix)
4. **Validation Feedback**: Real-time validation of event identifier format per **EVT-001 §4.1**

**UI Flow per UI-001 §6.2:**
```
[Create Task Template Modal]
├── Basic Information
├── Task Content Templates
├── Default Task Values
└── Custom Events (Optional)
    ├── [+ Register New Event] button
    ├── Selected Events: [multi-select dropdown]
    │   └── Shows: display_name (task.custom.identifier)
    └── Help text: "Events to emit when tasks are created from this template"
```

#### **20.5.2 Direct Task Creation Interface**

The "New Task" modal/form MUST provide:

1. **Custom Events Section**: Collapsible section for optional custom event selection
2. **Multi-Select Field**: Dropdown showing registered custom events
3. **Event Registration Link**: Access to register new custom events

**UI Flow per UI-001 §6.2:**
```
[Create New Task Modal]
├── Title*
├── Description
├── Status, Priority, Due Date, Assignee
└── Custom Events (Optional, collapsible)
    ├── [+ Register New Event] link
    ├── Selected Events: [multi-select dropdown]
    │   └── Shows: display_name (task.custom.identifier)
    └── Help text: "Events to emit when this task is created"
```

**Behavior Note:**
- Custom events selected during direct creation are **supplementary** to the standard `task.created` event
- Both `task.created` and selected `task.custom.*` events are emitted

#### **20.5.3 Event Registration Modal**

```
[Register Custom Event Modal]
├── Display Name*: [input] "Quarterly Audit Due"
├── Event Identifier*: [input] "audit.quarterly_due"
│   └── Preview: task.custom.audit.quarterly_due
└── Description: [textarea]
```

<!-- end: normative -->

### **20.6 Reflex Integration**

<!-- begin: informative -->

Custom task events can be used as triggers in **REF-001 §5** reflexes:

```python
# Reflex configuration per REF-001 §5.2
{
    "trigger_event": "task.custom.audit.quarterly_due",
    "conditions": {
        "task_type": "quality_audit"
    },
    "actions": [
        {"type": "notify", "channel": "compliance_team"},
        {"type": "create_task", "template": "AUDIT-FOLLOWUP"}
    ]
}
```

This enables tenant-specific automation workflows driven by template instantiation per **SBL-001 §4.2** (Pipeline Architecture).

<!-- end: informative -->

### **20.7 Schema Invariance**

<!-- begin: normative -->
<!-- rule: mandatory -->

Custom task events use a **fixed payload schema** matching the base `task.created` event per **EVT-001 §5** (Event Payload Definitions):

<!-- table: custom-event-payload | standards: TASK-001 §20.7, EVT-001 §5 -->
| Field | Type | Required | Standard | Description |
|-------|------|----------|----------|-------------|
| `task_id` | UUID | ✓ | **DAT-001 §4.1** | Created task ID |
| `correlation_id` | UUID | ✓ | **CTG-001 §4.1** | Task correlation_id |
| `parent_correlation_id` | UUID | | **CTG-001 §4.1** | Template correlation_id |
| `title` | string | ✓ | **TASK-001 §4.1** | Task title |
| `status` | string | ✓ | **TASK-001 §5.1** | Initial status slug |
| `priority` | string | ✓ | **TASK-001 §5.2** | Priority slug |
| `task_type` | string | ✓ | **TASK-001 §5.3** | Task type slug |
| `template_code` | string | | **TASK-001 §20.4** | Source template code |
| `tenant_id` | UUID | ✓ | **SEC-001 §5.2** | Tenant identifier |
| `actor` | string | ✓ | **DAT-001 §9.1** | Creating user |

**Schema Constraints per EVT-001 §5.1:**
- ❌ Users MAY NOT define custom payload schemas
- ❌ Users MAY NOT add additional fields to event payload
- ❌ Users MAY NOT modify the base payload structure

This ensures governance rules per **GOV-001 §4** and reflexes per **REF-001 §5** can reliably process custom events.

<!-- end: normative -->

---

## **21. REVISION HISTORY**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-11-27 | Claude | Initial release |
| 1.1 | 2025-11-27 | Claude | Added Split Architecture (TASK Dyad) and TASK-002 reference |
| 1.2 | 2025-11-29 | Claude | Added Project Management (§17), Task Linking (§18), Task Type Event Binding (§19) |
| 1.3 | 2025-12-08 | Claude | Added `source_module` field to TaskTypeRegistry for module ownership tracking (§5.3) |
| 1.4 | 2025-12-16 | Claude | Added Custom Task Events (§20) for user-defined template events |
| 1.5 | 2025-12-16 | Claude | Extended §20.5 to include direct task creation custom events (not just templates) |
