# FORM-003: Form-Event Integration Standard

**Version:** 1.0.0
**Status:** ACTIVE
**Standard Category:** Forms
**Created:** 2024-12-12
**Last Updated:** 2024-12-12

## 1. Purpose

This standard defines the integration between form submissions and the event system, enabling:
- Assignment of events to form submissions
- Schema-based filtering of compatible events
- Event triggering from form submissions
- Correlation tracking between forms and events

## 2. Scope

This standard applies to:
- Form instance event assignment workflows
- Event schema compatibility matching
- Form-to-event correlation tracking
- API endpoints for event assignment

## 3. Normative References

| Standard | Title | Relevance |
|----------|-------|-----------|
| EVT-001 | Event Naming and Taxonomy | Event name format (domain.entity.action) |
| EVT-002 | Event Payload Specification | Event payload schemas |
| FORM-001 | Form Schema Specification | Form schema definition |
| FORM-002 | Form System Events | Form-related events |
| CTG-001 | Correlation Tracking | Correlation ID propagation |
| FORM-INV-001 | Cross-Module Linking | Correlation-based linking |
| SEC-001 | Security Standard | Permission and tenant isolation |

## 4. Terms and Definitions

### 4.1 Event Assignment
The process of linking a form submission to a specific event type that will be triggered with form data as payload.

### 4.2 Schema Compatibility
The degree to which a form schema's fields overlap with an event schema's expected payload fields.

### 4.3 Compatibility Score
A numeric value (0.0 to 1.0) representing the ratio of overlapping fields between form and event schemas.

### 4.4 Event Assignment Status
The lifecycle state of an event assignment: `none`, `pending`, `assigned`, `triggered`, `failed`.

## 5. Event Assignment Model

### 5.1 FormInstance Event Fields

The following fields are added to FormInstance per this standard:

| Field | Type | Description |
|-------|------|-------------|
| `assigned_event_correlation_id` | UUID | Correlation ID for the assigned event chain |
| `assigned_event_name` | String(255) | Canonical event name (EVT-001 format) |
| `event_assignment_status` | Enum | Current assignment status |
| `event_schema_id` | UUID | Reference to EventSchema used for validation |
| `event_assigned_at` | DateTime | When the event was assigned |
| `event_assigned_by` | String(255) | User who performed the assignment |

### 5.2 FormSchemaVersion Event Fields

The following fields are added to FormSchemaVersion per this standard:

| Field | Type | Description |
|-------|------|-------------|
| `compatible_event_schemas` | JSON Array | List of compatible event schema names |
| `default_event_name` | String(255) | Default event to trigger on submission |
| `auto_trigger_event` | Boolean | Whether to auto-trigger default event |

## 6. Schema Compatibility Matching

### 6.1 Matching Algorithm

Schema compatibility is determined by:

1. **Explicit Configuration**: Events listed in `compatible_event_schemas` are always compatible
2. **Field Overlap**: Events with 30%+ field name overlap are considered compatible
3. **Required Field Coverage**: Events whose required fields are subset of form fields

### 6.2 Compatibility Score Calculation

```python
compatibility_score = len(common_fields) / max(len(form_properties), 1)
```

Events with `compatibility_score >= 0.30` are considered compatible.

### 6.3 Matching Priority

1. Explicitly configured compatible events (`source: configured`)
2. EventSchema matches (`source: schema_match`)
3. EventSchemaRegistry matches (`source: registry_match`)

## 7. Event Assignment Workflow

### 7.1 Assignment Flow

```
[Form Submitted] → [Get Compatible Events] → [User Selects Event]
       ↓                    ↓                        ↓
  status: none      Display filtered list      status: assigned
                                                     ↓
                                              [Trigger Event]
                                                     ↓
                                              status: triggered
```

### 7.2 Assignment Status Transitions

| From | To | Trigger |
|------|-----|---------|
| `none` | `assigned` | User assigns event |
| `assigned` | `triggered` | Event successfully emitted |
| `assigned` | `failed` | Event emission failed |
| `triggered` | - | Terminal state |
| `failed` | `assigned` | Reassignment |

### 7.3 Auto-Trigger Behavior

When `FormSchemaVersion.auto_trigger_event = True` and `default_event_name` is set:
1. On form submission, event is automatically assigned
2. Event is immediately triggered with form data
3. No user intervention required

## 8. API Endpoints

### 8.1 Get Compatible Events

```http
GET /api/forms/instance/<instance_id>/compatible-events/
```

Response:
```json
{
  "success": true,
  "instance_id": "uuid",
  "form_schema": "schema_name",
  "compatible_events": [
    {
      "event_name": "domain.entity.action",
      "schema_id": "uuid",
      "version": "1.0.0",
      "description": "...",
      "source": "schema_match",
      "compatibility_score": 0.85,
      "common_fields": ["field1", "field2"]
    }
  ]
}
```

### 8.2 Assign Event

```http
POST /api/forms/instance/<instance_id>/assign-event/
Content-Type: application/json

{
  "event_name": "domain.entity.action",
  "event_schema_id": "uuid"  // optional
}
```

### 8.3 Trigger Event

```http
POST /api/forms/instance/<instance_id>/trigger-event/
```

### 8.4 Get Event Status

```http
GET /api/forms/instance/<instance_id>/event-status/
```

## 9. Event Payload Format

When an assigned event is triggered, the payload follows this structure:

```json
{
  "form_instance_id": "uuid",
  "form_schema_name": "string",
  "form_schema_slug": "string",
  "form_schema_version": 1,
  "form_data": { /* submitted form data */ },
  "submitted_by": "username",
  "submitted_at": "2024-01-01T00:00:00Z"
}
```

## 10. Correlation Tracking

### 10.1 Correlation Chain

```
FormInstance.correlation_id
       ↓
FormInstance.assigned_event_correlation_id (new chain for event)
       ↓
Event.correlation_id (emitted with this ID)
```

### 10.2 FORM-INV-001 Compliance

Per FORM-INV-001, event assignment uses correlation_id linking:
- No direct foreign keys to event tables
- Events looked up via correlation_id
- Supports cross-module boundaries

## 11. Security

### 11.1 Permission Requirements

| Action | Required Permission |
|--------|---------------------|
| Get compatible events | Form submitter OR staff |
| Assign event | Form submitter OR staff |
| Trigger event | Form submitter OR staff |
| Get event status | Form submitter OR staff |

### 11.2 Tenant Isolation

Per SEC-001 §5.2:
- Events filtered by tenant_id
- Global events (tenant_id=null) included in compatibility search
- Cross-tenant event assignment prohibited

## 12. Compliance Mapping

| Requirement | ISO 9001:2015 | ISO 27001 | SOC 2 |
|-------------|---------------|-----------|-------|
| Event assignment audit trail | §7.5.3 | A.12.4.1 | CC7.2 |
| Schema validation | §8.5.1 | A.14.2.5 | CC8.1 |
| Access control | §7.5.3.2 | A.9.4.1 | CC6.1 |
| Correlation tracking | §7.5.2 | A.12.4.3 | CC7.3 |

## 13. Implementation Notes

### 13.1 Database Indexes

The following indexes are recommended:
- `assigned_event_name` (for filtering)
- `event_assignment_status` (for workflow queries)
- `event_schema_id` (for schema lookups)
- `assigned_event_correlation_id` (for correlation chains)

### 13.2 Migration Path

1. Add new fields to FormInstance and FormSchemaVersion
2. Create API endpoints
3. Update UI to show event selector dropdown
4. Configure compatible_event_schemas for existing form schemas

## 14. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2024-12-12 | System | Initial version |
