# ECONF-001: Event Configuration Standard

| Field             | Value                                              |
|-------------------|----------------------------------------------------|
| **Standard ID**   | ECONF-001                                          |
| **Title**         | Event Configuration Standard                       |
| **Version**       | 1.0.0                                              |
| **Status**        | Draft                                              |
| **Category**      | Configuration                                      |
| **Author**        | Synara Standards Committee                         |
| **Created**       | 2025-11-29                                         |
| **Last Updated**  | 2025-11-29                                         |
| **Depends On**    | DOC-001, XRF-001, EVT-001, EVT-002, SCG-001        |

---

## Section 1: Scope and Purpose

### 1.1 Overview

ECONF-001 defines the **centralized event configuration** for all Synara Cortex events. This standard consolidates event definitions from implementation standards (-002 series) into a single authoritative source for SCG (Synara Code Generator) compilation.

### 1.2 Purpose

| Objective | Description |
|-----------|-------------|
| **Consolidation** | Single source of truth for all event definitions |
| **SCG Integration** | Machine-readable format for code generation |
| **DOC Compliance** | Consistent documentation per DOC-001 |
| **XRF Compliance** | Cross-reference linkage per XRF-001 |
| **Audit Trail** | Complete event taxonomy for compliance |

### 1.3 Scope

This standard covers:
- Event namespace definitions
- Event name patterns and taxonomy
- Payload schema specifications
- Priority and routing configurations
- SCG folder structure for event compilation

### 1.4 Out of Scope

- Event handler implementation (see EVT-002)
- Event bus infrastructure (see EVT-001)
- Reflex bindings (see REF-002)

---

## Section 2: Normative References

| Standard | Title | Relevance |
|----------|-------|-----------|
| DOC-001 | Documentation Standard | Structure and formatting |
| XRF-001 | Cross-Reference Standard | Linkage patterns |
| EVT-001 | Event Taxonomy Standard | Event naming conventions |
| EVT-002 | Event Implementation | Handler patterns |
| SCG-001 | Code Generator Standard | Compilation targets |
| DAT-001 | Data Types Standard | Payload field types |
| FMT-001 | Formatting Standard | Naming conventions |
| AUD-001 | Audit Standard | Audit requirements |
| SEC-001 | Security Architecture | Tenant isolation |
| TEL-001 | Telemetry Standard | MELT framework, energy units |
| TEL-002 | Telemetry Implementation | Model and signal implementations |
| GOV-001 | Governance Patterns | Governance rules, approval workflow events |
| GOV-002 | Governance Implementation | Judgment and escalation events |
| POL-001 | Cognitive Policy Framework | Policy decision events |
| POL-002 | Compliance & Redaction | Classification events |
| COG-001 | Cognition Module Standard | Session, graph, reasoning events |
| COG-002 | Cognition Engine Standard | Engine lifecycle, orchestration events |
| SCH-001 | Cognitive Scheduler Standard | Task lifecycle, worker, queue events |
| SCH-002 | Scheduler Advanced Operations | Circuit breaker, DLQ, quota events |
| SCH-003 | Scheduler Intelligence | Priority, governance, DAG, ML events |

---

## Section 3: Event Architecture

### 3.1 Namespace Structure

Events follow a hierarchical namespace pattern per EVT-001:

```
{namespace}.{entity}.{action}
```

| Component | Description | Example |
|-----------|-------------|---------|
| namespace | Module/domain identifier | `security`, `forms`, `binder` |
| entity | Target entity type | `user`, `document`, `instance` |
| action | Operation performed | `created`, `updated`, `approved` |

### 3.2 Event Priority Levels

```yaml
# standards/events/_base/priority.yaml
priority_levels:
  CRITICAL:
    value: 1
    description: "Immediate processing required"
    retention_days: 365
    audit_required: true
  HIGH:
    value: 2
    description: "Priority processing"
    retention_days: 180
    audit_required: true
  ELEVATED:
    value: 3
    description: "Above normal priority"
    retention_days: 90
    audit_required: true
  NORMAL:
    value: 4
    description: "Standard processing"
    retention_days: 90
    audit_required: false
  LOW:
    value: 5
    description: "Background processing"
    retention_days: 30
    audit_required: false
  BACKGROUND:
    value: 6
    description: "Best-effort processing"
    retention_days: 7
    audit_required: false
```

### 3.3 Base Event Schema

```yaml
# standards/events/_base/event_schema.yaml
base_event:
  required_fields:
    event_name:
      type: str
      pattern: "^[a-z]+\\.[a-z_]+\\.[a-z_]+$"
      description: "Fully qualified event name"
    correlation_id:
      type: UUID
      description: "Request correlation identifier"
    timestamp:
      type: DateTimeField
      auto_now_add: true
      description: "Event emission timestamp"
    tenant_id:
      type: UUID
      nullable: true
      description: "Tenant isolation per SEC-001"

  optional_fields:
    parent_correlation_id:
      type: UUID
      nullable: true
      description: "Parent event for causal chains"
    actor_id:
      type: UUID
      nullable: true
      description: "User or system that triggered event"
    actor_type:
      type: str
      choices: [user, system, reflex, external]
      default: "user"
    source:
      type: str
      max_length: 100
      description: "Emitting module"
    idempotency_key:
      type: str
      max_length: 128
      nullable: true
      unique: true
      description: "Deduplication key"

  metadata_fields:
    priority:
      type: str
      choices: [CRITICAL, HIGH, ELEVATED, NORMAL, LOW, BACKGROUND]
      default: "NORMAL"
    ttl_seconds:
      type: int
      default: 86400
      description: "Time-to-live in seconds"
    requires_audit:
      type: bool
      default: false
    routing_hint:
      type: str
      choices: [broadcast, single, tenant_local, domain_local]
      default: "tenant_local"
    max_retries:
      type: int
      default: 3
      min: 0
      max: 10
    tags:
      type: list[str]
      max_items: 10
      description: "Filtering tags"
```

### 3.4 Event Registration Schema

```yaml
# standards/events/_base/registration.yaml
event_registration:
  name: EventRegistration
  module: syn.events
  table: events_eventregistration

  fields:
    namespace:
      type: CharField
      max_length: 100
      db_index: true
    event_name:
      type: CharField
      max_length: 200
      db_index: true
    description:
      type: TextField
      blank: true
    payload_schema:
      type: JSONField
      default: dict
      description: "JSON Schema for validation"
    schema_version:
      type: CharField
      max_length: 20
      default: "1.0"
    status:
      type: CharField
      max_length: 20
      choices: [draft, experimental, stable, deprecated]
      default: "stable"
    category:
      type: CharField
      max_length: 50
      choices: [security, identity, tenant, system, domain, custom]
    default_priority:
      type: CharField
      max_length: 20
      default: "NORMAL"
    default_ttl_seconds:
      type: IntegerField
      default: 86400
    requires_audit:
      type: BooleanField
      default: false
    handler_path:
      type: CharField
      max_length: 255
      blank: true
    retry_policy:
      type: JSONField
      default: dict
    is_active:
      type: BooleanField
      default: true
    is_internal:
      type: BooleanField
      default: false
```

### 3.5 SCG Event Folder Structure

```
standards/events/
├── _base/
│   ├── priority.yaml
│   ├── event_schema.yaml
│   └── registration.yaml
├── security/
│   ├── auth.yaml
│   ├── session.yaml
│   ├── access.yaml
│   ├── token.yaml
│   └── threat.yaml
├── identity/
│   ├── user.yaml
│   ├── role.yaml
│   ├── permission.yaml
│   └── api_key.yaml
├── tenant/
│   ├── lifecycle.yaml
│   ├── quota.yaml
│   ├── feature.yaml
│   └── domain.yaml
├── forms/
│   ├── schema.yaml
│   ├── instance.yaml
│   ├── draft.yaml
│   └── reflex.yaml
├── binder/
│   ├── document.yaml
│   ├── signature.yaml
│   ├── training.yaml
│   ├── integrity.yaml
│   └── review.yaml
├── task/
│   └── lifecycle.yaml
├── audit/
│   └── entry.yaml
├── risk/
│   ├── lifecycle.yaml
│   └── governance.yaml
└── governance/
    ├── rule.yaml
    └── escalation.yaml
```

### 3.6 Taxonomy Scope and Extensibility

<!-- begin: normative -->

> **Distinction (SYS-100 §8.7):** Event configuration taxonomies are **system infrastructure**, not user-facing domain concepts. The polymorphic taxonomy principle applies to domain entities, not event definitions.

**System-Level Constants (Fixed):**

| Taxonomy | Purpose | Customizable? |
|----------|---------|---------------|
| Priority Levels | Event processing order | No - infrastructure |
| Event Namespaces | Module organization | No - infrastructure |
| Event Categories | Routing and handling | No - infrastructure |

**User-Defined Extensions:**

Users extend the event taxonomy by registering **domain-specific events** via the catalog:

```yaml
# config/events/custom/crm.yaml
namespace: crm
category: domain
events:
  - name: crm.lead.qualified
    description: "Lead passed qualification criteria"
    priority: NORMAL
    payload:
      lead_id: {type: UUID, required: true}
      score: {type: int, required: true}
```

**Domain Taxonomy Reference:**

For user-customizable taxonomies within event payloads (e.g., lead status, customer tier), see:
- **SYS-100 §8.7** - Polymorphic Taxonomy Principle
- **MOD-001 §4** - Registry Pattern

> **Example:** A `crm.lead.status_changed` event payload references `StatusRegistry` for the `new_status` field, allowing users to define their own lead statuses without modifying event definitions.

<!-- end: normative -->

### 3.7 Reflex Arc Integration

<!-- begin: normative -->

Per REF-002 §3.3, events serve as the **sensory input** and **output signals** of reflex arcs. ECONF-001 events participate in reflex arcs as:

#### 3.7.1 Event Roles in Reflex Arcs

| Role | Description | Example |
|------|-------------|---------|
| **Trigger Event** | Initiates reflex execution | `sched.task.failed` → `TaskFailedRetryReflex` |
| **Emitted Event** | Output from reflex execution | `sched.task.enqueued` ← reflex output |
| **Cascade Event** | Triggers downstream reflex arc | `sched.task.enqueued` → `GovernancePreflightReflex` |

#### 3.7.2 Arc Binding Requirements

Events defined in ECONF-001 MUST:

1. **Support Reflex Triggers**: Events with `trigger_event` binding in RCONF-001 are arc entry points
2. **Propagate Context**: All events carry `correlation_id`, `tenant_id`, `timestamp` for arc tracing
3. **Enable Cascades**: `emit_event` outputs from reflexes/primitives reference ECONF-001 events

#### 3.7.3 Interoperability Matrix

```yaml
# ECONF-001 events referenced by reflex arcs
arc_trigger_events:
  security: [security.auth.failed, security.threat.detected, security.privilege.changed]
  scheduler: [sched.task.failed, sched.task.completed, sched.quota.exceeded, sched.dag.node_completed]
  cognition: [analysis.rca.requested, cognition.session.started, cognition.node.added]
  risk: [risk.scores.changed, risk.rpn.recalculated, risk.level.changed]

arc_emitted_events:
  scheduler: [sched.task.enqueued, sched.circuit.opened, sched.dlq.entry_added]
  cognition: [cognition.session.started, cognition.graph.initialized, cognition.root_cause.identified]
  risk: [risk.rpn.recalculated, risk.level.changed, task.created]
```

**Reference:** REF-002 §3.3 for concept, RCONF-001 §3.8 for implementation.

<!-- end: normative -->

---

## Section 4: Security Events (security.*)

### 4.1 Authentication Events

```yaml
# standards/events/security/auth.yaml
namespace: security
category: security

events:
  - name: security.auth.login_attempted
    description: "Authentication attempt initiated"
    priority: HIGH
    requires_audit: true
    payload:
      username: {type: str, required: true}
      auth_method: {type: str, choices: [password, sso, oauth, mfa]}
      client_ip: {type: str, format: ip}
      user_agent: {type: str}
      device_fingerprint: {type: str, nullable: true}

  - name: security.auth.login_succeeded
    description: "Successful authentication"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      username: {type: str, required: true}
      auth_method: {type: str}
      session_id: {type: str}
      client_ip: {type: str, format: ip}
      mfa_used: {type: bool, default: false}

  - name: security.auth.login_failed
    description: "Failed authentication attempt"
    priority: HIGH
    requires_audit: true
    payload:
      username: {type: str, required: true}
      auth_method: {type: str}
      failure_reason: {type: str, choices: [invalid_credentials, account_locked, mfa_failed, expired]}
      client_ip: {type: str, format: ip}
      attempt_count: {type: int}

  - name: security.auth.logout
    description: "User logout"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      username: {type: str}
      session_id: {type: str}

  - name: security.auth.mfa_challenged
    description: "MFA challenge issued"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      challenge_method: {type: str, choices: [totp, sms, email, push]}

  - name: security.auth.mfa_verified
    description: "MFA verification succeeded"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      method: {type: str}

  - name: security.auth.mfa_failed
    description: "MFA verification failed"
    priority: CRITICAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      attempt_count: {type: int}
      lockout_triggered: {type: bool, default: false}
```

### 4.2 Session Events

```yaml
# standards/events/security/session.yaml
namespace: security
category: security

events:
  - name: security.session.created
    description: "New session established"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      session_id: {type: str, required: true}
      client_ip: {type: str, format: ip}
      user_agent: {type: str}
      expires_at: {type: datetime}

  - name: security.session.expired
    description: "Session expired naturally"
    priority: LOW
    requires_audit: false
    payload:
      session_id: {type: str, required: true}
      user_id: {type: UUID}

  - name: security.session.revoked
    description: "Session explicitly revoked"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: str, required: true}
      user_id: {type: UUID}
      reason: {type: str, choices: [logout, admin_action, security_concern, password_change]}
      revoked_by: {type: UUID, nullable: true}
```

### 4.3 Access Control Events

```yaml
# standards/events/security/access.yaml
namespace: security
category: security

events:
  - name: security.access.granted
    description: "Access permission granted"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      resource_type: {type: str, required: true}
      resource_id: {type: str, required: true}
      action: {type: str, choices: [create, read, update, delete, execute]}
      granted_via: {type: str, choices: [role, permission, admin_override]}

  - name: security.access.denied
    description: "Access permission denied"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      resource_type: {type: str, required: true}
      resource_id: {type: str, required: true}
      action: {type: str}
      denial_reason: {type: str, choices: [no_permission, role_mismatch, resource_locked, policy_violation]}

  - name: security.access.elevated
    description: "Privilege escalation occurred"
    priority: CRITICAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      previous_role: {type: str}
      new_role: {type: str}
      elevated_by: {type: UUID}
      justification: {type: str}
```

### 4.4 Token Events

```yaml
# standards/events/security/token.yaml
namespace: security
category: security

events:
  - name: security.token.issued
    description: "API/JWT token issued"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      token_id: {type: str, required: true}
      token_type: {type: str, choices: [access, refresh, api_key]}
      scopes: {type: list[str]}
      expires_at: {type: datetime}

  - name: security.token.refreshed
    description: "Token refreshed"
    priority: LOW
    requires_audit: false
    payload:
      user_id: {type: UUID, required: true}
      token_id: {type: str}
      new_expires_at: {type: datetime}

  - name: security.token.revoked
    description: "Token explicitly revoked"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      token_id: {type: str, required: true}
      revoked_by: {type: UUID}
      reason: {type: str}
```

