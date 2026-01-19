# CONFIG-001: System Configuration Standard

**Version:** 1.0.0
**Status:** APPROVED
**Author:** Claude_doc_mgr
**Date:** 2025-12-14
**Approved:** 2025-12-14
**Process:** PROC-FTR-001

---

## 1. Overview

### 1.1 Purpose

This standard defines the architecture, data models, and integration patterns for domain-level visibility and access control configuration in the Synara OS.

### 1.2 Scope

This standard covers:
- Domain visibility scopes and their semantics
- Marketplace access control modes
- Configuration inheritance patterns
- VisibilityService integration patterns
- Superuser bypass behavior

### 1.3 Definitions

| Term | Definition |
|------|------------|
| **Visibility Scope** | Defines what content users in a domain can see |
| **Access Mode** | Defines how marketplace app access is determined |
| **Effective Config** | Computed configuration after inheritance resolution |
| **Superuser Bypass** | Allows superusers to override visibility restrictions |

### 1.4 References

- **SDK-001 §3**: SynaraEntity base model
- **DAT-001 §5**: Audit fields
- **DAT-001 §9**: Soft delete
- **SEC-001 §5.2**: Tenant isolation
- **ORG-001 §3**: OrgDomain model

---

## 2. Architecture

### 2.1 Layer Placement

The System Configuration module resides in **L2 - Supporting Systems**.

```
L4 - Applications
    └── syn/ui (Admin UI, consumers)

L2 - Supporting Systems
    └── syn/config (THIS MODULE)
    └── syn/org (OrgDomain dependency)

L1 - Kernel
    └── syn/core (SynaraEntity base)
```

### 2.2 Module Structure

```
syn/config/
├── __init__.py
├── apps.py
├── models.py          # Data models
├── services.py        # VisibilityService
├── serializers.py     # DRF serializers
├── views.py           # API views
├── urls.py
├── admin.py
└── migrations/
```

### 2.3 Dependencies

| Dependency | Type | Purpose |
|------------|------|---------|
| syn/core | Inheritance | SynaraEntity base class |
| syn/org | FK Reference | OrgDomain model |

---

## 3. Data Models

### 3.1 TenantSystemConfig

Tenant-wide default configuration. One per tenant.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| default_visibility_scope | CharField | descendants | Default scope for new domains |
| default_marketplace_access | CharField | all_installed | Default access mode |
| superuser_sees_all | BooleanField | True | Superuser bypass for visibility |
| superuser_bypass_marketplace | BooleanField | True | Superuser bypass for apps |
| enforce_inheritance | BooleanField | True | Enforce parent-child inheritance |
| allow_override | BooleanField | True | Allow child override |

### 3.2 OrgDomainVisibilityConfig

Per-domain visibility and access configuration. One-to-one with OrgDomain.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| org_domain | OneToOneField | - | FK to OrgDomain |
| visibility_scope | CharField | descendants | What content users can see |
| marketplace_purchase_enabled | BooleanField | False | Can purchase apps |
| marketplace_access_mode | CharField | assigned_only | How app access determined |
| inherits_from_parent | BooleanField | True | Inherit from parent domain |
| override_parent | BooleanField | False | Override parent completely |
| effective_config | JSONField | {} | Cached effective configuration |

### 3.3 OrgDomainFeatureAccess

Per-feature access rules for fine-grained control.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| visibility_config | ForeignKey | - | Parent config |
| feature_key | CharField | - | Feature identifier |
| access_level | CharField | none | full/read_only/none |
| conditions | JSONField | {} | ABAC conditions |
| expires_at | DateTimeField | null | Expiration date |

---

## 4. Visibility Scopes

### 4.1 Scope Values

| Scope | Description | Use Case |
|-------|-------------|----------|
| `all` | See all tenant content | Executive leadership |
| `descendants` | See own domain + children | Department heads |
| `self_only` | See only own domain | Individual contributors |
| `assigned` | See only assigned content | Contractors |

### 4.2 Scope Evaluation

```python
def evaluate_scope(user_domain, content_domain, scope):
    if scope == "all":
        return True
    elif scope == "descendants":
        return content_domain.is_descendant_of(user_domain)
    elif scope == "self_only":
        return content_domain.id == user_domain.id
    elif scope == "assigned":
        return is_explicitly_assigned(user, content)
```

---

## 5. Marketplace Access Modes

### 5.1 Mode Values

| Mode | Description | Use Case |
|------|-------------|----------|
| `all_installed` | Access all installed apps | Default for trusted domains |
| `assigned_only` | Access assigned apps only | Restricted domains |
| `none` | No marketplace access | External contractors |