### 4.5 Threat Events

```yaml
# standards/events/security/threat.yaml
namespace: security
category: security

events:
  - name: security.threat.detected
    description: "Threat pattern detected"
    priority: CRITICAL
    requires_audit: true
    payload:
      threat_type: {type: str, choices: [brute_force, injection, xss, csrf, rate_limit, anomaly]}
      severity: {type: str, choices: [low, medium, high, critical]}
      source_ip: {type: str, format: ip}
      indicators: {type: list[str]}
      recommended_action: {type: str}
      detection_method: {type: str}

  - name: security.threat.blocked
    description: "Threat blocked by controls"
    priority: CRITICAL
    requires_audit: true
    payload:
      threat_type: {type: str, required: true}
      source_ip: {type: str, format: ip}
      action_taken: {type: str, choices: [blocked, quarantined, rate_limited, banned]}
      block_duration_seconds: {type: int, nullable: true}

  - name: security.policy.violated
    description: "Security policy violation detected"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, nullable: true}
      policy_id: {type: str, required: true}
      policy_name: {type: str}
      violation_type: {type: str}
      severity: {type: str, choices: [low, medium, high, critical]}
      context: {type: dict}
```

---

## Section 5: Identity and Tenant Events

### 5.1 User Identity Events

```yaml
# standards/events/identity/user.yaml
namespace: identity
category: identity

events:
  - name: identity.user.created
    description: "New user account created"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      email: {type: str, format: email, required: true}
      username: {type: str}
      created_by: {type: UUID, nullable: true}
      org_domain_id: {type: UUID, nullable: true}
      source: {type: str, choices: [registration, admin, sso, import]}

  - name: identity.user.updated
    description: "User profile updated"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      updated_by: {type: UUID}
      changed_fields: {type: list[str]}

  - name: identity.user.deleted
    description: "User account deleted"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      username: {type: str}
      deleted_by: {type: UUID}
      deletion_type: {type: str, choices: [soft, hard]}
      reason: {type: str}

  - name: identity.user.activated
    description: "User account activated"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      activated_by: {type: UUID, nullable: true}
      activation_method: {type: str, choices: [email, admin, auto]}

  - name: identity.user.deactivated
    description: "User account deactivated"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      deactivated_by: {type: UUID}
      reason: {type: str}

  - name: identity.user.locked
    description: "User account locked"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      reason: {type: str, choices: [failed_login, admin_action, security, policy]}
      lock_duration_seconds: {type: int, nullable: true}

  - name: identity.user.unlocked
    description: "User account unlocked"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      unlocked_by: {type: UUID}

  - name: identity.user.password_changed
    description: "User password changed"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      changed_by: {type: UUID}
      change_type: {type: str, choices: [user_initiated, admin_reset, forced]}

  - name: identity.user.password_reset_requested
    description: "Password reset initiated"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      email: {type: str, format: email}
      expires_at: {type: datetime}

  - name: identity.user.email_verified
    description: "Email verification completed"
    priority: NORMAL
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      email: {type: str, format: email}
```

### 5.2 Role and Permission Events

```yaml
# standards/events/identity/role.yaml
namespace: identity
category: identity

events:
  - name: identity.role.assigned
    description: "Role assigned to user"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      role_id: {type: UUID, required: true}
      role_name: {type: str}
      assigned_by: {type: UUID}
      scope: {type: str, choices: [global, tenant, domain]}
      expires_at: {type: datetime, nullable: true}

  - name: identity.role.revoked
    description: "Role revoked from user"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      role_id: {type: UUID, required: true}
      role_name: {type: str}
      revoked_by: {type: UUID}
      reason: {type: str}

  - name: identity.permission.granted
    description: "Direct permission granted"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      permission_id: {type: str, required: true}
      resource_type: {type: str}
      resource_id: {type: str, nullable: true}
      granted_by: {type: UUID}

  - name: identity.permission.revoked
    description: "Direct permission revoked"
    priority: HIGH
    requires_audit: true
    payload:
      user_id: {type: UUID, required: true}
      permission_id: {type: str, required: true}
      revoked_by: {type: UUID}
```

### 5.3 API Key Events

```yaml
# standards/events/identity/api_key.yaml
namespace: identity
category: identity

events:
  - name: identity.api_key.created
    description: "API key generated"
    priority: HIGH
    requires_audit: true
    payload:
      key_id: {type: str, required: true}
      user_id: {type: UUID, required: true}
      name: {type: str}
      created_by: {type: UUID}
      scopes: {type: list[str]}
      expires_at: {type: datetime, nullable: true}

  - name: identity.api_key.revoked
    description: "API key revoked"
    priority: HIGH
    requires_audit: true
    payload:
      key_id: {type: str, required: true}
      user_id: {type: UUID, required: true}
      revoked_by: {type: UUID}
      reason: {type: str}
```

### 5.4 Tenant Lifecycle Events

```yaml
# standards/events/tenant/lifecycle.yaml
namespace: tenant
category: tenant

events:
  - name: tenant.created
    description: "New tenant provisioned"
    priority: HIGH
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      name: {type: str, required: true}
      slug: {type: str}
      created_by: {type: UUID}
      plan: {type: str, choices: [free, starter, professional, enterprise]}
      root_domain_id: {type: UUID}

  - name: tenant.updated
    description: "Tenant configuration updated"
    priority: NORMAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      updated_by: {type: UUID}
      changed_fields: {type: list[str]}

  - name: tenant.activated
    description: "Tenant activated"
    priority: HIGH
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      activated_by: {type: UUID}

  - name: tenant.suspended
    description: "Tenant suspended"
    priority: CRITICAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      suspended_by: {type: UUID}
      reason: {type: str}
      reactivation_allowed: {type: bool, default: true}

  - name: tenant.terminated
    description: "Tenant terminated"
    priority: CRITICAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      terminated_by: {type: UUID}
      reason: {type: str}
      data_retention_days: {type: int}
      backup_location: {type: str, nullable: true}
```

### 5.5 Tenant Quota Events

```yaml
# standards/events/tenant/quota.yaml
namespace: tenant
category: tenant

events:
  - name: tenant.quota.updated
    description: "Quota limits changed"
    priority: NORMAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      quota_type: {type: str, choices: [users, storage, api_calls, forms, documents]}
      previous_limit: {type: int}
      new_limit: {type: int}
      updated_by: {type: UUID}

  - name: tenant.quota.exceeded
    description: "Quota limit exceeded"
    priority: HIGH
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      quota_type: {type: str}
      current_value: {type: int}
      limit_value: {type: int}
      percentage: {type: float}
      action_taken: {type: str, choices: [warning, throttle, block]}
```

### 5.6 Tenant Feature Events

```yaml
# standards/events/tenant/feature.yaml
namespace: tenant
category: tenant

events:
  - name: tenant.feature.enabled
    description: "Feature flag enabled for tenant"
    priority: NORMAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      feature_name: {type: str, required: true}
      enabled_by: {type: UUID}
      expires_at: {type: datetime, nullable: true}

  - name: tenant.feature.disabled
    description: "Feature flag disabled for tenant"
    priority: NORMAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      feature_name: {type: str, required: true}
      disabled_by: {type: UUID}
      reason: {type: str}
```

### 5.7 Tenant Domain Events

```yaml
# standards/events/tenant/domain.yaml
namespace: tenant
category: tenant

events:
  - name: tenant.domain.added
    description: "Organization domain added"
    priority: NORMAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      domain_id: {type: UUID, required: true}
      domain_name: {type: str}
      parent_domain_id: {type: UUID, nullable: true}
      created_by: {type: UUID}

  - name: tenant.domain.removed
    description: "Organization domain removed"
    priority: HIGH
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      domain_id: {type: UUID, required: true}
      domain_name: {type: str}
      removed_by: {type: UUID}
      cascade_delete: {type: bool, default: false}

  - name: tenant.billing.updated
    description: "Tenant billing configuration changed"
    priority: NORMAL
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      updated_by: {type: UUID}
      previous_plan: {type: str, nullable: true}
      new_plan: {type: str, nullable: true}
```

---

## Section 6: Forms Events (forms.*)

### 6.1 Form Schema Events

```yaml
# standards/events/forms/schema.yaml
namespace: forms
category: domain

events:
  - name: forms.schema.created
    description: "Form schema created"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.forms.events
    payload:
      schema_id: {type: int, required: true}
      schema_slug: {type: str, required: true}
      schema_name: {type: str}
      version: {type: int, default: 1}
      actor_id: {type: UUID}

  - name: forms.schema.updated
    description: "Form schema updated"
    priority: NORMAL
    requires_audit: true
    payload:
      schema_id: {type: int, required: true}
      schema_slug: {type: str}
      schema_name: {type: str}
      version: {type: int}
      changes: {type: list[str]}
      actor_id: {type: UUID}

  - name: forms.schema.published
    description: "Form schema published for use"
    priority: NORMAL
    requires_audit: true
    payload:
      schema_id: {type: int, required: true}
      schema_slug: {type: str}
      schema_name: {type: str}
      published_by: {type: UUID}

  - name: forms.schema.unpublished
    description: "Form schema unpublished"
    priority: NORMAL
    requires_audit: true
    payload:
      schema_id: {type: int, required: true}
      schema_slug: {type: str}
      unpublished_by: {type: UUID}
      reason: {type: str}

  - name: forms.schema.deleted
    description: "Form schema deleted"
    priority: HIGH
    requires_audit: true
    payload:
      schema_id: {type: int, required: true}
      schema_slug: {type: str}
      schema_name: {type: str}
      deleted_by: {type: UUID}
```

### 6.2 Form Instance Events

```yaml
# standards/events/forms/instance.yaml
namespace: forms
category: domain

events:
  - name: forms.instance.created
    description: "Form instance created (draft state)"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int, required: true}
      schema_slug: {type: str}
      submitted_by_id: {type: UUID}

  - name: forms.instance.updated
    description: "Form instance data updated"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      status: {type: str}
      data: {type: dict}
      updated_by: {type: UUID}

  - name: forms.instance.submitted
    description: "Form instance submitted for approval"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      schema_slug: {type: str}
      data: {type: dict}
      is_valid: {type: bool}
      submitted_by_id: {type: UUID}
      submitted_at: {type: datetime}

  - name: forms.instance.approved
    description: "Form instance approved and archived"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      binder_document_id: {type: int, nullable: true}
      approver_id: {type: UUID}
      approved_at: {type: datetime}

  - name: forms.instance.rejected
    description: "Form instance rejected"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      reason: {type: str, required: true}
      reviewer_id: {type: UUID}
      rejected_at: {type: datetime}

  - name: forms.instance.validation_failed
    description: "Form validation failed"
    priority: NORMAL
    requires_audit: false
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      validation_errors: {type: list[dict]}
```

### 6.3 Form Draft Events

```yaml
# standards/events/forms/draft.yaml
namespace: forms
category: domain

events:
  - name: forms.draft.saved
    description: "Form draft autosaved"
    priority: LOW
    requires_audit: false
    payload:
      draft_id: {type: int, required: true}
      schema_id: {type: int}
      draft_key: {type: str}
      user_id: {type: UUID}
      data_size_bytes: {type: int}

  - name: forms.draft.converted
    description: "Form draft converted to instance"
    priority: NORMAL
    requires_audit: true
    payload:
      draft_id: {type: int, required: true}
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      converted_by: {type: UUID}

  - name: forms.draft.deleted
    description: "Form draft deleted"
    priority: LOW
    requires_audit: false
    payload:
      draft_id: {type: int, required: true}
      schema_id: {type: int}
      draft_key: {type: str}
      deleted_by: {type: UUID, nullable: true}
      deletion_reason: {type: str, choices: [user_action, expiration, conversion]}
```

### 6.4 Form Reflex Events

```yaml
# standards/events/forms/reflex.yaml
namespace: forms
category: domain

events:
  - name: forms.reflex.triggered
    description: "Form reflex triggered by submission"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      schema_id: {type: int}
      reflex_name: {type: str, required: true}
      trigger_conditions: {type: dict}

  - name: forms.reflex.completed
    description: "Form reflex completed execution"
    priority: NORMAL
    requires_audit: true
    payload:
      instance_id: {type: int, required: true}
      reflex_name: {type: str, required: true}
      result: {type: str, choices: [success, failure, skipped]}
      execution_ms: {type: int}
      output: {type: dict, nullable: true}
```

### 6.5 Form Template Events

```yaml
# standards/events/forms/template.yaml
namespace: forms
category: domain

events:
  - name: forms.template.created
    description: "Form template created"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.forms.events
    payload:
      template_id: {type: int, required: true}
      template_code: {type: str, required: true}
      template_name: {type: str}
      form_type_id: {type: int, required: true}
      schema_id: {type: int, required: true}
      created_by: {type: UUID}

  - name: forms.template.updated
    description: "Form template updated"
    priority: NORMAL
    requires_audit: true
    payload:
      template_id: {type: int, required: true}
      template_code: {type: str}
      changes: {type: list[str]}
      updated_by: {type: UUID}

  - name: forms.template.published
    description: "Form template published for use"
    priority: NORMAL
    requires_audit: true
    payload:
      template_id: {type: int, required: true}
      template_code: {type: str}
      published_by: {type: UUID}
      published_at: {type: datetime}

  - name: forms.template.schema_upgraded
    description: "Template schema version upgraded"
    priority: NORMAL
    requires_audit: true
    payload:
      template_id: {type: int, required: true}
      old_schema_version: {type: int}
      new_schema_version: {type: int}
      migration_strategy: {type: str, choices: [preserve, migrate, reject]}
      upgraded_by: {type: UUID}

  - name: forms.template.deprecated
    description: "Form template deprecated"
    priority: NORMAL
    requires_audit: true
    payload:
      template_id: {type: int, required: true}
      template_code: {type: str}
      reason: {type: str}
      deprecated_by: {type: UUID}
```

### 6.6 Form Assignment Events

```yaml
# standards/events/forms/assignment.yaml
namespace: forms
category: domain

events:
  - name: forms.assignment.created
    description: "Form assigned to user"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.forms.events
    payload:
      assignment_id: {type: int, required: true}
      template_id: {type: int, required: true}
      assigned_to_id: {type: UUID, required: true}
      assigned_by_id: {type: UUID}
      due_date: {type: datetime, nullable: true}
      priority: {type: str, choices: [low, normal, high, urgent]}
      schedule_id: {type: int, nullable: true}

  - name: forms.assignment.accepted
    description: "User accepted assignment"
    priority: NORMAL
    requires_audit: true
    payload:
      assignment_id: {type: int, required: true}
      accepted_at: {type: datetime}
      accepted_by: {type: UUID}

  - name: forms.assignment.started
    description: "User started working on form"
    priority: NORMAL
    requires_audit: true
    payload:
      assignment_id: {type: int, required: true}
      started_at: {type: datetime}
      form_instance_id: {type: int}

  - name: forms.assignment.completed
    description: "User completed assignment"
    priority: NORMAL
    requires_audit: true
    payload:
      assignment_id: {type: int, required: true}
      completed_at: {type: datetime}
      form_instance_id: {type: int}
      was_overdue: {type: bool}
      completion_notes: {type: str, nullable: true}

  - name: forms.assignment.overdue
    description: "Assignment past due date"
    priority: HIGH
    requires_audit: true
    reflex_trigger: scheduled
    payload:
      assignment_id: {type: int, required: true}
      assigned_to_id: {type: UUID}
      due_date: {type: datetime}
      days_overdue: {type: int}

  - name: forms.assignment.escalated
    description: "Overdue assignment escalated"
    priority: HIGH
    requires_audit: true
    payload:
      assignment_id: {type: int, required: true}
      assigned_to_id: {type: UUID}
      escalated_to_id: {type: UUID}
      escalated_at: {type: datetime}
      escalation_reason: {type: str}

  - name: forms.assignment.cancelled
    description: "Assignment cancelled"
    priority: NORMAL
    requires_audit: true
    payload:
      assignment_id: {type: int, required: true}
      cancelled_by: {type: UUID}
      cancellation_reason: {type: str}

  - name: forms.assignment.reminder
    description: "Due date reminder sent"
    priority: NORMAL
    requires_audit: false
    reflex_trigger: scheduled
    payload:
      assignment_id: {type: int, required: true}
      assigned_to_id: {type: UUID}
      due_date: {type: datetime}
      days_until_due: {type: int}
```

### 6.7 Form Schedule Events

```yaml
# standards/events/forms/schedule.yaml
namespace: forms
category: domain

events:
  - name: forms.schedule.created
    description: "Form schedule created"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.forms.events
    payload:
      schedule_id: {type: int, required: true}
      schedule_code: {type: str, required: true}
      template_id: {type: int, required: true}
      schedule_type: {type: str, choices: [daily, weekly, monthly, quarterly, annual, cron]}
      start_date: {type: date}
      created_by: {type: UUID}

  - name: forms.schedule.updated
    description: "Schedule configuration updated"
    priority: NORMAL
    requires_audit: true
    payload:
      schedule_id: {type: int, required: true}
      schedule_code: {type: str}
      changes: {type: list[str]}
      updated_by: {type: UUID}

  - name: forms.schedule.executed
    description: "Schedule triggered assignments"
    priority: NORMAL
    requires_audit: true
    reflex_trigger: scheduled
    payload:
      schedule_id: {type: int, required: true}
      schedule_code: {type: str}
      assignment_count: {type: int}
      assignment_ids: {type: list[int]}
      next_run_at: {type: datetime}

  - name: forms.schedule.paused
    description: "Schedule paused"
    priority: NORMAL
    requires_audit: true
    payload:
      schedule_id: {type: int, required: true}
      schedule_code: {type: str}
      paused_by: {type: UUID}
      pause_reason: {type: str, nullable: true}

  - name: forms.schedule.resumed
    description: "Schedule resumed"
    priority: NORMAL
    requires_audit: true
    payload:
      schedule_id: {type: int, required: true}
      schedule_code: {type: str}
      resumed_by: {type: UUID}
      next_run_at: {type: datetime}

  - name: forms.schedule.completed
    description: "Schedule reached end date"
    priority: NORMAL
    requires_audit: true
    payload:
      schedule_id: {type: int, required: true}
      schedule_code: {type: str}
      total_runs: {type: int}
      total_assignments: {type: int}
```

---

## Section 7: Binder Events (binder.*)

### 7.1 Document Lifecycle Events

```yaml
# standards/events/binder/document.yaml
namespace: binder
category: domain

events:
  - name: binder.document.created
    description: "Document created in binder"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.binder.events
    payload:
      document_id: {type: str, required: true}
      version: {type: str, required: true}
      title: {type: str}
      document_type: {type: str}
      status: {type: str, default: "draft"}
      actor_id: {type: UUID}

  - name: binder.document.updated
    description: "Document content updated"
    priority: NORMAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      title: {type: str}
      status: {type: str}
      actor_id: {type: UUID}
      changed_fields: {type: list[str]}

  - name: binder.document.submitted
    description: "Document submitted for review"
    priority: NORMAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      actor_id: {type: UUID}
      submitted_at: {type: datetime}

  - name: binder.document.approved
    description: "Document approved"
    priority: HIGH
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      actor_id: {type: UUID}
      effective_date: {type: datetime}
      approver_name: {type: str}

  - name: binder.document.rejected
    description: "Document rejected"
    priority: NORMAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      actor_id: {type: UUID}
      reason: {type: str, required: true}
      reviewer_name: {type: str}

  - name: binder.document.superseded
    description: "Document superseded by new version"
    priority: NORMAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      superseded_by_version: {type: str, required: true}
      superseded_at: {type: datetime}

  - name: binder.document.archived
    description: "Document archived"
    priority: NORMAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      actor_id: {type: UUID}
      archive_reason: {type: str}
```

### 7.2 Signature Events

```yaml
# standards/events/binder/signature.yaml
namespace: binder
category: domain

events:
  - name: binder.signature.created
    description: "Electronic signature added to document"
    priority: HIGH
    requires_audit: true
    payload:
      signature_id: {type: UUID, required: true}
      document_id: {type: str, required: true}
      version: {type: str}
      signer_name: {type: str, required: true}
      signer_role: {type: str, choices: [author, reviewer, approver, owner, witness]}
      meaning: {type: str, choices: [authorship, review, approval, acknowledgment, witness]}
      signed_at: {type: datetime}
      ip_address: {type: str, format: ip}

  - name: binder.signature.verified
    description: "Signature integrity verified"
    priority: NORMAL
    requires_audit: true
    payload:
      signature_id: {type: UUID, required: true}
      document_id: {type: str}
      is_valid: {type: bool, required: true}
      verification_method: {type: str}
      verified_at: {type: datetime}
```

### 7.3 Training Events

```yaml
# standards/events/binder/training.yaml
namespace: binder
category: domain

events:
  - name: binder.training.assigned
    description: "Training record assigned to user"
    priority: NORMAL
    requires_audit: true
    payload:
      record_id: {type: UUID, required: true}
      document_id: {type: str, required: true}
      trainee_id: {type: UUID, required: true}
      trainee_name: {type: str}
      assigned_by: {type: UUID, nullable: true}
      due_date: {type: datetime, nullable: true}
      expiration_date: {type: datetime, nullable: true}

  - name: binder.training.completed
    description: "Training completed successfully"
    priority: NORMAL
    requires_audit: true
    payload:
      record_id: {type: UUID, required: true}
      document_id: {type: str}
      trainee_id: {type: UUID}
      trainee_name: {type: str}
      completion_date: {type: datetime}
      score: {type: float, nullable: true}
      passed: {type: bool, default: true}

  - name: binder.training.expired
    description: "Training record expired"
    priority: HIGH
    requires_audit: true
    reflex_trigger: daily
    payload:
      record_id: {type: UUID, required: true}
      document_id: {type: str}
      trainee_id: {type: UUID}
      trainee_name: {type: str}
      expired_at: {type: datetime}

  - name: binder.training.expiring_soon
    description: "Training expiring within warning period"
    priority: ELEVATED
    requires_audit: false
    reflex_trigger: daily
    payload:
      record_id: {type: UUID, required: true}
      document_id: {type: str}
      trainee_id: {type: UUID}
      trainee_name: {type: str}
      days_until_expiration: {type: int}
      expiration_date: {type: datetime}
```

### 7.4 Integrity Events

```yaml
# standards/events/binder/integrity.yaml
namespace: binder
category: domain

events:
  - name: binder.integrity.verified
    description: "Document hash chain integrity verified"
    priority: NORMAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      is_valid: {type: bool, required: true}
      versions_checked: {type: int}
      verification_method: {type: str, default: "sha256_chain"}

  - name: binder.integrity.violation
    description: "Hash chain integrity violation detected"
    priority: CRITICAL
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      failures: {type: list[dict], required: true}
      severity: {type: str, default: "critical"}
      detected_at: {type: datetime}
      recommended_action: {type: str}
```

### 7.5 Review Events

```yaml
# standards/events/binder/review.yaml
namespace: binder
category: domain

events:
  - name: binder.review.due
    description: "Document periodic review is due"
    priority: ELEVATED
    requires_audit: true
    reflex_trigger: annual
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      review_due_date: {type: datetime}
      last_review_date: {type: datetime, nullable: true}
      owner: {type: str}

  - name: binder.review.overdue
    description: "Document review is overdue"
    priority: HIGH
    requires_audit: true
    payload:
      document_id: {type: str, required: true}
      version: {type: str}
      days_overdue: {type: int, required: true}
      owner: {type: str}
      escalation_level: {type: int, default: 1}
```

---

## Section 7A: Training Events (training.*) - TRAIN-001

### 7A.1 Overview

Training events implement the TRAIN-001 Training Record System event taxonomy. These events follow the EVT-001 canonical grammar `{category}.{domain}.{resource}.{action}` and support training assignment, certification lifecycle, and automated recertification.

**Namespace:** `training`
**Standard Reference:** TRAIN-001
**Categories:** compliance, workflow

### 7A.2 Module Events

```yaml
# standards/events/training/module.yaml
namespace: training
category: compliance
standard_reference: TRAIN-001

events:
  - name: compliance.training.module.created
    description: "Training module created"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.training.events
    payload:
      module_id: {type: UUID, required: true}
      title: {type: str, required: true}
      code: {type: str, required: true}
      org_domain_id: {type: UUID, required: true}
      is_required: {type: bool, default: false}
      recert_interval_days: {type: int, nullable: true}
      actor_id: {type: UUID}

  - name: compliance.training.module.updated
    description: "Training module updated"
    priority: NORMAL
    requires_audit: true
    payload:
      module_id: {type: UUID, required: true}
      changes: {type: dict, required: true}
      previous_version: {type: str, nullable: true}
      new_version: {type: str, nullable: true}
      actor_id: {type: UUID}

  - name: compliance.training.module.activated
    description: "Training module activated (draft -> active)"
    priority: NORMAL
    requires_audit: true
    payload:
      module_id: {type: UUID, required: true}
      title: {type: str, required: true}
      effective_date: {type: datetime, nullable: true}
      actor_id: {type: UUID}

  - name: compliance.training.module.retired
    description: "Training module retired"
    priority: HIGH
    requires_audit: true
    payload:
      module_id: {type: UUID, required: true}
      title: {type: str, required: true}
      retirement_date: {type: datetime, required: true}
      reason: {type: str, nullable: true}
      actor_id: {type: UUID}
```

### 7A.3 Assignment Events

```yaml
# standards/events/training/assignment.yaml
namespace: training
category: workflow
standard_reference: TRAIN-001

events:
  - name: workflow.training.assignment.assigned
    description: "Training assigned to user"
    priority: NORMAL
    requires_audit: true
    reflex_trigger: RCONF-TRAIN-001
    payload:
      assignment_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      module_title: {type: str, required: true}
      user_id: {type: UUID, required: true}
      assigned_by: {type: UUID, required: true}
      due_date: {type: datetime, nullable: true}
      assignment_source: {type: str, choices: [manual, event, recertification, workflow, onboarding]}
      source_event_id: {type: UUID, nullable: true}
      source_workflow_id: {type: UUID, nullable: true}

  - name: workflow.training.assignment.started
    description: "User started training"
    priority: NORMAL
    requires_audit: true
    payload:
      assignment_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      user_id: {type: UUID, required: true}
      started_at: {type: datetime, required: true}

  - name: compliance.training.assignment.completed
    description: "Training completed with signatures"
    priority: HIGH
    requires_audit: true
    payload:
      assignment_id: {type: UUID, required: true}
      certification_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      module_title: {type: str, required: true}
      user_id: {type: UUID, required: true}
      completed_at: {type: datetime, required: true}
      score: {type: int, nullable: true}
      trainee_signature_id: {type: UUID, required: true}
      instructor_signature_id: {type: UUID, nullable: true}
      expires_at: {type: datetime, nullable: true}

  - name: compliance.training.assignment.expired
    description: "Training assignment expired before completion"
    priority: HIGH
    requires_audit: true
    payload:
      assignment_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      user_id: {type: UUID, required: true}
      due_date: {type: datetime, required: true}
      expired_at: {type: datetime, required: true}

  - name: compliance.training.assignment.revoked
    description: "Training assignment revoked"
    priority: NORMAL
    requires_audit: true
    payload:
      assignment_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      user_id: {type: UUID, required: true}
      revoked_by: {type: UUID, required: true}
      revoked_at: {type: datetime, required: true}
      reason: {type: str, required: true}
```

### 7A.4 Certification Events

```yaml
# standards/events/training/certification.yaml
namespace: training
category: compliance
standard_reference: TRAIN-001

events:
  - name: compliance.training.certification.created
    description: "Training certification created"
    priority: HIGH
    requires_audit: true
    reflex_trigger: RCONF-TRAIN-003
    payload:
      certification_id: {type: UUID, required: true}
      assignment_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      user_id: {type: UUID, required: true}
      certified_at: {type: datetime, required: true}
      expires_at: {type: datetime, nullable: true}
      certificate_number: {type: str, nullable: true}
      signature_evidence_hash: {type: str, required: true}

  - name: compliance.training.certification.expired
    description: "Training certification expired"
    priority: HIGH
    requires_audit: true
    reflex_trigger: RCONF-TRAIN-004
    payload:
      certification_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      module_title: {type: str, required: true}
      user_id: {type: UUID, required: true}
      certified_at: {type: datetime, required: true}
      expired_at: {type: datetime, required: true}
```

### 7A.5 Recertification Events

```yaml
# standards/events/training/recertification.yaml
namespace: training
category: workflow
standard_reference: TRAIN-001

events:
  - name: workflow.training.recertification.warning
    description: "Recertification warning (expiry approaching)"
    priority: ELEVATED
    requires_audit: false
    reflex_trigger: RCONF-TRAIN-005
    payload:
      certification_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      module_title: {type: str, required: true}
      user_id: {type: UUID, required: true}
      expires_at: {type: datetime, required: true}
      days_until_expiry: {type: int, required: true}
      warning_level: {type: str, choices: [30_days, 14_days, 7_days, 1_day]}

  - name: workflow.training.recertification.due
    description: "Recertification is due (triggers reassignment)"
    priority: HIGH
    requires_audit: true
    reflex_trigger: RCONF-TRAIN-002
    payload:
      certification_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      module_title: {type: str, required: true}
      user_id: {type: UUID, required: true}
      original_certified_at: {type: datetime, required: true}
      recert_interval_days: {type: int, required: true}

  - name: workflow.training.recertification.scheduled
    description: "Recertification check scheduled in Tempora"
    priority: NORMAL
    requires_audit: true
    payload:
      certification_id: {type: UUID, required: true}
      user_id: {type: UUID, required: true}
      module_id: {type: UUID, required: true}
      tempora_task_id: {type: UUID, required: true}
      scheduled_for: {type: datetime, required: true}
      anticipation_days: {type: list[int], required: true}
```

### 7A.6 Training Event Summary

| Event | Category | Reflex Trigger |
|-------|----------|----------------|
| compliance.training.module.created | compliance | - |
| compliance.training.module.updated | compliance | - |
| compliance.training.module.activated | compliance | - |
| compliance.training.module.retired | compliance | - |
| workflow.training.assignment.assigned | workflow | RCONF-TRAIN-001 |
| workflow.training.assignment.started | workflow | - |
| compliance.training.assignment.completed | compliance | - |
| compliance.training.assignment.expired | compliance | - |
| compliance.training.assignment.revoked | compliance | - |
| compliance.training.certification.created | compliance | RCONF-TRAIN-003 |
| compliance.training.certification.expired | compliance | RCONF-TRAIN-004 |
| workflow.training.recertification.warning | workflow | RCONF-TRAIN-005 |
| workflow.training.recertification.due | workflow | RCONF-TRAIN-002 |
| workflow.training.recertification.scheduled | workflow | - |