### 5.2 Mode Evaluation

```python
def evaluate_app_access(user_domain, app_key, mode):
    if mode == "all_installed":
        return is_app_installed(app_key)
    elif mode == "assigned_only":
        return is_app_assigned_to_domain(app_key, user_domain)
    elif mode == "none":
        return False
```

---

## 6. Configuration Inheritance

### 6.1 Inheritance Rules

1. **Default**: Child domains inherit from parent (`inherits_from_parent=True`)
2. **Override**: Child can override parent (`override_parent=True`)
3. **Merge**: Without override, child settings take precedence where specified

### 6.2 Inheritance Chain

```
TenantSystemConfig (defaults)
         │
         ▼
Root OrgDomain Config (if exists)
         │
         ▼
Child OrgDomain Config (if exists)
         │
         ▼
effective_config (computed result)
```

### 6.3 Computation Algorithm

```python
def compute_effective_config(self):
    if not self.inherits_from_parent or self.override_parent:
        return own_settings()

    parent_domain = self.org_domain.parent
    if parent_domain and parent_domain.visibility_config:
        parent_config = parent_domain.visibility_config.compute_effective_config()
        return merge(parent_config, own_settings())

    return own_settings()
```

---

## 7. Service Interface

### 7.1 VisibilityService

Primary integration point for consumers.

```python
from syn.config.services import VisibilityService

# Check if user can see content
result = VisibilityService.can_see_content(user, content_domain)
if result.allowed:
    # Show content
else:
    # Hide content, log result.reason

# Check if user can access app
result = VisibilityService.can_access_app(user, "analytics")

# Check if user can purchase
result = VisibilityService.can_purchase_marketplace_app(user)
```

### 7.2 VisibilityCheckResult

Return type for all service methods.

```python
@dataclass
class VisibilityCheckResult:
    allowed: bool
    reason: str
    effective_scope: Optional[str] = None
    config_source: Optional[str] = None
    is_superuser_bypass: bool = False

    def __bool__(self):
        return self.allowed
```

### 7.3 Convenience Functions

For simple boolean checks:

```python
from syn.config.services import (
    can_user_see_content,
    can_user_access_app,
    can_user_purchase_app,
)

if can_user_see_content(user, domain):
    # ...
```

---

## 8. Integration Patterns

### 8.1 Content Filtering

```python
# In a list view
from syn.config.services import can_user_see_content

visible_items = [
    item for item in all_items
    if can_user_see_content(request.user, item.org_domain)
]
```

### 8.2 App Access Gate

```python
# In an app view
from syn.config.services import VisibilityService

def app_view(request, app_key):
    result = VisibilityService.can_access_app(request.user, app_key)
    if not result.allowed:
        return HttpResponseForbidden(result.reason)
    # Continue with app logic
```

### 8.3 Purchase Gate

```python
# In marketplace purchase view
from syn.config.services import can_user_purchase_app

def purchase_view(request, app_id):
    if not can_user_purchase_app(request.user):
        return HttpResponseForbidden("Purchase not allowed")
    # Continue with purchase
```

---

## 9. Security

### 9.1 Admin Access

- **Requirement**: System Config UI accessible only to superusers
- **Enforcement**: View dispatch() checks `is_superuser`
- **Standard**: SEC-001 §3

### 9.2 Tenant Isolation

- **Requirement**: All configs scoped by tenant_id
- **Enforcement**: All queries filter by `tenant_id`
- **Standard**: SEC-001 §5.2

### 9.3 Superuser Bypass

- **Requirement**: Superusers can override visibility restrictions
- **Default**: Enabled (`superuser_sees_all=True`)
- **Configuration**: Configurable via TenantSystemConfig

### 9.4 Audit Trail

- **Requirement**: All changes logged
- **Implementation**: SynaraEntity audit fields
- **Standard**: DAT-001 §5

---

## 10. Compliance

### 10.1 Standards Compliance Matrix

| Standard | Section | Compliance |
|----------|---------|------------|
| SDK-001 | §3 | All models inherit SynaraEntity |
| DAT-001 | §5 | Audit fields via inheritance |
| DAT-001 | §9 | Soft delete via is_deleted |
| SEC-001 | §5.2 | Tenant isolation via tenant_id |
| API-001 | §3 | RESTful API design |
| UIX-001 | §5 | Admin UI patterns |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-12-14 | Claude_doc_mgr | Initial draft |

---

*Standard: CONFIG-001 v1.0.0 - APPROVED*