**Total Events:** 14
**Compliance Events:** 8
**Workflow Events:** 6

---

## Section 8: Task and Audit Events

### 8.1 Task Lifecycle Events

```yaml
# standards/events/task/lifecycle.yaml
namespace: task
category: domain

events:
  - name: task.created
    description: "Task created"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.tasks.events
    payload:
      task_id: {type: UUID, required: true}
      correlation_id: {type: UUID}
      title: {type: str, required: true}
      priority: {type: str, choices: [low, normal, high, urgent]}
      status: {type: str, default: "pending"}
      due_date: {type: datetime, nullable: true}
      assignee_id: {type: UUID, nullable: true}

  - name: task.updated
    description: "Task updated"
    priority: NORMAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      title: {type: str}
      status: {type: str}
      priority: {type: str}
      assignee_id: {type: UUID, nullable: true}
      changed_fields: {type: list[str]}

  - name: task.assigned
    description: "Task assigned to user"
    priority: NORMAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      assignee_id: {type: UUID, required: true}
      assigned_by: {type: UUID}
      previous_assignee_id: {type: UUID, nullable: true}

  - name: task.status_changed
    description: "Task status changed"
    priority: NORMAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      previous_status: {type: str, required: true}
      new_status: {type: str, required: true}
      changed_by: {type: UUID}

  - name: task.completed
    description: "Task completed (terminal state)"
    priority: NORMAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      completed_at: {type: datetime}
      completion_reason: {type: str, choices: [done, cancelled, superseded]}
      completed_by: {type: UUID}

  - name: task.overdue.high_priority
    description: "High-priority task is overdue"
    priority: HIGH
    requires_audit: true
    reflex_trigger: daily
    payload:
      task_id: {type: UUID, required: true}
      priority: {type: str}
      due_date: {type: datetime}
      days_overdue: {type: int}
      assignee_id: {type: UUID, nullable: true}

  - name: task.linked
    description: "Task linked to another task per TASK-001 §18.5"
    priority: NORMAL
    requires_audit: true
    payload:
      source_task_id: {type: UUID, required: true}
      target_task_id: {type: UUID, required: true}
      link_type: {type: str, required: true}
      correlation_id: {type: UUID}
      created_by: {type: UUID}

  - name: task.unlinked
    description: "Task link removed per TASK-001 §18.5"
    priority: NORMAL
    requires_audit: true
    payload:
      source_task_id: {type: UUID, required: true}
      target_task_id: {type: UUID, required: true}
      link_type: {type: str, required: true}
      removed_by: {type: UUID}

  - name: task.blocked
    description: "Task blocked by incomplete dependencies per TASK-001 §18.4.1"
    priority: HIGH
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      blocking_task_ids: {type: list[UUID], required: true}
      correlation_id: {type: UUID}
```

### 8.2 Project Events

```yaml
# standards/events/task/project.yaml
namespace: project
category: domain

events:
  - name: project.created
    description: "Project created per TASK-001 §17.5"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.tasks.events
    payload:
      project_id: {type: UUID, required: true}
      correlation_id: {type: UUID}
      code: {type: str, required: true}
      name: {type: str, required: true}
      status: {type: str}
      owner_id: {type: UUID}

  - name: project.updated
    description: "Project updated"
    priority: NORMAL
    requires_audit: true
    payload:
      project_id: {type: UUID, required: true}
      correlation_id: {type: UUID}
      changed_fields: {type: list[str]}

  - name: project.status_changed
    description: "Project status changed"
    priority: NORMAL
    requires_audit: true
    payload:
      project_id: {type: UUID, required: true}
      from_status: {type: str, required: true}
      to_status: {type: str, required: true}
      changed_by: {type: UUID}

  - name: project.completed
    description: "Project reached terminal status"
    priority: NORMAL
    requires_audit: true
    payload:
      project_id: {type: UUID, required: true}
      completed_at: {type: datetime}
      task_count: {type: int}
      completion_reason: {type: str}

  - name: project.task_added
    description: "Task added to project"
    priority: NORMAL
    requires_audit: true
    payload:
      project_id: {type: UUID, required: true}
      task_id: {type: UUID, required: true}
      task_correlation_id: {type: UUID}

  - name: project.task_removed
    description: "Task removed from project"
    priority: NORMAL
    requires_audit: true
    payload:
      project_id: {type: UUID, required: true}
      task_id: {type: UUID, required: true}
      removed_by: {type: UUID}
```

### 8.3 Task Type Bound Events

```yaml
# standards/events/task/type_binding.yaml
namespace: task.type
category: domain
doc: "Dynamic events emitted via TaskTypeEventBinding per TASK-001 §19"

event_pattern:
  description: |
    Task type bindings emit custom events when tasks reach trigger phases.
    Event names are user-defined via TaskTypeEventBinding.event_type.

  common_payload:
    task_id: {type: UUID, required: true}
    correlation_id: {type: UUID}
    parent_correlation_id: {type: UUID, nullable: true}
    task_type: {type: str, required: true}
    event_source: {type: str, value: "task_type_binding"}
    trigger_phase: {type: str, choices: [created, assigned, started, completed, overdue]}
    # Additional fields from payload_template merged at runtime
```

### 8.4 Audit Entry Events

```yaml
# standards/events/audit/entry.yaml
namespace: audit
category: system

events:
  - name: audit.entry.created
    description: "New audit log entry created"
    priority: NORMAL
    requires_audit: false  # Meta-audit would cause recursion
    is_internal: true
    payload:
      entry_id: {type: UUID, required: true}
      event_name: {type: str, required: true}
      actor_id: {type: UUID, nullable: true}
      actor_type: {type: str, choices: [user, system, reflex, external]}
      action_type: {type: str}
      resource_type: {type: str}
      resource_id: {type: str}
      timestamp: {type: datetime}
      correlation_id: {type: UUID}

  - name: audit.correction
    description: "Audit record correction applied"
    priority: HIGH
    requires_audit: true
    payload:
      original_id: {type: UUID, required: true}
      reason: {type: str, required: true}
      corrected_by: {type: UUID, required: true}
      correction_details: {type: dict}
      approved_by: {type: UUID, nullable: true}
```

---

## Section 9: Risk and Governance Events

### 9.1 Risk Lifecycle Events

```yaml
# standards/events/risk/lifecycle.yaml
namespace: risk
category: domain

events:
  - name: risk.created
    description: "Risk identified and registered"
    priority: NORMAL
    requires_audit: true
    handler_module: syn.audit.events
    payload:
      risk_id: {type: UUID, required: true}
      title: {type: str, required: true}
      description: {type: str}
      category: {type: str, choices: [operational, security, compliance, financial, strategic]}
      probability: {type: int, min: 1, max: 5}
      impact: {type: int, min: 1, max: 5}
      rpn: {type: int, description: "Risk Priority Number = probability × impact"}
      owner_id: {type: UUID, nullable: true}

  - name: risk.updated
    description: "Risk assessment updated"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      changed_fields: {type: list[str]}
      previous_rpn: {type: int, nullable: true}
      new_rpn: {type: int, nullable: true}
      updated_by: {type: UUID}

  - name: risk.mitigated
    description: "Risk mitigation action completed"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      mitigation_id: {type: UUID, required: true}
      mitigation_title: {type: str}
      effectiveness: {type: int, min: 1, max: 5}
      residual_rpn: {type: int, nullable: true}
      completed_by: {type: UUID}

  - name: risk.failed
    description: "Risk mitigation failed"
    priority: HIGH
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      mitigation_id: {type: UUID}
      reason: {type: str, required: true}
      escalation_required: {type: bool, default: false}

  - name: risk.accepted
    description: "Residual risk accepted"
    priority: HIGH
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      acceptance_reason: {type: str, required: true}
      accepted_by: {type: UUID, required: true}
      review_date: {type: datetime, nullable: true}

  - name: risk.retired
    description: "Risk retired or resolved"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      resolution_reason: {type: str, required: true}
      retired_by: {type: UUID}

  - name: risk.closed
    description: "Risk closed (final state)"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      closed_by: {type: UUID}
      final_status: {type: str, choices: [resolved, accepted, transferred, avoided]}

  - name: risk.high_rpn_detected
    description: "High RPN risk detected"
    priority: CRITICAL
    requires_audit: true
    reflex_trigger: on_save
    payload:
      risk_id: {type: UUID, required: true}
      rpn: {type: int, required: true}
      probability: {type: int}
      impact: {type: int}
      threshold_exceeded: {type: int}
      recommended_action: {type: str}
```

### 9.2 Governance Events

```yaml
# standards/events/governance/rule.yaml
namespace: governance
category: system

events:
  - name: governance.rule.created
    description: "Governance rule created"
    priority: HIGH
    requires_audit: true
    handler_module: syn.synara.events
    payload:
      rule_id: {type: UUID, required: true}
      name: {type: str, required: true}
      trigger_event: {type: str, required: true}
      judgment_type: {type: str, choices: [ALLOW, BLOCK, ESCALATE]}
      confidence: {type: float, min: 0.0, max: 1.0}
      category: {type: str, choices: [safety, ethics, integrity, compliance, system]}

  - name: governance.rule.evaluated
    description: "Governance rule evaluated"
    priority: NORMAL
    requires_audit: true
    payload:
      rule_id: {type: UUID, required: true}
      rule_name: {type: str}
      trigger_event: {type: str}
      judgment: {type: str, choices: [ALLOW, BLOCK, ESCALATE]}
      confidence: {type: float}
      context: {type: dict}
      execution_ms: {type: int}
      applied: {type: bool}

  - name: governance.rule.updated
    description: "Governance rule updated"
    priority: HIGH
    requires_audit: true
    payload:
      rule_id: {type: UUID, required: true}
      changed_fields: {type: list[str]}
      previous_confidence: {type: float, nullable: true}
      new_confidence: {type: float, nullable: true}
      updated_by: {type: UUID}
```

### 9.3 Escalation Events

```yaml
# standards/events/governance/escalation.yaml
namespace: governance
category: system

events:
  - name: governance.escalation.triggered
    description: "Governance escalation triggered"
    priority: CRITICAL
    requires_audit: true
    payload:
      rule_id: {type: UUID, required: true}
      escalation_level: {type: int, required: true}
      reason: {type: str, required: true}
      original_event: {type: str}
      context: {type: dict}
      notified_roles: {type: list[str]}

  - name: governance.escalation.resolved
    description: "Governance escalation resolved"
    priority: HIGH
    requires_audit: true
    payload:
      rule_id: {type: UUID, required: true}
      escalation_level: {type: int}
      resolution: {type: str, choices: [approved, rejected, delegated]}
      resolved_by: {type: UUID, required: true}
      resolution_notes: {type: str}

  - name: governance.risk_alerted
    description: "Risk alert sent to governance system"
    priority: CRITICAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      severity: {type: str, choices: [low, medium, high, critical]}
      recommended_action: {type: str}
      alert_recipients: {type: list[UUID]}
```

### 9.4 Governance Approval Events

```yaml
# standards/events/governance/approval.yaml
namespace: governance
category: system
handler_module: syn.synara.events

events:
  - name: governance.approval.required
    description: "Approval required for ESCALATE judgment"
    priority: HIGH
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        target_type: { type: string }
        target_id: { type: string, format: uuid }
        requester_id: { type: string, format: uuid }
        approval_chain: { type: array }
        expires_at: { type: string, format: date-time }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, target_type, target_id, requester_id, correlation_id]

  - name: governance.approval.pending
    description: "Approval request awaiting decision"
    priority: NORMAL
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        current_step: { type: integer }
        pending_approvers: { type: array }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, current_step, correlation_id]

  - name: governance.approval.signed
    description: "Approver signed approval step"
    priority: HIGH
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        signer_id: { type: string, format: uuid }
        decision: { type: string, enum: [APPROVED, REJECTED] }
        step: { type: integer }
        signature_hash: { type: string }
        notes: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, signer_id, decision, step, signature_hash, correlation_id]

  - name: governance.approval.approved
    description: "All approval steps completed successfully"
    priority: HIGH
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        target_type: { type: string }
        target_id: { type: string, format: uuid }
        total_signers: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, target_type, target_id, correlation_id]

  - name: governance.approval.rejected
    description: "Approval request rejected by approver"
    priority: HIGH
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        rejected_by: { type: string, format: uuid }
        rejection_reason: { type: string }
        step: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, rejected_by, step, correlation_id]

  - name: governance.approval.expired
    description: "Approval request expired without decision"
    priority: HIGH
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        expired_at: { type: string, format: date-time }
        timeout_action: { type: string, enum: [BLOCK, ALLOW, ESCALATE_UP] }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, expired_at, timeout_action, correlation_id]

  - name: governance.approval.cancelled
    description: "Approval request cancelled by requester"
    priority: NORMAL
    requires_audit: true
    payload_schema:
      type: object
      properties:
        approval_request_id: { type: string, format: uuid }
        cancelled_by: { type: string, format: uuid }
        cancellation_reason: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [approval_request_id, cancelled_by, correlation_id]
```

### 9.5 Governance Judgment Events

```yaml
# standards/events/governance/judgment.yaml
namespace: governance
category: system
handler_module: syn.synara.events

events:
  - name: governance.judgment.rendered
    description: "Governance judgment rendered and recorded"
    priority: NORMAL
    requires_audit: true
    payload_schema:
      type: object
      properties:
        judgment_id: { type: string, format: uuid }
        rule_id: { type: string, format: uuid }
        rule_name: { type: string }
        event_name: { type: string }
        judgment: { type: string, enum: [ALLOW, BLOCK, ESCALATE] }
        confidence_score: { type: number }
        actor_id: { type: string, format: uuid }
        correlation_id: { type: string, format: uuid }
      required: [judgment_id, rule_id, judgment, confidence_score, correlation_id]

  - name: governance.judgment.logged
    description: "Governance judgment logged to audit trail"
    priority: LOW
    requires_audit: false
    payload_schema:
      type: object
      properties:
        judgment_id: { type: string, format: uuid }
        rule_id: { type: string, format: uuid }
        logged_at: { type: string, format: date-time }
        correlation_id: { type: string, format: uuid }
      required: [judgment_id, rule_id, correlation_id]
```

### 9.6 Policy Decision Events

```yaml
# standards/events/policy/decision.yaml
namespace: policy
category: system
handler_module: syn.synara.events

events:
  - name: policy.decision.evaluated
    description: "Cognitive policy evaluated per POL-001"
    priority: NORMAL
    requires_audit: true
    payload_schema:
      type: object
      properties:
        decision_id: { type: string, format: uuid }
        policy_id: { type: string }
        policy_name: { type: string }
        result: { type: string, enum: [ALLOW, DENY] }
        confidence_score: { type: number }
        reasoning_trace: { type: array }
        input_hash: { type: string }
        output_hash: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [decision_id, policy_id, result, confidence_score, correlation_id]

  - name: policy.decision.aggregated
    description: "Multiple policy decisions aggregated (deny-wins)"
    priority: NORMAL
    requires_audit: true
    payload_schema:
      type: object
      properties:
        aggregation_id: { type: string, format: uuid }
        policy_ids: { type: array }
        final_result: { type: string, enum: [ALLOW, DENY] }
        aggregated_confidence: { type: number }
        deny_count: { type: integer }
        allow_count: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [aggregation_id, policy_ids, final_result, correlation_id]

  - name: policy.confidence.updated
    description: "Policy confidence updated via temporal learning"
    priority: LOW
    requires_audit: true
    payload_schema:
      type: object
      properties:
        policy_id: { type: string }
        old_confidence: { type: number }
        new_confidence: { type: number }
        update_reason: { type: string, enum: [outcome_feedback, manual_override, decay] }
        correlation_id: { type: string, format: uuid }
      required: [policy_id, old_confidence, new_confidence, correlation_id]
```

**Reference:** GOV-001 §5-6 for approval workflows, POL-001 §4 for cognitive policy

### 9.7 Extended FMEA Events

Per **RISK-001 §4** FMEA methodology, extended events for generic risk management (system, manufacturing, safety):

```yaml
# standards/events/risk/fmea.yaml
namespace: risk
category: domain

events:
  - name: risk.rpn.recalculate_requested
    description: "RPN recalculation requested per RISK-001 §6.1"
    priority: NORMAL
    handler_module: syn.risk.events
    payload:
      risk_id: {type: UUID, required: true}
      frequency: {type: int, min: 1, max: 10, required: true}
      severity: {type: int, min: 1, max: 10, required: true}
      detection: {type: int, min: 1, max: 10, required: true}
      trigger_field: {type: str}

  - name: risk.rpn.recalculated
    description: "RPN recalculated per RISK-001 §6.1"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      old_rpn: {type: int}
      new_rpn: {type: int, required: true}
      old_level: {type: str, nullable: true}
      new_level: {type: str, choices: [low, medium, high, critical]}
      frequency: {type: int}
      severity: {type: int}
      detection: {type: int}

  - name: risk.level.changed
    description: "Risk level threshold crossed"
    priority: HIGH
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      old_level: {type: str}
      new_level: {type: str, choices: [low, medium, high, critical]}
      rpn: {type: int}
      escalation_required: {type: bool}

  - name: risk.scores.clamped
    description: "FMEA scores clamped to [1,10] per RISK-001 §4.3"
    priority: LOW
    payload:
      risk_id: {type: UUID, required: true}
      field: {type: str, choices: [frequency, severity, detection]}
      original_value: {type: int}
      clamped_value: {type: int}
```

### 9.8 Mitigation Extended Events

```yaml
# standards/events/risk/mitigation.yaml
namespace: risk
category: domain

events:
  - name: risk.mitigation.created
    description: "Mitigation action created"
    priority: NORMAL
    requires_audit: true
    payload:
      mitigation_id: {type: UUID, required: true}
      risk_id: {type: UUID, required: true}
      action: {type: str, required: true}
      treatment_type: {type: str, choices: [avoid, reduce, transfer, accept]}
      owner: {type: str}
      due_date: {type: date, nullable: true}
      expected_effectiveness: {type: int, min: 1, max: 10}

  - name: risk.mitigation.started
    description: "Mitigation work started"
    priority: NORMAL
    payload:
      mitigation_id: {type: UUID, required: true}
      risk_id: {type: UUID, required: true}
      assigned_to: {type: UUID}

  - name: risk.mitigation.completed
    description: "Mitigation action completed per RISK-001 §7.3"
    priority: NORMAL
    requires_audit: true
    payload:
      mitigation_id: {type: UUID, required: true}
      risk_id: {type: UUID, required: true}
      effectiveness: {type: int, min: 1, max: 10, required: true}
      verified_effectiveness: {type: int, nullable: true}
      detection_adjustment: {type: int}
      new_rpn: {type: int}

  - name: risk.mitigation.failed
    description: "Mitigation action failed"
    priority: HIGH
    requires_audit: true
    payload:
      mitigation_id: {type: UUID, required: true}
      risk_id: {type: UUID, required: true}
      failure_reason: {type: str, required: true}
      detection_adjustment: {type: int, default: 1}
```

### 9.9 Review Events

```yaml
# standards/events/risk/review.yaml
namespace: risk
category: domain

events:
  - name: risk.review.created
    description: "Risk review record created per RISK-001 §8.2"
    priority: NORMAL
    requires_audit: true
    payload:
      review_id: {type: UUID, required: true}
      risk_id: {type: UUID, required: true}
      reviewer_id: {type: UUID, required: true}
      review_type: {type: str, choices: [periodic, ad_hoc, incident, mitigation, closure]}
      rpn_at_review: {type: int}
      approved: {type: bool}

  - name: risk.review.due
    description: "Risk review due reminder"
    priority: NORMAL
    reflex_trigger: temporal
    payload:
      risk_id: {type: UUID, required: true}
      next_review_date: {type: date, required: true}
      owner_id: {type: UUID}
      current_level: {type: str}
      days_overdue: {type: int, default: 0}
```

### 9.10 Assessment Events (Manufacturing/Safety FMEA)

```yaml
# standards/events/risk/assessment.yaml
namespace: risk
category: domain

events:
  - name: risk.assessment.created
    description: "FMEA assessment session created per RISK-001 §4.1"
    priority: NORMAL
    requires_audit: true
    payload:
      assessment_id: {type: UUID, required: true}
      code: {type: str, required: true}
      title: {type: str, required: true}
      assessment_type: {type: str, choices: [process_fmea, design_fmea, system_fmea, safety_fmea]}
      domain: {type: str, choices: [manufacturing, product, system, safety]}
      lead_id: {type: UUID, required: true}

  - name: risk.assessment.started
    description: "FMEA assessment work started"
    priority: NORMAL
    payload:
      assessment_id: {type: UUID, required: true}
      team_member_ids: {type: list[UUID]}
      target_process: {type: str, nullable: true}
      target_product: {type: str, nullable: true}

  - name: risk.assessment.completed
    description: "FMEA assessment completed"
    priority: NORMAL
    requires_audit: true
    payload:
      assessment_id: {type: UUID, required: true}
      total_risks: {type: int}
      critical_risks: {type: int}
      high_risks: {type: int}
      avg_rpn: {type: float}
      completed_by: {type: UUID}

  - name: risk.assessment.approved
    description: "FMEA assessment approved"
    priority: HIGH
    requires_audit: true
    payload:
      assessment_id: {type: UUID, required: true}
      approved_by: {type: UUID, required: true}
      approval_notes: {type: str}
```

### 9.11 Task Interoperability Events

Per **TASK-001 §18** task binding, risk-to-task interoperability events:

```yaml
# standards/events/risk/task_interop.yaml
namespace: risk
category: domain

events:
  - name: risk.task.create_requested
    description: "Task creation requested from high-RPN risk"
    priority: HIGH
    payload:
      risk_id: {type: UUID, required: true}
      rpn: {type: int, required: true}
      level: {type: str, choices: [high, critical]}
      binding_id: {type: UUID, nullable: true}
      suggested_title: {type: str}
      suggested_priority: {type: str}
      suggested_due_days: {type: int}

  - name: risk.task.created
    description: "Task automatically created from risk per RiskTaskBinding"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      task_id: {type: UUID, required: true}
      binding_id: {type: UUID, nullable: true}
      task_title: {type: str}
      task_type: {type: str}
      assigned_to: {type: UUID, nullable: true}
      due_date: {type: date, nullable: true}

  - name: risk.task.linked
    description: "Risk manually linked to existing task"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      task_id: {type: UUID, required: true}
      linked_by: {type: UUID}

  - name: risk.task.unlinked
    description: "Risk unlinked from task"
    priority: NORMAL
    payload:
      risk_id: {type: UUID, required: true}
      task_id: {type: UUID, required: true}
      unlinked_by: {type: UUID}

  - name: risk.task.completed
    description: "Linked task completed, triggers risk review"
    priority: NORMAL
    payload:
      risk_id: {type: UUID, required: true}
      task_id: {type: UUID, required: true}
      task_outcome: {type: str, choices: [completed, cancelled]}
      review_recommended: {type: bool}
```

### 9.12 Manufacturing/Safety Domain Events

```yaml
# standards/events/risk/manufacturing.yaml
namespace: risk
category: domain

events:
  - name: risk.failure_mode.identified
    description: "Failure mode identified in FMEA per RISK-001 §4.2"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      assessment_id: {type: UUID, nullable: true}
      failure_mode: {type: str, required: true}
      failure_cause: {type: str}
      failure_effect: {type: str}
      process_step: {type: str, nullable: true}
      component: {type: str, nullable: true}

  - name: risk.control.added
    description: "Detection/prevention control added"
    priority: NORMAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      control_type: {type: str, choices: [prevention, detection]}
      control_description: {type: str, required: true}
      expected_detection_improvement: {type: int}
      verification_method: {type: str, nullable: true}

  - name: risk.safety.critical
    description: "Safety-critical risk identified"
    priority: CRITICAL
    requires_audit: true
    payload:
      risk_id: {type: UUID, required: true}
      safety_classification: {type: str, choices: [negligible, marginal, critical, catastrophic]}
      regulatory_reference: {type: str, nullable: true}
      immediate_action_required: {type: bool}
      notification_list: {type: list[UUID]}
```

### 9.13 Cognition Session Events

Per COG-001 §6 and COG-002 §5, session lifecycle events track cognitive reasoning workflows:

```yaml
# standards/events/cognition/session.yaml
namespace: cognition
category: system
handler_module: syn.cognition.events

events:
  - name: cognition.session.started
    description: "CognitiveSession created per COG-001 §4"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID, required: true}
      session_type: {type: str, choices: [RCA, CAPA, FMEA, GENERAL], required: true}
      tenant_id: {type: UUID, required: true}
      initiated_by: {type: UUID, required: true}
      linked_entity_type: {type: str, nullable: true}
      linked_entity_id: {type: str, nullable: true}
      correlation_id: {type: UUID, required: true}
    triggers_reflexes:
      - COG-RCA-002 (if session_type == RCA)
      - COG-CAPA-002 (if session_type == CAPA)
      - COG-FMEA-002 (if session_type == FMEA)

  - name: cognition.session.status_changed
    description: "Session status transition"
    priority: NORMAL
    requires_audit: true
    payload:
      session_id: {type: UUID, required: true}
      previous_status: {type: str}
      new_status: {type: str, choices: [OPEN, IN_PROGRESS, UNDER_REVIEW, CLOSED, REOPENED]}
      correlation_id: {type: UUID}

  - name: cognition.session.closed
    description: "Session closed with conclusion"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID, required: true}
      conclusion: {type: str}
      confidence: {type: float}
      conclusion_type: {type: str, choices: [root_cause, effectiveness_validated, mitigation_approved, inconclusive]}
      evidence_package_url: {type: str, nullable: true}
      correlation_id: {type: UUID}
    consumers: [NCR, CAPA, Risk modules]

  - name: cognition.session.reopened
    description: "Session reopened for additional analysis"
    priority: ELEVATED
    requires_audit: true
    payload:
      session_id: {type: UUID, required: true}
      reason: {type: str, required: true}
      reopened_by: {type: UUID}
      correlation_id: {type: UUID}
```

### 9.14 Cognition Graph Events

Per COG-001 §5, graph manipulation events track nodes, edges, and evidence:

```yaml
# standards/events/cognition/graph.yaml
namespace: cognition
category: system
handler_module: syn.cognition.events

events:
  - name: cognition.node.added
    description: "CognitiveNode created in graph"
    priority: NORMAL
    requires_audit: false
    payload:
      session_id: {type: UUID, required: true}
      node_id: {type: UUID, required: true}
      node_type: {type: str, choices: [event, cause, hypothesis, evidence, constraint, action, intent, state, preference, outcome]}
      content: {type: object}
      confidence: {type: float}
      correlation_id: {type: UUID}
    triggers_reflexes:
      - COG-RCA-003 (if node_type == cause AND confidence >= 0.85)
      - COG-FMEA-002 (if node_type == hypothesis AND session.session_type == FMEA)

  - name: cognition.node.updated
    description: "CognitiveNode modified"
    priority: LOW
    payload:
      session_id: {type: UUID}
      node_id: {type: UUID}
      changes: {type: object}
      correlation_id: {type: UUID}

  - name: cognition.node.status_changed
    description: "Node status transition (active→collapsed, etc.)"
    priority: NORMAL
    requires_audit: true
    payload:
      session_id: {type: UUID}
      node_id: {type: UUID}
      previous_status: {type: str}
      new_status: {type: str, choices: [active, dormant, collapsed, rejected]}
      correlation_id: {type: UUID}

  - name: cognition.edge.added
    description: "CognitiveEdge created (causal/evidential relationship)"
    priority: NORMAL
    requires_audit: false
    payload:
      session_id: {type: UUID, required: true}
      edge_id: {type: UUID, required: true}
      from_node: {type: UUID, required: true}
      to_node: {type: UUID, required: true}
      edge_type: {type: str, choices: [causes, supports, contradicts, enables, precedes, resembles, prevents, mitigates]}
      weight: {type: float}
      correlation_id: {type: UUID}

  - name: cognition.evidence.attached
    description: "Evidence attached to node"
    priority: NORMAL
    requires_audit: true
    payload:
      session_id: {type: UUID, required: true}
      evidence_id: {type: UUID, required: true}
      attached_to_node: {type: UUID, required: true}
      evidence_type: {type: str, choices: [ctg_event, sensor_data, photo, document, operator_statement, log_file, hearsay, expert_opinion, simulation, historical]}
      reliability_score: {type: float}
      support_direction: {type: str, choices: [supports, refutes, neutral]}
      correlation_id: {type: UUID}
    triggers_reflexes:
      - COG-CONF-001 (Bayesian confidence update)

  - name: cognition.graph.initialized
    description: "Initial graph populated (e.g., CTG import complete)"
    priority: NORMAL
    payload:
      session_id: {type: UUID}
      node_count: {type: int}
      edge_count: {type: int}
      imported_from: {type: str, nullable: true}
      correlation_id: {type: UUID}
```

### 9.15 Cognition Reasoning Events

Per COG-001 §6 and COG-002 §6, reasoning events track hypothesis lifecycle and conclusions:

```yaml
# standards/events/cognition/reasoning.yaml
namespace: cognition
category: system
handler_module: syn.cognition.events

events:
  - name: cognition.hypothesis.generated
    description: "Hypotheses generated via abductive reasoning"
    priority: NORMAL
    payload:
      session_id: {type: UUID, required: true}
      hypotheses: {type: list[object], description: "Array of hypothesis nodes"}
      generation_method: {type: str, choices: [abductive, manual, ml_suggested]}
      correlation_id: {type: UUID}

  - name: cognition.hypothesis.validated
    description: "Hypothesis validated with sufficient evidence"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID}
      hypothesis_id: {type: UUID, required: true}
      validation_method: {type: str}
      confidence: {type: float}
      evidence_chain: {type: list[UUID]}
      correlation_id: {type: UUID}

  - name: cognition.hypotheses.collapsed
    description: "Multi-hypothesis superposition collapsed to winner"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID}
      collapsed_hypothesis_id: {type: UUID, description: "Winner hypothesis"}
      dormant_hypothesis_ids: {type: list[UUID], description: "Loser hypotheses"}
      collapse_reason: {type: str}
      confidence_at_collapse: {type: float}
      correlation_id: {type: UUID}

  - name: cognition.contradiction.detected
    description: "Contradictory evidence or nodes detected"
    priority: ELEVATED
    requires_audit: true
    payload:
      session_id: {type: UUID}
      conflicting_nodes: {type: list[UUID]}
      contradiction_type: {type: str, choices: [direct, temporal, logical]}
      correlation_id: {type: UUID}
    consumers: [User notification, governance escalation]

  - name: cognition.dissonance.detected
    description: "Unexplained variance detected (Capability 3)"
    priority: ELEVATED
    requires_audit: true
    payload:
      session_id: {type: UUID}
      variance_nodes: {type: list[UUID]}
      unexplained_variance: {type: float}
      dissonance_threshold: {type: float, default: 0.15}
      correlation_id: {type: UUID}

  - name: cognition.root_cause.identified
    description: "Root cause identified in RCA session"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID, required: true}
      root_cause_node_id: {type: UUID, required: true}
      confidence: {type: float, required: true}
      evidence_chain: {type: list[UUID], required: true}
      correlation_id: {type: UUID}
    consumers: [NCR module, CAPA module]
    compliance: ["ISO 9001:2015 §8.5.2"]

  - name: cognition.effectiveness.validated
    description: "CAPA effectiveness validated"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID}
      capa_id: {type: UUID, required: true}
      effective: {type: bool, required: true}
      confidence: {type: float}
      counterfactual_evidence: {type: object}
      correlation_id: {type: UUID}
    consumers: [CAPA module]
    compliance: ["ISO 9001:2015 §8.5.2"]

  - name: cognition.mitigation.approved
    description: "Risk mitigation approved via cognitive analysis"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID}
      risk_id: {type: UUID, required: true}
      approved: {type: bool, required: true}
      rationale: {type: str}
      correlation_id: {type: UUID}
    consumers: [Risk module]

  - name: cognition.failure_mode.escalated
    description: "High-severity failure mode escalated in FMEA"
    priority: CRITICAL
    requires_audit: true
    payload:
      session_id: {type: UUID}
      hypothesis_id: {type: UUID}
      severity: {type: int}
      likelihood: {type: float}
      escalation_reason: {type: str}
      correlation_id: {type: UUID}
```

### 9.16 Cognition Confidence Events

Per COG-001 §6 and SBL-001 §6.8, confidence update events track Bayesian reasoning:

```yaml
# standards/events/cognition/confidence.yaml
namespace: cognition
category: system
handler_module: syn.cognition.events

events:
  - name: cognition.confidence.updated
    description: "Bayesian confidence recalculated"
    priority: LOW
    requires_audit: false
    payload:
      session_id: {type: UUID, required: true}
      node_id: {type: UUID, required: true}
      confidence_before: {type: float}
      confidence_after: {type: float}
      evidence_count: {type: int}
      update_formula: {type: str, default: "EMA: new = (1-α)×old + α×reliability, α=0.1"}
      correlation_id: {type: UUID}
    triggers_reflexes:
      - COG-CONF-002 (if confidence >= 0.85 AND node_type == hypothesis)

  - name: cognition.bias.detected
    description: "Cognitive bias detected (metacognitive reasoning)"
    priority: ELEVATED
    requires_audit: true
    payload:
      session_id: {type: UUID}
      bias_type: {type: str, choices: [confirmation, anchoring, availability, recency]}
      detected_at_node: {type: UUID, nullable: true}
      bias_indicators: {type: object}
      recommended_action: {type: str}
      correlation_id: {type: UUID}
    consumers: [User notification]

  - name: cognition.engine.governance_escalated
    description: "Engine step blocked by governance, escalated"
    priority: HIGH
    requires_audit: true
    payload:
      session_id: {type: UUID}
      blocked_primitive: {type: str}
      governance_rule: {type: str}
      escalation_reason: {type: str}
      correlation_id: {type: UUID}
    compliance: ["CGS-1001 §4"]
```

### 9.17 Scheduler Namespace

```yaml
# standards/events/scheduler/_namespace.yaml
namespace: sched
category: system
handler_module: syn.scheduler.events
description: "Cognitive Scheduler events per SCH-001/002/003"
event_count: 28
```

### 9.18 Task Lifecycle Events

```yaml
# standards/events/scheduler/task.yaml
namespace: sched
category: system

events:
  - name: sched.task.enqueued
    description: "Task added to scheduler queue"
    priority: NORMAL
    requires_audit: false
    payload:
      task_id: {type: UUID, required: true}
      task_type: {type: str, required: true}
      priority_score: {type: float, required: true}
      queue_name: {type: str, required: true}
      tenant_id: {type: UUID, required: true}
      urgency: {type: float, default: 0.5}
      confidence: {type: float, default: 0.5}
      cascade_depth: {type: int, default: 0}
      correlation_id: {type: UUID}
    compliance: ["SCH-001 §4.1"]

  - name: sched.task.started
    description: "Worker began executing task"
    priority: NORMAL
    requires_audit: false
    payload:
      task_id: {type: UUID, required: true}
      worker_id: {type: str, required: true}
      queue_name: {type: str, required: true}
      start_time: {type: datetime, required: true}
      priority_score: {type: float}
      correlation_id: {type: UUID}
    compliance: ["SCH-001 §5.2"]

  - name: sched.task.completed
    description: "Task execution finished successfully"
    priority: NORMAL
    requires_audit: false
    payload:
      task_id: {type: UUID, required: true}
      worker_id: {type: str, required: true}
      duration_ms: {type: int, required: true}
      result_summary: {type: str, nullable: true}
      correlation_id: {type: UUID}
    compliance: ["SCH-001 §5.3"]

  - name: sched.task.failed
    description: "Task execution failed"
    priority: HIGH
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      worker_id: {type: str}
      error_type: {type: str, required: true}
      error_message: {type: str, required: true}
      retry_count: {type: int, default: 0}
      max_retries: {type: int, default: 3}
      will_retry: {type: bool, default: false}
      correlation_id: {type: UUID}
    compliance: ["SCH-001 §5.4", "SCH-002 §10"]

  - name: sched.task.rejected
    description: "Task rejected by pre-flight validation or governance"
    priority: HIGH
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      rejection_reason: {type: str, required: true}
      governance_rule: {type: str, nullable: true}
      confidence_score: {type: float, nullable: true}
      correlation_id: {type: UUID}
    compliance: ["SCH-001 §3.3", "SCH-003 §5"]

  - name: sched.task.throttled
    description: "Task execution delayed due to rate limiting"
    priority: NORMAL
    requires_audit: false
    payload:
      task_id: {type: UUID, required: true}
      throttle_reason: {type: str, required: true}
      delay_ms: {type: int, required: true}
      confidence_tier: {type: str}
      tenant_id: {type: UUID}
      correlation_id: {type: UUID}
    compliance: ["SCH-003 §6"]

  - name: sched.task.cancelled
    description: "Task cancelled before or during execution"
    priority: NORMAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      cancel_reason: {type: str, required: true}
      cancelled_by: {type: UUID, nullable: true}
      was_executing: {type: bool, default: false}
      correlation_id: {type: UUID}
    compliance: ["SCH-002 §8"]
```

### 9.19 Worker Events

```yaml
# standards/events/scheduler/worker.yaml
namespace: sched
category: system

events:
  - name: sched.worker.started
    description: "Worker process initialized and ready"
    priority: NORMAL
    requires_audit: false
    payload:
      worker_id: {type: str, required: true}
      queue_names: {type: list[str], required: true}
      max_concurrent: {type: int, default: 1}
      node_id: {type: str, nullable: true}
    compliance: ["SCH-001 §5.1"]

  - name: sched.worker.stopped
    description: "Worker process shutting down"
    priority: NORMAL
    requires_audit: false
    payload:
      worker_id: {type: str, required: true}
      reason: {type: str, required: true}
      tasks_completed: {type: int, default: 0}
      uptime_seconds: {type: int}
    compliance: ["SCH-001 §5.1"]

  - name: sched.queue.depth_warning
    description: "Queue depth exceeded threshold"
    priority: HIGH
    requires_audit: false
    payload:
      queue_name: {type: str, required: true}
      current_depth: {type: int, required: true}
      threshold: {type: int, required: true}
      tenant_id: {type: UUID, nullable: true}
    compliance: ["SCH-001 §4.3"]
```

### 9.20 Circuit Breaker Events

```yaml
# standards/events/scheduler/circuit.yaml
namespace: sched
category: system

events:
  - name: sched.circuit.opened
    description: "Circuit breaker tripped to OPEN state"
    priority: CRITICAL
    requires_audit: true
    payload:
      circuit_id: {type: str, required: true}
      service_name: {type: str, required: true}
      failure_count: {type: int, required: true}
      failure_threshold: {type: int, required: true}
      reset_timeout_seconds: {type: int, required: true}
      last_failure_reason: {type: str}
    compliance: ["SCH-002 §4.1"]

  - name: sched.circuit.half_opened
    description: "Circuit breaker transitioned to HALF_OPEN for probe"
    priority: HIGH
    requires_audit: true
    payload:
      circuit_id: {type: str, required: true}
      service_name: {type: str, required: true}
      probe_task_id: {type: UUID, nullable: true}
    compliance: ["SCH-002 §4.2"]

  - name: sched.circuit.closed
    description: "Circuit breaker recovered to CLOSED state"
    priority: HIGH
    requires_audit: true
    payload:
      circuit_id: {type: str, required: true}
      service_name: {type: str, required: true}
      recovery_time_seconds: {type: int}
      successful_probes: {type: int, default: 1}
    compliance: ["SCH-002 §4.3"]
```

### 9.21 Dead Letter Queue Events

```yaml
# standards/events/scheduler/dlq.yaml
namespace: sched
category: system

events:
  - name: sched.dlq.entry_added
    description: "Failed task moved to dead letter queue"
    priority: HIGH
    requires_audit: true
    payload:
      dlq_entry_id: {type: UUID, required: true}
      original_task_id: {type: UUID, required: true}
      task_type: {type: str, required: true}
      failure_reason: {type: str, required: true}
      retry_count: {type: int, required: true}
      original_queue: {type: str, required: true}
      tenant_id: {type: UUID}
    compliance: ["SCH-002 §10.1"]

  - name: sched.dlq.entry_retried
    description: "DLQ entry manually retried"
    priority: NORMAL
    requires_audit: true
    payload:
      dlq_entry_id: {type: UUID, required: true}
      original_task_id: {type: UUID, required: true}
      retried_by: {type: UUID, required: true}
      new_task_id: {type: UUID, required: true}
    compliance: ["SCH-002 §10.2"]

  - name: sched.dlq.entry_discarded
    description: "DLQ entry permanently discarded"
    priority: HIGH
    requires_audit: true
    payload:
      dlq_entry_id: {type: UUID, required: true}
      original_task_id: {type: UUID, required: true}
      discarded_by: {type: UUID, required: true}
      discard_reason: {type: str, required: true}
    compliance: ["SCH-002 §10.3"]
```

### 9.22 Quota and Rate Limiting Events

```yaml
# standards/events/scheduler/quota.yaml
namespace: sched
category: system

events:
  - name: sched.quota.exceeded
    description: "Tenant exceeded resource quota"
    priority: HIGH
    requires_audit: true
    payload:
      tenant_id: {type: UUID, required: true}
      tier: {type: str, required: true}
      quota_type: {type: str, required: true}
      current_usage: {type: int, required: true}
      quota_limit: {type: int, required: true}
      blocked_task_id: {type: UUID, nullable: true}
    compliance: ["SCH-002 §7.1"]

  - name: sched.cascade.depth_exceeded
    description: "Reflex cascade exceeded maximum depth"
    priority: CRITICAL
    requires_audit: true
    payload:
      root_task_id: {type: UUID, required: true}
      current_depth: {type: int, required: true}
      max_depth: {type: int, default: 5}
      blocked_task_type: {type: str, required: true}
      tenant_id: {type: UUID}
    compliance: ["SCH-002 §6.1"]

  - name: sched.confidence.decayed
    description: "Task confidence score decayed due to age"
    priority: LOW
    requires_audit: false
    payload:
      task_id: {type: UUID, required: true}
      original_confidence: {type: float, required: true}
      decayed_confidence: {type: float, required: true}
      age_seconds: {type: int, required: true}
      decay_rate: {type: float, default: 0.01}
    compliance: ["SCH-001 §7"]

  - name: sched.sla.violated
    description: "Task SLA deadline exceeded"
    priority: CRITICAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      task_type: {type: str, required: true}
      sla_deadline: {type: datetime, required: true}
      actual_time: {type: datetime, required: true}
      exceeded_by_seconds: {type: int, required: true}
      tenant_id: {type: UUID}
    compliance: ["SCH-001 §6.2"]
```

### 9.23 Priority and Governance Events

```yaml
# standards/events/scheduler/priority.yaml
namespace: sched
category: system

events:
  - name: sched.priority.recalculated
    description: "Task priority score recomputed"
    priority: LOW
    requires_audit: false
    payload:
      task_id: {type: UUID, required: true}
      old_score: {type: float, required: true}
      new_score: {type: float, required: true}
      urgency: {type: float}
      confidence: {type: float}
      governance_risk: {type: float}
      resource_weight: {type: float}
    compliance: ["SCH-003 §4"]

  - name: sched.governance.approved
    description: "Pre-flight governance check passed"
    priority: NORMAL
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      task_type: {type: str, required: true}
      rules_evaluated: {type: list[str]}
      approval_duration_ms: {type: int}
    compliance: ["SCH-003 §5.1"]

  - name: sched.governance.denied
    description: "Pre-flight governance check rejected task"
    priority: HIGH
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      task_type: {type: str, required: true}
      denied_by_rule: {type: str, required: true}
      denial_reason: {type: str, required: true}
    compliance: ["SCH-003 §5.2"]

  - name: sched.governance.escalated
    description: "Task requires human approval via governance"
    priority: HIGH
    requires_audit: true
    payload:
      task_id: {type: UUID, required: true}
      task_type: {type: str, required: true}
      escalation_rule: {type: str, required: true}
      assigned_approver: {type: UUID, nullable: true}
      deadline: {type: datetime, nullable: true}
    compliance: ["SCH-003 §5.3", "GOV-001 §5"]
```

### 9.24 DAG Execution Events

```yaml
# standards/events/scheduler/dag.yaml
namespace: sched
category: system

events:
  - name: sched.dag.started
    description: "DAG execution workflow initiated"
    priority: NORMAL
    requires_audit: true
    payload:
      dag_id: {type: UUID, required: true}
      dag_name: {type: str, required: true}
      node_count: {type: int, required: true}
      root_nodes: {type: list[str], required: true}
      tenant_id: {type: UUID}
      correlation_id: {type: UUID}
    compliance: ["SCH-003 §8.1"]

  - name: sched.dag.node_completed
    description: "Individual DAG node finished execution"
    priority: NORMAL
    requires_audit: false
    payload:
      dag_id: {type: UUID, required: true}
      node_id: {type: str, required: true}
      node_type: {type: str, required: true}
      duration_ms: {type: int, required: true}
      downstream_nodes: {type: list[str]}
    compliance: ["SCH-003 §8.2"]

  - name: sched.dag.node_failed
    description: "DAG node execution failed"
    priority: HIGH
    requires_audit: true
    payload:
      dag_id: {type: UUID, required: true}
      node_id: {type: str, required: true}
      error_type: {type: str, required: true}
      error_message: {type: str, required: true}
      blocked_downstream: {type: list[str]}
      will_retry: {type: bool, default: false}
    compliance: ["SCH-003 §8.3"]

  - name: sched.dag.completed
    description: "DAG execution workflow finished"
    priority: NORMAL
    requires_audit: true
    payload:
      dag_id: {type: UUID, required: true}
      dag_name: {type: str, required: true}
      total_duration_ms: {type: int, required: true}
      nodes_executed: {type: int, required: true}
      nodes_failed: {type: int, default: 0}
      correlation_id: {type: UUID}
    compliance: ["SCH-003 §8.4"]
```

### 9.25 ML and Anomaly Events

```yaml
# standards/events/scheduler/ml.yaml
namespace: sched
category: system

events:
  - name: sched.ml.model_updated
    description: "Priority learner model retrained"
    priority: LOW
    requires_audit: true
    payload:
      model_id: {type: str, required: true}
      model_type: {type: str, required: true}
      training_samples: {type: int, required: true}
      accuracy_delta: {type: float}
      version: {type: str, required: true}
    compliance: ["SCH-003 §11.1"]

  - name: sched.anomaly.detected
    description: "Scheduler anomaly detector triggered"
    priority: HIGH
    requires_audit: true
    payload:
      anomaly_type: {type: str, required: true}
      anomaly_score: {type: float, required: true}
      affected_queue: {type: str, nullable: true}
      affected_worker: {type: str, nullable: true}
      recommended_action: {type: str, nullable: true}
      detection_timestamp: {type: datetime, required: true}
    compliance: ["SCH-003 §11.2"]
```

---

## Section 10: ERM Events (erm.*)

### 10.1 ERM Namespace

```yaml
# standards/events/erm/_namespace.yaml
namespace: erm
category: domain
handler_module: syn.erm.events
description: "External Relationship Management events per ERM-002 §4"
```

### 10.2 Party Lifecycle Events

```yaml
# standards/events/erm/party.yaml
namespace: erm
category: domain

events:
  - name: erm.party.created
    description: "New external party registered"
    priority: NORMAL
    requires_audit: true
    payload:
      party_id: {type: UUID, required: true}
      name: {type: str, required: true}
      party_type_code: {type: str, required: true}
      tier_code: {type: str}
      status_code: {type: str, default: "prospect"}
      actor_id: {type: UUID}

  - name: erm.party.updated
    description: "External party details changed"
    priority: NORMAL
    requires_audit: true
    payload:
      party_id: {type: UUID, required: true}
      changed_fields: {type: list[str], required: true}
      actor_id: {type: UUID}

  - name: erm.party.status_changed
    description: "Party lifecycle status transition"
    priority: HIGH
    requires_audit: true
    payload:
      party_id: {type: UUID, required: true}
      old_status_code: {type: str, required: true}
      new_status_code: {type: str, required: true}
      reason: {type: str, nullable: true}
      actor_id: {type: UUID}

  - name: erm.party.tier_changed
    description: "Relationship tier reassignment"
    priority: HIGH
    requires_audit: true
    payload:
      party_id: {type: UUID, required: true}
      old_tier_code: {type: str, required: true}
      new_tier_code: {type: str, required: true}
      actor_id: {type: UUID}

  - name: erm.party.deleted
    description: "External party soft-deleted"
    priority: HIGH
    requires_audit: true
    payload:
      party_id: {type: UUID, required: true}
      name: {type: str}
      reason: {type: str, required: true}
      actor_id: {type: UUID}
```

### 10.3 Contact and Interaction Events

```yaml
# standards/events/erm/contact.yaml
events:
  - name: erm.contact.created
    description: "New contact added to party"
    priority: NORMAL
    requires_audit: true

  - name: erm.contact.updated
    description: "Contact details changed"
    priority: NORMAL
    requires_audit: true

  - name: erm.contact.deactivated
    description: "Contact marked inactive"
    priority: NORMAL
    requires_audit: true
```

```yaml
# standards/events/erm/interaction.yaml
events:
  - name: erm.interaction.logged
    description: "Interaction recorded with external party"
    priority: NORMAL
    requires_audit: true
    payload:
      interaction_id: {type: UUID, required: true}
      party_id: {type: UUID, required: true}
      interaction_type_code: {type: str, required: true}
      outcome_code: {type: str}
      sentiment_code: {type: str, nullable: true}

  - name: erm.interaction.follow_up_required
    description: "Interaction requires follow-up action"
    priority: ELEVATED
    requires_audit: true
```

### 10.4 Health and Risk Events

```yaml
# standards/events/erm/health.yaml
events:
  - name: erm.health.threshold_crossed
    description: "Party health score crossed threshold"
    priority: HIGH
    requires_audit: true
    payload:
      party_id: {type: UUID, required: true}
      old_score: {type: float, required: true}
      new_score: {type: float, required: true}
      threshold_name: {type: str, choices: [critical, at_risk, healthy]}
      direction: {type: str, choices: [improving, declining]}

  - name: erm.health.recalculated
    description: "Party health score recalculated"
    priority: LOW
    requires_audit: false

  - name: erm.risk.indicator_triggered
    description: "Risk indicator detected for party"
    priority: HIGH
    requires_audit: true

  - name: erm.review.due
    description: "Scheduled party review is due"
    priority: ELEVATED
    requires_audit: true
    reflex_trigger: scheduled

  - name: erm.no_contact.warning
    description: "No interaction with party for extended period"
    priority: ELEVATED
    requires_audit: true
    reflex_trigger: scheduled
```

**Reference:** ERM-002 §4 for complete event specifications

---

## Section 11: SOP Events (sop.*)

### 11.1 Document Lifecycle Events

```yaml
namespace: sop
category: domain
handler_module: syn.sop.events

events:
  - name: sop.document.created
    description: "New document created in draft status"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        document_code: { type: string }
        document_type: { type: string }
        owner_id: { type: string, format: uuid }
        tenant_id: { type: string, format: uuid }
        correlation_id: { type: string, format: uuid }
      required: [document_id, document_code, document_type, owner_id, tenant_id, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.document.updated
    description: "Document fields modified"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        changed_fields: { type: array, items: { type: string } }
        correlation_id: { type: string, format: uuid }
      required: [document_id, changed_fields, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.document.submitted
    description: "Document submitted for approval"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        version_number: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, version_number, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: sop.document.approved
    description: "Document fully approved"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        version_id: { type: string, format: uuid }
        approved_by: { type: string, format: uuid }
        effective_date: { type: string, format: date }
        correlation_id: { type: string, format: uuid }
      required: [document_id, version_id, approved_by, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: sop.document.rejected
    description: "Document approval rejected"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        rejector_id: { type: string, format: uuid }
        reason: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, rejector_id, reason, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: sop.document.superseded
    description: "Document version superseded by newer"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        old_version: { type: string }
        new_version: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, old_version, new_version, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.document.archived
    description: "Document archived"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        archived_by: { type: string, format: uuid }
        correlation_id: { type: string, format: uuid }
      required: [document_id, archived_by, correlation_id]
    priority: NORMAL
    requires_audit: true
```

### 11.2 Section Events

```yaml
events:
  - name: sop.section.created
    description: "Section added to document"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        section_code: { type: string }
        section_id: { type: string, format: uuid }
        correlation_id: { type: string, format: uuid }
      required: [document_id, section_code, section_id, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.section.updated
    description: "Section content modified"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        section_code: { type: string }
        version: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [document_id, section_code, version, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.section.deleted
    description: "Section removed from document"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        section_code: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, section_code, correlation_id]
    priority: NORMAL
    requires_audit: true
```

### 11.3 Approval Events

```yaml
events:
  - name: sop.approval.requested
    description: "Approval assigned to approver"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        approver_id: { type: string, format: uuid }
        stage: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [document_id, approver_id, stage, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: sop.approval.approved
    description: "Stage approved by approver"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        approver_id: { type: string, format: uuid }
        stage: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [document_id, approver_id, stage, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: sop.approval.rejected
    description: "Stage rejected by approver"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        approver_id: { type: string, format: uuid }
        stage: { type: integer }
        reason: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, approver_id, stage, reason, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: sop.approval.reminder
    description: "Reminder sent for pending approval"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        approver_id: { type: string, format: uuid }
        days_pending: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [document_id, approver_id, days_pending, correlation_id]
    priority: ELEVATED
    requires_audit: false
    reflex_trigger: scheduled
```

### 11.4 Export Events

```yaml
events:
  - name: sop.export.requested
    description: "Export generation initiated"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        format: { type: string, enum: [markdown, pdf, docx, html] }
        requested_by: { type: string, format: uuid }
        correlation_id: { type: string, format: uuid }
      required: [document_id, format, requested_by, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.export.completed
    description: "Export generated successfully"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        format: { type: string }
        file_path: { type: string }
        file_hash: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, format, file_path, file_hash, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: sop.export.failed
    description: "Export generation failed"
    payload_schema:
      type: object
      properties:
        document_id: { type: string, format: uuid }
        format: { type: string }
        error: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [document_id, format, error, correlation_id]
    priority: HIGH
    requires_audit: true
```

**Reference:** SOP-001 §13 for event definitions, SOP-002 §5 for signal implementations

---

## Section 12: Telemetry Events (telemetry.*)

### 12.1 Metrics Events

```yaml
# standards/events/telemetry/metrics.yaml
namespace: telemetry
category: system
handler_module: syn.telemetry.events

events:
  - name: telemetry.metric.recorded
    description: "Time-series metric sample recorded"
    payload_schema:
      type: object
      properties:
        metric_name: { type: string }
        metric_type: { type: string, enum: [counter, gauge, histogram, summary, energy] }
        value: { type: number }
        layer: { type: integer, minimum: 1, maximum: 14 }
        labels: { type: object }
        correlation_id: { type: string, format: uuid }
      required: [metric_name, metric_type, value, correlation_id]
    priority: LOW
    requires_audit: false

  - name: telemetry.metric.threshold_exceeded
    description: "Metric exceeded configured threshold"
    payload_schema:
      type: object
      properties:
        metric_name: { type: string }
        current_value: { type: number }
        threshold: { type: number }
        threshold_type: { type: string, enum: [upper, lower] }
        correlation_id: { type: string, format: uuid }
      required: [metric_name, current_value, threshold, threshold_type, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: telemetry.metric.pipeline.duration
    description: "Pipeline duration metric recorded (SLA tracking)"
    payload_schema:
      type: object
      properties:
        pipeline_name: { type: string }
        duration_ms: { type: number }
        percentile_95: { type: number }
        duration_minutes: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [pipeline_name, duration_ms, correlation_id]
    priority: NORMAL
    requires_audit: false
```

### 12.2 Log Events

```yaml
# standards/events/telemetry/logs.yaml
namespace: telemetry
category: system
handler_module: syn.telemetry.events

events:
  - name: telemetry.log.created
    description: "Log entry created with hash chain verification"
    payload_schema:
      type: object
      properties:
        level: { type: string, enum: [DEBUG, INFO, WARNING, ERROR, CRITICAL] }
        message: { type: string }
        hash_chain: { type: string }
        previous_hash: { type: string }
        layer: { type: integer, minimum: 1, maximum: 14 }
        correlation_id: { type: string, format: uuid }
      required: [level, message, hash_chain, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: telemetry.log.error
    description: "Error-level log entry recorded"
    payload_schema:
      type: object
      properties:
        level: { type: string, const: ERROR }
        message: { type: string }
        exception_type: { type: string }
        stack_trace: { type: string }
        layer: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [level, message, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: telemetry.log.integrity_violation
    description: "Hash chain integrity violation detected"
    payload_schema:
      type: object
      properties:
        entry_id: { type: string, format: uuid }
        expected_hash: { type: string }
        actual_hash: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [entry_id, expected_hash, actual_hash, correlation_id]
    priority: CRITICAL
    requires_audit: true
```

### 12.3 Trace Events

```yaml
# standards/events/telemetry/traces.yaml
namespace: telemetry
category: system
handler_module: syn.telemetry.events

events:
  - name: telemetry.trace.started
    description: "Trace span started"
    payload_schema:
      type: object
      properties:
        trace_id: { type: string, format: uuid }
        span_id: { type: string, format: uuid }
        parent_span_id: { type: string, format: uuid }
        operation_name: { type: string }
        service_name: { type: string }
        layer: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [trace_id, span_id, operation_name, service_name, correlation_id]
    priority: LOW
    requires_audit: false

  - name: telemetry.trace.completed
    description: "Trace span completed"
    payload_schema:
      type: object
      properties:
        trace_id: { type: string, format: uuid }
        span_id: { type: string, format: uuid }
        duration_ms: { type: number }
        status: { type: string, enum: [OK, ERROR, CANCELLED] }
        correlation_id: { type: string, format: uuid }
      required: [trace_id, span_id, duration_ms, status, correlation_id]
    priority: LOW
    requires_audit: false

  - name: telemetry.trace.error
    description: "Trace span ended with error"
    payload_schema:
      type: object
      properties:
        trace_id: { type: string, format: uuid }
        span_id: { type: string, format: uuid }
        error_type: { type: string }
        error_message: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [trace_id, span_id, error_type, error_message, correlation_id]
    priority: HIGH
    requires_audit: true
```

### 12.4 Energy Budget Events

```yaml
# standards/events/telemetry/energy.yaml
namespace: telemetry
category: system
handler_module: syn.telemetry.events

events:
  - name: telemetry.energy.consumed
    description: "Energy units consumed (ECU/ESU/ETU/EQU)"
    payload_schema:
      type: object
      properties:
        unit_type: { type: string, enum: [ECU, ESU, ETU, EQU] }
        amount: { type: number }
        operation: { type: string }
        layer: { type: integer }
        correlation_id: { type: string, format: uuid }
      required: [unit_type, amount, operation, correlation_id]
    priority: LOW
    requires_audit: false

  - name: telemetry.energy.budget_warning
    description: "Energy budget approaching threshold"
    payload_schema:
      type: object
      properties:
        unit_type: { type: string, enum: [ECU, ESU, ETU, EQU] }
        current_usage: { type: number }
        budget_limit: { type: number }
        percentage_used: { type: number }
        correlation_id: { type: string, format: uuid }
      required: [unit_type, current_usage, budget_limit, percentage_used, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: telemetry.energy.budget_exceeded
    description: "Energy budget exceeded"
    payload_schema:
      type: object
      properties:
        unit_type: { type: string, enum: [ECU, ESU, ETU, EQU] }
        current_usage: { type: number }
        budget_limit: { type: number }
        overage: { type: number }
        correlation_id: { type: string, format: uuid }
      required: [unit_type, current_usage, budget_limit, overage, correlation_id]
    priority: CRITICAL
    requires_audit: true
```

### 12.5 Alert Events

```yaml
# standards/events/telemetry/alerts.yaml
namespace: telemetry
category: system
handler_module: syn.telemetry.events

events:
  - name: telemetry.alert.fired
    description: "Alert instance fired"
    payload_schema:
      type: object
      properties:
        alert_name: { type: string }
        severity: { type: string, enum: [info, warning, error, critical] }
        source_metric: { type: string }
        reflex_id: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [alert_name, severity, correlation_id]
    priority: HIGH
    requires_audit: true

  - name: telemetry.alert.resolved
    description: "Alert instance resolved"
    payload_schema:
      type: object
      properties:
        alert_id: { type: string, format: uuid }
        alert_name: { type: string }
        resolution_type: { type: string, enum: [auto, manual, timeout] }
        duration_minutes: { type: number }
        correlation_id: { type: string, format: uuid }
      required: [alert_id, alert_name, resolution_type, correlation_id]
    priority: NORMAL
    requires_audit: true

  - name: telemetry.alert.acknowledged
    description: "Alert acknowledged by operator"
    payload_schema:
      type: object
      properties:
        alert_id: { type: string, format: uuid }
        acknowledged_by: { type: string, format: uuid }
        notes: { type: string }
        correlation_id: { type: string, format: uuid }
      required: [alert_id, acknowledged_by, correlation_id]
    priority: NORMAL
    requires_audit: true
```

**Reference:** TEL-001 §3-8 for MELT framework, TEL-002 §3-6 for implementations

---

## Section 13: Event Summary

### 13.1 Events by Namespace

| Namespace | Category | Count | Handler Module | Description |
|-----------|----------|-------|----------------|-------------|
| **security** | security | 19 | syn.security.events | Authentication, access, threats |
| **identity** | identity | 16 | syn.iam.events | User, role, permission management |
| **tenant** | tenant | 12 | syn.org.events | Tenant lifecycle, quotas, domains |
| **forms** | domain | 35 | syn.forms.events | Form schema, instance, draft, template, assignment, schedule |
| **binder** | domain | 17 | syn.binder.events | Document, signature, training |
| **task** | domain | 6 | syn.tasks.events | Task lifecycle |
| **audit** | system | 2 | syn.audit.events | Audit logging |
| **risk** | domain | 30 | syn.risk.events | Risk management, FMEA, task interop |
| **governance** | system | 15 | syn.synara.events | Rule, approval, judgment, escalation |
| **policy** | system | 3 | syn.synara.events | Cognitive policy decisions |
| **erm** | domain | 15 | syn.erm.events | External relationship management |
| **sop** | domain | 17 | syn.sop.events | Document, section, approval, export |
| **telemetry** | system | 14 | syn.telemetry.events | Metrics, logs, traces, energy, alerts |
| **cognition** | system | 22 | syn.cognition.events | Session, graph, reasoning, confidence |
| **sched** | system | 28 | syn.scheduler.events | Task lifecycle, circuit breaker, DAG, ML |
| **Total** | | **251** | | |

### 13.2 Events by Priority

| Priority | Count | Audit Required | Typical Use |
|----------|-------|----------------|-------------|
| CRITICAL | 19 | Always | Security threats, integrity violations, safety-critical risks, energy exceeded, circuit open, cascade exceeded, SLA violated, root cause identified |
| HIGH | 80 | Always | Authentication, role changes, approvals, governance approval, judgments, alerts, task failures, DLQ, anomalies, hypothesis events |
| ELEVATED | 8 | Usually | Expiring records, review due, session events |
| NORMAL | 102 | Usually | Standard CRUD operations, FMEA workflows, trace events, policy decisions, task lifecycle, DAG execution, graph events |
| LOW | 19 | Optional | Drafts, refreshes, expirations, metrics, energy, judgment logging, confidence updates, priority recalculation, ML updates |
| BACKGROUND | 3 | Never | Background cleanup, bias detection |

### 13.3 Events with Reflex Triggers

| Event | Trigger Pattern | Frequency |
|-------|-----------------|-----------|
| binder.training.expired | Scheduled | Daily |
| binder.training.expiring_soon | Scheduled | Daily |
| binder.review.due | Scheduled | Annual |
| task.overdue.high_priority | Scheduled | Daily |
| risk.high_rpn_detected | On save | Immediate |
| risk.level.changed | On save | Immediate |
| risk.review.due | Scheduled | Daily |
| risk.task.create_requested | On level change | Immediate |
| risk.safety.critical | On save | Immediate |
| forms.assignment.overdue | Scheduled | Hourly |
| forms.assignment.reminder | Scheduled | Daily |
| forms.schedule.executed | Scheduled | Per schedule |
| sop.approval.reminder | Scheduled | Daily |
| telemetry.metric.threshold_exceeded | On save | Immediate |
| telemetry.energy.budget_warning | On threshold | Immediate |
| telemetry.energy.budget_exceeded | On threshold | Immediate |
| telemetry.alert.fired | On metric | Immediate |
| governance.approval.required | On ESCALATE | Immediate |
| governance.approval.expired | Scheduled | Hourly |
| governance.escalation.triggered | On ESCALATE | Immediate |
| policy.decision.evaluated | On policy eval | Immediate |
| cognition.contradiction.detected | On reasoning | Immediate |
| cognition.dissonance.detected | On reasoning | Immediate |
| cognition.root_cause.identified | On reasoning | Immediate |
| cognition.failure_mode.escalated | On reasoning | Immediate |
| sched.circuit.opened | On failure threshold | Immediate |
| sched.dlq.entry_added | On max retries | Immediate |
| sched.quota.exceeded | On threshold | Immediate |
| sched.cascade.depth_exceeded | On cascade | Immediate |
| sched.sla.violated | On deadline | Immediate |
| sched.anomaly.detected | On ML analysis | Immediate |

### 13.4 SCG Event Folder Structure

```
standards/events/
├── _base/
│   ├── priority.yaml              # Priority level definitions
│   ├── event_schema.yaml          # Base event fields
│   └── registration.yaml          # Registration model
├── security/
│   ├── auth.yaml                  # 7 events
│   ├── session.yaml               # 3 events
│   ├── access.yaml                # 3 events
│   ├── token.yaml                 # 3 events
│   └── threat.yaml                # 3 events
├── identity/
│   ├── user.yaml                  # 10 events
│   ├── role.yaml                  # 4 events
│   └── api_key.yaml               # 2 events
├── tenant/
│   ├── lifecycle.yaml             # 5 events
│   ├── quota.yaml                 # 2 events
│   ├── feature.yaml               # 2 events
│   └── domain.yaml                # 3 events
├── forms/
│   ├── schema.yaml                # 5 events
│   ├── instance.yaml              # 6 events
│   ├── draft.yaml                 # 3 events
│   ├── reflex.yaml                # 2 events
│   ├── template.yaml              # 5 events
│   ├── assignment.yaml            # 8 events
│   └── schedule.yaml              # 6 events
├── binder/
│   ├── document.yaml              # 7 events
│   ├── signature.yaml             # 2 events
│   ├── training.yaml              # 4 events
│   ├── integrity.yaml             # 2 events
│   └── review.yaml                # 2 events
├── task/
│   └── lifecycle.yaml             # 6 events
├── audit/
│   └── entry.yaml                 # 2 events
├── risk/
│   ├── lifecycle.yaml             # 8 events
│   ├── fmea.yaml                  # 4 events (RPN, level, scores)
│   ├── mitigation.yaml            # 4 events
│   ├── review.yaml                # 2 events
│   ├── assessment.yaml            # 4 events (manufacturing/safety FMEA)
│   ├── task_interop.yaml          # 5 events (risk→task)
│   └── manufacturing.yaml         # 3 events (failure mode, controls, safety)
├── governance/
│   ├── rule.yaml                  # 3 events (created, evaluated, updated)
│   ├── escalation.yaml            # 3 events (triggered, resolved, risk_alerted)
│   ├── approval.yaml              # 7 events (required, pending, signed, approved, rejected, expired, cancelled)
│   └── judgment.yaml              # 2 events (rendered, logged)
├── policy/
│   └── decision.yaml              # 3 events (evaluated, aggregated, confidence_updated)
├── sop/
│   ├── document.yaml              # 7 events
│   ├── section.yaml               # 3 events
│   ├── approval.yaml              # 4 events
│   └── export.yaml                # 3 events
├── telemetry/
│   ├── metrics.yaml               # 3 events (recorded, threshold, pipeline)
│   ├── logs.yaml                  # 3 events (created, error, integrity)
│   ├── traces.yaml                # 3 events (started, completed, error)
│   ├── energy.yaml                # 3 events (consumed, warning, exceeded)
│   └── alerts.yaml                # 2 events (fired, resolved, acknowledged)
├── cognition/
│   ├── _namespace.yaml            # Namespace definition
│   ├── session.yaml               # 4 events (started, status_changed, closed, reopened)
│   ├── graph.yaml                 # 6 events (node.added, node.updated, edge.added, etc.)
│   ├── reasoning.yaml             # 9 events (hypothesis.*, contradiction.*, root_cause.*)
│   └── confidence.yaml            # 3 events (updated, bias.detected, governance_escalated)
└── scheduler/
    ├── _namespace.yaml            # Namespace definition
    ├── task.yaml                  # 7 events (enqueued, started, completed, failed, rejected, throttled, cancelled)
    ├── worker.yaml                # 3 events (started, stopped, queue.depth_warning)
    ├── circuit.yaml               # 3 events (opened, half_opened, closed)
    ├── dlq.yaml                   # 3 events (entry_added, entry_retried, entry_discarded)
    ├── quota.yaml                 # 4 events (exceeded, cascade.depth_exceeded, confidence.decayed, sla.violated)
    ├── priority.yaml              # 4 events (recalculated, governance.approved, denied, escalated)
    ├── dag.yaml                   # 4 events (started, node_completed, node_failed, completed)
    └── ml.yaml                    # 2 events (model_updated, anomaly.detected)
```

---

## Section 14: Acceptance Criteria

### 14.1 Event Configuration Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-ECF-001 | All events follow namespace.entity.action pattern | Regex validation |
| ACC-ECF-002 | Payload schemas are valid JSON Schema | Schema validation |
| ACC-ECF-003 | Priority levels match defined enum | Enum check |
| ACC-ECF-004 | Required fields present in all payloads | Field check |
| ACC-ECF-005 | Audit flags correctly set per category | Category rules check |
| ACC-ECF-006 | Handler modules exist and importable | Import test |

### 14.2 SCG Integration Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-SCG-001 | YAML files parseable by SCG | SCG parse test |
| ACC-SCG-002 | Generated event classes match specs | Diff comparison |
| ACC-SCG-003 | Event registration generates correctly | Registration test |
| ACC-SCG-004 | Payload validation works | Validation test |
| ACC-SCG-005 | Handler bindings resolve | Handler resolution test |

### 14.3 Runtime Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-RUN-001 | Events emit with correct payload | Integration test |
| ACC-RUN-002 | Audit trail created for auditable events | Audit log check |
| ACC-RUN-003 | Priority routing works correctly | Routing test |
| ACC-RUN-004 | Reflex triggers execute on schedule | Scheduler test |

---

## Section 15: Compliance Mapping

### 15.1 SOC 2 Type II Mapping

| Control | Requirement | ECONF-001 Implementation |
|---------|-------------|--------------------------|
| CC6.1 | Logical access controls | security.access.*, identity.role.* events |
| CC6.6 | Security event logging | All security.* events with audit |
| CC6.7 | Unauthorized access detection | security.threat.*, security.access.denied |
| CC7.2 | System monitoring | audit.entry.created, system events |
| CC8.1 | Change management | binder.document.*, forms.schema.* events |

### 15.2 ISO 27001:2022 Mapping

| Control | Requirement | ECONF-001 Implementation |
|---------|-------------|--------------------------|
| A.5.15 | Access control | identity.*, security.access.* events |
| A.8.15 | Logging | All events with requires_audit: true |
| A.8.16 | Monitoring activities | All HIGH/CRITICAL priority events |
| A.12.4.1 | Event logging | Event taxonomy per namespace |

### 15.3 21 CFR Part 11 Mapping

| Requirement | ECONF-001 Implementation |
|-------------|--------------------------|
| §11.10(a) | Validation | forms.instance.validation_failed |
| §11.10(d) | Audit trails | binder.*, forms.* with audit |
| §11.10(e) | System access | security.auth.*, security.access.* |
| §11.50 | Signature manifestations | binder.signature.* events |
| §11.70 | Signature linking | binder.signature.created payload |

### 14.4 Standard Cross-References

| ECONF-001 Section | Related Standards |
|-------------------|-------------------|
| S3 (Architecture) | EVT-001, EVT-002, SCG-001 |
| S4 (Security) | SEC-001, AUD-001 |
| S5 (Identity/Tenant) | IAM-001, ORG-001 |
| S6 (Forms) | FORM-001, FORM-002 |
| S7 (Binder) | BIND-001, BIND-002 |
| S8 (Task/Audit) | TASK-001, AUD-002 |
| S9 (Risk/Governance) | RISK-002, GOV-002 |
| S11 (SOP) | SOP-001, SOP-002 |

---

## Section 16: Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-11-29 | Synara Standards Committee | Initial event configuration standard |
| 2.0.0 | 2025-11-29 | Claude (Systems Architect) | Add form template, assignment, schedule events per FORM-001 v2.0 |
| 2.1.0 | 2025-11-29 | Claude (Systems Architect) | Add project events (§8.2), task linking events, task type bindings (§8.3) per TASK-001 v1.2 |
| 2.2.0 | 2025-11-29 | Claude (Systems Architect) | Add SOP events (§11): document, section, approval, export events per SOP-001 v1.0 |
| 2.3.0 | 2025-11-29 | Claude (Systems Architect) | Add extended RISK events (§9.4-9.9): FMEA, mitigation, review, assessment, task interop, manufacturing/safety per RISK-001/002 |

### 15.1 Document Metadata

```yaml
document:
  id: ECONF-001
  title: "Event Configuration Standard"
  version: "2.3.0"
  status: approved
  classification: internal

normative_references:
  - EVT-001  # Event Taxonomy
  - EVT-002  # Event Implementation
  - SCG-001  # Code Generator
  - DAT-001  # Data Types
  - AUD-001  # Audit Standard
  - SEC-001  # Security Architecture
  - RISK-001 # Risk Conceptual
  - RISK-002 # Risk Implementation

event_count:
  security: 19
  identity: 16
  tenant: 12
  forms: 35
  binder: 17
  task: 6
  audit: 2
  risk: 30
  governance: 6
  erm: 15
  sop: 17
  total: 175

supersedes:
  - EVT-002 event definitions
  - FORM-002 event section (§4)
  - BIND-002 event section (§4)
  - TASK-002 event section
  - RISK-002 event section
  - GOV-002 event section
```

### 15.2 Implementation Checklist

- [x] Base event schema defined
- [x] Priority levels defined
- [x] Security events specified (19 events)
- [x] Identity events specified (16 events)
- [x] Tenant events specified (12 events)
- [x] Forms events specified (35 events)
- [x] Binder events specified (17 events)
- [x] Task events specified (6 events)
- [x] Audit events specified (2 events)
- [x] Risk events specified (30 events)
- [x] Governance events specified (6 events)
- [x] ERM events specified (15 events)
- [x] SOP events specified (17 events)
- [x] SCG folder structure defined
- [x] Acceptance criteria documented
- [x] Compliance mapping complete
- [x] RISK-001/002 integration complete

---

*End of ECONF-001 Event Configuration Standard*
