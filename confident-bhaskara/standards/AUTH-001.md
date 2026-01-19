⟡ **AUTH-001: AUTHENTICATION STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-26
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- SEC-001 ≥ 2.0 (Security Architecture - Governance Pipeline §5)
- SEC-002 ≥ 1.0 (Security Controls - Access Control §4)
- SBL-001 ≥ 1.0 (Biological Layering - Layer 1 Gateway §6.1)
- EVT-001 ≥ 1.0 (Event Taxonomy - Authentication Events §4)
- DAT-001 ≥ 1.0 (Data Management - Credential Classification §5)
- ORG-001 ≥ 1.0 (Organizational Hierarchy - Domain Identity §10)
- CGS-1001 ≥ 2025-RC3 (Cognitive Governance - Security Rules §4)
- ISO 27001:2022 A.9.2 (User Access Management)
- NIST SP 800-63B (Digital Identity Guidelines - Authentication)
**Machine-Readable:** AUTH-001.yaml
**Related Standards:**
- SEC-001 ≥ 2.0 (Security Architecture - Authentication Integration)
- SEC-002 ≥ 1.0 (Security Operations - Session Management)
- IAM-001 ≥ 1.0 (Identity & Access Management - Role Assignment)
- ORG-001 ≥ 1.0 (Organizational Hierarchy - Domain Identity)
- CLI-001 ≥ 1.2 (CLI Standard - User Provisioning Commands)
- ENC-001 ≥ 1.0 (Encryption - Credential Protection)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

<!-- begin: informative -->

AUTH-001 defines the **Authentication Standard** for Synara—a comprehensive framework for identity verification where authentication decisions flow through the cognitive governance pipeline (SEC-001 §5) before granting access.

<!-- end: informative -->

<!-- begin: normative -->

This standard establishes:
- **Authentication Architecture** integrated with SBL-001 Layer 1 gateway (§4)
- **Credential Management** for passwords, MFA, API keys, and tokens (§5)
- **Session Lifecycle** with sliding window, rotation, and revocation (§6)
- **Token Architecture** for JWT and refresh token patterns (§7)
- **Starter Reflexes** for automated authentication security (§8)

**Relationship to Security Standards:**

<!-- table: integration-mapping -->
| Standard | Focus | AUTH-001 Integration |
|----------|-------|---------------------|
| **SEC-001** | Architecture & Governance | Authentication as governance rule evaluation |
| **SEC-002** | Controls & Compliance | Authentication control implementation |
| **AUTH-001** | Authentication | Identity verification mechanisms (this standard) |

**Core Principle:**

> Authentication is a cognitive function. Every credential verification flows through Layer 2 governance before granting access. Failed attempts are learning opportunities for Bayesian threat detection.

<!-- end: normative -->

### **1.2 Scope**

**Applies to:**
- All user authentication (login, session, MFA)
- All API authentication (JWT, API keys, OAuth)
- All service-to-service authentication (mTLS, service tokens)
- All session management operations
- All credential lifecycle operations

**Does NOT apply to:**
- Authorization/RBAC (see SEC-002 §4.4)
- Network security (see SEC-002 §8)
- Audit logging (see AUD-001)
- Tenant isolation (see SEC-001 §9.3)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Standard | Section | Requirement | AUTH-001 Implementation |
|----------|---------|-------------|------------------------|
| **SEC-001** | §5.2 | Layer 2 Security Evaluation | Authentication rules at Layer 2 |
| **SEC-001** | §6 | Security Governance Rules | sec-auth-* rule classification |
| **SEC-002** | §4.1 | Authentication Controls | Control implementation |
| **SEC-002** | §4.3 | Session Management | Session lifecycle |
| **SBL-001** | §6.1 | Hypothalamus Gateway | Token extraction at Layer 1 |
| **EVT-001** | §4 | Event Taxonomy | identity.* event namespace |
| **DAT-001** | §5 | Data Classification | Credential classification: RESTRICTED |
| **ORG-001** | §10 | IAM Integration | Domain-linked identity |

<!-- end: normative -->

### **2.2 External Standards**

<!-- begin: normative -->

**ISO 27001:2022 - Information Security Management**
- A.9.2.1 User Registration/De-registration
- A.9.2.4 Management of Secret Authentication Information
- A.9.3.1 Use of Secret Authentication Information
- A.9.4.2 Secure Log-on Procedures

**NIST SP 800-63B - Digital Identity Guidelines**
- §4 Authenticator Assurance Levels (AAL1, AAL2, AAL3)
- §5 Authenticator and Verifier Requirements
- §6 Session Management

**OWASP Authentication Cheat Sheet**
- Password storage, session management, MFA implementation

<!-- end: normative -->

---

## **3. TERMINOLOGY**

### **3.1 Core Authentication Terms**

<!-- begin: normative -->

**Principal**
- Entity requesting authentication (user, service, system). Identified by `principal_id` after successful authentication.

**Credential**
- Secret information used to verify identity. Types: password, MFA token, API key, certificate.

**Authentication Factor**
- Category of credential. Something you know (password), something you have (MFA device), something you are (biometric).

**Multi-Factor Authentication (MFA)**
- Requiring two or more authentication factors for access. MANDATORY for privileged operations per SEC-002 §4.1.

**Session**
- Time-bounded authenticated state. Created after successful authentication, invalidated on timeout or revocation.

**Token**
- Cryptographic proof of authentication. Types: JWT (access), refresh token, API key.

<!-- end: normative -->

### **3.2 Authentication Flow Terms**

<!-- begin: normative -->

**Authentication Attempt**
- Event triggered when principal submits credentials. Event: `identity.auth.attempt`.

**Authentication Result**
- Governance judgment (ALLOW/BLOCK) from Layer 2 evaluation of authentication attempt.

**Credential Stuffing**
- Attack using leaked credentials from other breaches. Detected by sec-auth-005 governance rule.

**Brute Force Attack**
- Repeated authentication attempts to guess credentials. Blocked by sec-auth-001 after threshold.

**Session Hijacking**
- Attack where valid session is stolen. Detected by IP/device fingerprint changes (sec-session-002).

<!-- end: normative -->

---

## **4. AUTHENTICATION ARCHITECTURE**

### **4.1 SBL-001 Integration**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Authentication flows through SBL-001 10-layer pipeline:**

<!-- diagram: architecture | standards: AUTH-001, SBL-001 -->
```
┌─────────────────────────────────────────────────────────────┐
│ LAYER 1: HYPOTHALAMUS (Gateway)                             │
│ ⚡ TOKEN EXTRACTION                                         │
│ - Extract JWT from Authorization header                     │
│ - Extract session_id from cookie                            │
│ - Extract API key from X-API-Key header                     │
│ - Generate correlation_id for tracing                       │
│ - Create identity.auth.attempt event                        │
└────────────────────────┬────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ LAYER 2: GOVERNANCE (Authentication Rules)                  │
│ ⚡ CRITICAL AUTHENTICATION LAYER                            │
│ - Evaluate sec-auth-* governance rules                      │
│ - Check failed attempt thresholds (sec-auth-001)            │
│ - Verify MFA requirement (sec-auth-002)                     │
│ - Check IP blacklist (sec-auth-003)                         │
│ - Detect credential stuffing (sec-auth-005)                 │
│ - Render judgment: ALLOW / BLOCK                            │
└────────────────────────┬────────────────────────────────────┘
                         ↓ (if ALLOW)
┌─────────────────────────────────────────────────────────────┐
│ LAYER 7: EXECUTOR (Credential Verification)                 │
│ - Verify password hash (bcrypt, Argon2)                     │
│ - Validate MFA token (TOTP, WebAuthn)                       │
│ - Create session record                                     │
│ - Generate JWT + refresh token                              │
└────────────────────────┬────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ LAYER 9: MEMORY (Audit Trail)                               │
│ - Log identity.auth.success or identity.auth.failure        │
│ - Update failed attempt counters                            │
│ - Store session in CTG for lineage                          │
└─────────────────────────────────────────────────────────────┘
```

<!-- end: normative -->

### **4.2 Authentication Event Flow**

<!-- begin: normative -->

**Event Taxonomy (EVT-001 compliant):**

<!-- table: type-enumeration -->
| Event | Description | Trigger |
|-------|-------------|---------|
| `identity.auth.attempt` | Authentication initiated | Credentials submitted |
| `identity.auth.success` | Authentication succeeded | Valid credentials |
| `identity.auth.failure` | Authentication failed | Invalid credentials |
| `identity.auth.blocked` | Authentication blocked | Governance BLOCK judgment |
| `identity.session.created` | Session established | Post-authentication |
| `identity.session.expired` | Session timeout | Inactivity or absolute timeout |
| `identity.session.revoked` | Session terminated | Logout or admin action |
| `identity.mfa.required` | MFA challenge issued | MFA policy triggered |
| `identity.mfa.verified` | MFA challenge passed | Valid MFA token |

<!-- end: normative -->

### **4.3 Domain-Linked Identity**

<!-- begin: normative -->

**Integration with ORG-001 Organizational Hierarchy:**

After successful authentication, identity context MUST include domain membership per SEC-001 §9.8.3:

```python
# Compliance: AUTH-001 §4.3, SEC-001 §9.8.3, ORG-001 §10.2
@dataclass(frozen=True)
class AuthenticatedIdentity:
    """
    Immutable identity context post-authentication.

    Cross-references:
    - AUTH-001 §4.3 - Domain-Linked Identity
    - SEC-001 §9.8.3 - Domain-Linked Identity Propagation
    - ORG-001 §10.2 - Permission Inheritance
    """
    user_id: UUID
    tenant_id: UUID
    session_id: UUID
    primary_domain_id: UUID | None
    domain_paths: FrozenSet[str]  # ORG-001 materialized paths
    effective_permissions: FrozenSet[str]
    authentication_method: str  # password, mfa, api_key, sso
    authenticated_at: datetime

    def can_access_domain(self, target_domain: 'OrgDomain') -> bool:
        """Check if identity has access to target domain."""
        for user_path in self.domain_paths:
            if target_domain.path.startswith(user_path):
                return True
        return False
```

<!-- end: normative -->

---

## **5. CREDENTIAL MANAGEMENT**

### **5.1 Password Requirements**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Password Policy (NIST SP 800-63B compliant):**

<!-- table: type-enumeration -->
| Requirement | Value | Enforcement |
|-------------|-------|-------------|
| **Minimum length** | 12 characters | Validation |
| **Maximum length** | 128 characters | Validation |
| **Complexity** | No forced special chars (NIST) | Configurable |
| **Breach check** | HaveIBeenPwned API | Registration/change |
| **History** | No reuse of last 12 passwords | Database |
| **Hashing** | Argon2id (memory: 64MB, iterations: 3) | Storage |

**Password Governance Rules:**

```json
{
  "id": "sec-auth-004",
  "name": "Enforce password policy",
  "trigger_event": "identity.password.set",
  "condition": {
    "or": [
      {"<": [{"var": "event.password_length"}, 12]},
      {"==": [{"var": "event.in_breach_database"}, true]},
      {"==": [{"var": "event.in_password_history"}, true]}
    ]
  },
  "judgment": "BLOCK",
  "classification": "security.authentication"
}
```

<!-- end: normative -->

### **5.2 Multi-Factor Authentication**

<!-- begin: normative -->
<!-- rule: mandatory -->

**MFA Requirements:**

<!-- table: type-enumeration -->
| Method | AAL Level | Priority | Implementation |
|--------|-----------|----------|----------------|
| **WebAuthn/FIDO2** | AAL3 | Primary | Hardware keys, passkeys |
| **TOTP** | AAL2 | Secondary | Authenticator apps |
| **SMS OTP** | AAL1 | Fallback only | Legacy support |
| **Email OTP** | AAL1 | Recovery only | Account recovery |

**MFA Governance Rule:**

```json
{
  "id": "sec-auth-002",
  "name": "Require MFA for privileged operations",
  "trigger_event": "identity.auth.attempt",
  "condition": {
    "and": [
      {"in": [{"var": "event.requested_role"}, ["admin", "superuser", "security"]]},
      {"!=": [{"var": "event.mfa_verified"}, true]}
    ]
  },
  "judgment": "BLOCK",
  "classification": "security.authentication",
  "next_emission": {
    "event": "identity.mfa.required",
    "payload": {"user_id": "{{event.user_id}}", "reason": "privileged_access"}
  }
}
```

<!-- end: normative -->

### **5.3 API Key Management**

<!-- begin: normative -->
<!-- rule: mandatory -->

**API Key Specifications:**

<!-- table: type-enumeration -->
| Property | Value | Rationale |
|----------|-------|-----------|
| **Format** | `syn_[env]_[32-char-random]` | Identifiable prefix |
| **Entropy** | 256 bits | Cryptographic strength |
| **Storage** | SHA-256 hash only | Never store plaintext |
| **Rotation** | 90 days mandatory | SEC-002 §5.3 |
| **Scope** | Tenant + permission set | Least privilege |
| **Rate limit** | 1000 req/min default | Per-key throttling |

**API Key Structure:**

```python
# Compliance: AUTH-001 §5.3
class APIKey(TenantIsolatedModel):
    """
    API key for programmatic access.

    Cross-references:
    - AUTH-001 §5.3 - API Key Management
    - SEC-002 §4.1 - Authentication Controls
    - DAT-001 §5 - Data Classification (RESTRICTED)
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.UUIDField(db_index=True)
    name = models.CharField(max_length=100)
    key_hash = models.CharField(max_length=64)  # SHA-256 hash
    prefix = models.CharField(max_length=16)    # First 8 chars for identification
    permissions = models.JSONField(default=list)
    rate_limit = models.IntegerField(default=1000)
    expires_at = models.DateTimeField()
    last_used_at = models.DateTimeField(null=True)
    created_by = models.ForeignKey('User', on_delete=models.PROTECT)
    is_active = models.BooleanField(default=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant_id', 'prefix']),
            models.Index(fields=['tenant_id', 'is_active', 'expires_at']),
        ]
```

<!-- end: normative -->

---

## **6. SESSION MANAGEMENT**

### **6.1 Session Lifecycle**

<!-- begin: normative -->
<!-- rule: mandatory -->

**Session Parameters:**

<!-- table: type-enumeration -->
| Parameter | Value | Enforcement |
|-----------|-------|-------------|
| **Absolute timeout** | 8 hours | Hard expiry |
| **Idle timeout** | 30 minutes | Sliding window |
| **Token rotation** | Every 2 hours | Refresh mechanism |
| **Concurrent limit** | 3 sessions | Per user |
| **Storage** | Redis (encrypted) | Session backend |

**Session Model:**

```python
# Compliance: AUTH-001 §6.1, SEC-002 §4.3
class Session(TenantIsolatedModel):
    """
    Authenticated session with sliding window timeout.

    Cross-references:
    - AUTH-001 §6.1 - Session Lifecycle
    - SEC-002 §4.3 - Session Management
    - SEC-001 §9.7 - Cache Security (tenant-prefixed Redis keys)
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.UUIDField(db_index=True)
    user_id = models.UUIDField(db_index=True)
    device_fingerprint = models.CharField(max_length=64)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    revoked_at = models.DateTimeField(null=True)
    revoked_reason = models.CharField(max_length=50, null=True)

    @property
    def is_expired(self) -> bool:
        return timezone.now() > self.expires_at

    @property
    def is_idle_timeout(self) -> bool:
        idle_limit = timezone.now() - timedelta(minutes=30)
        return self.last_activity_at < idle_limit
```

<!-- end: normative -->

### **6.2 Session Security Controls**

<!-- begin: normative -->

**Session Governance Rules:**

<!-- table: type-enumeration -->
| Rule ID | Name | Condition | Action |
|---------|------|-----------|--------|
| `sec-session-001` | Idle timeout | 30 min inactivity | Invalidate |
| `sec-session-002` | Session hijacking | IP change mid-session | Invalidate + alert |
| `sec-session-003` | Password change | Password updated | Invalidate all |
| `sec-session-004` | Concurrent limit | >3 active sessions | Block new |

**Session Hijacking Detection:**

```json
{
  "id": "sec-session-002",
  "name": "Detect session hijacking",
  "trigger_event": "identity.session.activity",
  "condition": {
    "!=": [
      {"var": "event.current_ip"},
      {"var": "session.original_ip"}
    ]
  },
  "judgment": "BLOCK",
  "classification": "security.authentication",
  "next_emission": {
    "event": "security.incident.session_hijack",
    "payload": {
      "session_id": "{{event.session_id}}",
      "original_ip": "{{session.original_ip}}",
      "current_ip": "{{event.current_ip}}",
      "severity": "high"
    }
  }
}
```

<!-- end: normative -->

---

## **7. TOKEN ARCHITECTURE**

### **7.1 JWT Structure**

<!-- begin: normative -->
<!-- rule: mandatory -->

**JWT Claims (RFC 7519 compliant):**

```json
{
  "header": {
    "alg": "RS256",
    "typ": "JWT",
    "kid": "key-id-for-rotation"
  },
  "payload": {
    "iss": "synara.io",
    "sub": "user-uuid",
    "aud": "synara-api",
    "exp": 1700000000,
    "iat": 1699996400,
    "jti": "unique-token-id",
    "tenant_id": "tenant-uuid",
    "session_id": "session-uuid",
    "primary_domain_id": "domain-uuid",
    "roles": ["user", "editor"],
    "permissions": ["read:documents", "write:documents"]
  }
}
```

**JWT Configuration:**

<!-- table: type-enumeration -->
| Property | Value | Rationale |
|----------|-------|-----------|
| **Algorithm** | RS256 | Asymmetric for verification |
| **Access token TTL** | 15 minutes | Short-lived |
| **Refresh token TTL** | 7 days | Long-lived, rotatable |
| **Key rotation** | 30 days | Via KMS |
| **Signing key** | RSA 2048-bit minimum | NIST recommendation |

<!-- end: normative -->

### **7.2 Token Refresh Flow**

<!-- begin: normative -->

**Refresh Token Pattern:**

```
1. Client presents expired access token + valid refresh token
2. Layer 1 extracts tokens, creates identity.token.refresh event
3. Layer 2 evaluates sec-auth-* rules for refresh
4. If ALLOW:
   - Validate refresh token signature and expiry
   - Check refresh token not revoked
   - Generate new access token + rotate refresh token
   - Invalidate old refresh token (one-time use)
5. Return new token pair
```

**Refresh Token Security:**

- Refresh tokens are single-use (rotation on each refresh)
- Stored hashed in database with family ID for revocation
- IP binding optional (configurable per tenant)
- Device binding via fingerprint

<!-- end: normative -->

---

## **8. STARTER REFLEXES**

### **8.1 Authentication Security Reflexes**

<!-- begin: normative -->

The following reflexes ship with AUTH-001 for automated authentication security:

**RF-001: Failed Login Alert**

```yaml
# reflex: auth_failed_login_alert
trigger:
  event: identity.auth.failure
  conditions:
    - field: payload.failed_attempts_last_hour
      op: gte
      value: 3
action:
  primitive: notification.send
  payload_template:
    channel: security
    severity: warning
    message: "Multiple failed login attempts for user {{ event.payload.username }}"
    user_id: "{{ event.payload.user_id }}"
    ip_address: "{{ event.payload.ip_address }}"
cascade:
  - security.alert.login_failures
confidence: 0.90
```

**RF-002: Account Lockout Handler**

```yaml
# reflex: auth_account_lockout
trigger:
  event: identity.auth.blocked
  conditions:
    - field: payload.block_reason
      op: eq
      value: brute_force
action:
  primitive: identity.lock_account
  payload_template:
    user_id: "{{ event.payload.user_id }}"
    duration_minutes: 30
    reason: "Automated lockout: brute force protection"
cascade:
  - identity.account.locked
  - notification.security_team
confidence: 0.95
```

**RF-003: Session Revocation on Password Change**

```yaml
# reflex: auth_password_change_session_revoke
trigger:
  event: identity.password.changed
action:
  primitive: identity.revoke_all_sessions
  payload_template:
    user_id: "{{ event.payload.user_id }}"
    except_session_id: "{{ event.payload.current_session_id }}"
    reason: "Password change - security policy"
cascade:
  - identity.session.bulk_revoked
confidence: 0.99
```

**RF-004: Suspicious IP Monitor**

```yaml
# reflex: auth_suspicious_ip_monitor
trigger:
  event: identity.auth.attempt
  conditions:
    - field: payload.ip_reputation_score
      op: lt
      value: 0.5
action:
  primitive: security.flag_suspicious
  payload_template:
    ip_address: "{{ event.payload.ip_address }}"
    user_id: "{{ event.payload.user_id }}"
    reason: "Low IP reputation score"
cascade:
  - security.review.suspicious_login
confidence: 0.85
```

**RF-005: MFA Enrollment Reminder**

```yaml
# reflex: auth_mfa_enrollment_reminder
trigger:
  event: identity.auth.success
  conditions:
    - field: payload.mfa_enabled
      op: eq
      value: false
    - field: payload.login_count
      op: gte
      value: 5
action:
  primitive: notification.send
  payload_template:
    channel: email
    template: mfa_enrollment_reminder
    user_id: "{{ event.payload.user_id }}"
cascade:
  - identity.mfa.reminder_sent
confidence: 0.90
governance_category: operational
```

<!-- end: normative -->

---

## **9. ANTI-PATTERNS**

### **9.1 Plaintext Credential Storage**

<!-- begin: normative -->
<!-- rule: prohibited -->

**FORBIDDEN: Storing credentials in plaintext**

```python
# WRONG - Password stored as plaintext
class User(models.Model):
    password = models.CharField(max_length=128)  # NEVER!
```

✅ **CORRECT: Hashed credential storage**

```python
# RIGHT - Password hashed with Argon2id
from django.contrib.auth.hashers import make_password, check_password

class User(models.Model):
    password_hash = models.CharField(max_length=256)

    def set_password(self, raw_password: str):
        self.password_hash = make_password(raw_password, hasher='argon2')
```

**Enforcement:** Pre-commit hook scans for plaintext password fields.

<!-- end: normative -->

### **9.2 Session Token in URL**

<!-- begin: normative -->
<!-- rule: prohibited -->

**FORBIDDEN: Session tokens in URLs**

```python
# WRONG - Token exposed in URL, logs, referrer headers
def get_document(request):
    token = request.GET.get('session_token')  # NEVER!
```

✅ **CORRECT: Tokens in headers only**

```python
# RIGHT - Token in Authorization header
def get_document(request):
    token = request.headers.get('Authorization')  # Bearer token
```

**Why:** URLs logged in proxies, browser history, analytics. Violates OWASP guidelines.

<!-- end: normative -->

### **9.3 Timing Attack Vulnerability**

<!-- begin: normative -->
<!-- rule: prohibited -->

**FORBIDDEN: Early return on username check**

```python
# WRONG - Timing reveals valid usernames
def authenticate(username, password):
    user = User.objects.filter(username=username).first()
    if not user:
        return None  # Fast return - attacker knows username invalid
    if not check_password(password, user.password_hash):
        return None
```

✅ **CORRECT: Constant-time authentication**

```python
# RIGHT - Same time regardless of username validity
def authenticate(username, password):
    user = User.objects.filter(username=username).first()
    if not user:
        # Fake hash check to maintain timing
        check_password(password, DUMMY_HASH)
        return None
    if not check_password(password, user.password_hash):
        return None
    return user
```

**Enforcement:** Security testing validates constant-time responses.

<!-- end: normative -->

### **9.4 Missing Rate Limiting**

<!-- begin: normative -->
<!-- rule: prohibited -->

**FORBIDDEN: Unlimited authentication attempts**

```python
# WRONG - No rate limiting, enables brute force
@api_view(['POST'])
def login(request):
    user = authenticate(request.data['username'], request.data['password'])
```

✅ **CORRECT: Governance-enforced rate limiting**

```python
# RIGHT - sec-auth-001 governance rule enforces limits
@api_view(['POST'])
def login(request):
    # Layer 2 governance evaluates sec-auth-001 before reaching here
    # If blocked, request never reaches this code
    user = authenticate(request.data['username'], request.data['password'])
```

**Why:** Brute force protection via sec-auth-001 at Layer 2 governance.

<!-- end: normative -->

### **9.5 Missing Endpoint Authentication**

<!-- begin: normative -->
<!-- rule: prohibited -->

**FORBIDDEN: API endpoints without authentication decorators**

```python
# WRONG - Unauthenticated file upload endpoint
@csrf_exempt
@require_http_methods(["POST"])
def upload_file(request):  # NO AUTHENTICATION!
    file = request.FILES.get("file")
    # Critical: Anyone can upload files!
```

✅ **CORRECT: All data-modifying endpoints require authentication**

```python
# RIGHT - Authentication required before file upload
@csrf_exempt
@require_http_methods(["POST"])
@login_required  # Or DRF's IsAuthenticated
def upload_file(request):
    file = request.FILES.get("file")
    # Only authenticated users can upload
```

**Exceptions (require explicit documentation):**
- Health check endpoints (`/health/liveness`, `/health/readiness`)
- Federation endpoints with HMAC signature verification
- OAuth callback endpoints

**Enforcement:**
- Code review checklist includes authentication decorator verification
- Static analysis scans for `@csrf_exempt` without `@login_required`
- All new endpoints require authentication by default

**Compliance:** CWE-306 (Missing Authentication for Critical Function)

<!-- end: normative -->

---

## **10. ACCEPTANCE CRITERIA**

### **10.1 Implementation Completeness**

<!-- begin: normative -->

AUTH-001 compliance is **complete** when:

<!-- table: acceptance-criteria -->
| Criterion | Metric | Validation Method |
|-----------|--------|-------------------|
| **Governance Rules** | All sec-auth-* rules active | GovernanceRule query |
| **Password Hashing** | Argon2id for all passwords | Configuration audit |
| **MFA Support** | WebAuthn + TOTP operational | Feature test |
| **Session Management** | Redis with tenant-prefixed keys | Cache audit |
| **Token Architecture** | RS256 JWT with rotation | Token validation test |
| **API Key Management** | 90-day rotation enforced | Expiry monitoring |
| **Starter Reflexes** | All 5 reflexes deployed | Reflex inventory |

<!-- end: normative -->

### **10.2 Quality Gates**

<!-- begin: normative -->

<!-- table: acceptance-criteria -->
| Gate | Requirement | Evidence |
|------|-------------|----------|
| **Security Test Coverage** | ≥95% for authentication | pytest --cov |
| **Brute Force Protection** | Block after 5 attempts | sec-auth-001 test |
| **MFA Enforcement** | 100% for privileged | sec-auth-002 test |
| **Session Hijacking Detection** | IP change detected | sec-session-002 test |
| **Credential Breach Check** | HaveIBeenPwned integration | API test |

<!-- end: normative -->

---

## **11. COMPLIANCE MAPPING**

### **11.1 ISO 27001:2022**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Control | Requirement | AUTH-001 Implementation |
|---------|-------------|------------------------|
| A.9.2.1 | User Registration | §5.1 password policy |
| A.9.2.4 | Secret Authentication Info | §5.1-5.3 credential management |
| A.9.3.1 | Use of Secret Auth Info | §5.2 MFA, §7 tokens |
| A.9.4.2 | Secure Log-on Procedures | §4 authentication architecture |
| A.9.4.3 | Password Management | §5.1 password requirements |

<!-- end: normative -->

### **11.2 NIST SP 800-63B**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Section | Requirement | AUTH-001 Implementation |
|---------|-------------|------------------------|
| §4.1 | AAL1 Requirements | §5.1 password policy |
| §4.2 | AAL2 Requirements | §5.2 MFA (TOTP) |
| §4.3 | AAL3 Requirements | §5.2 MFA (WebAuthn) |
| §5.1 | Memorized Secrets | §5.1 password requirements |
| §6 | Session Management | §6 session lifecycle |

<!-- end: normative -->

### **11.3 SOC 2 (2023 TSC)**

<!-- begin: normative -->

<!-- table: compliance-mapping -->
| Criteria | Requirement | AUTH-001 Implementation |
|----------|-------------|------------------------|
| CC6.1 | Logical Access | §4 authentication architecture |
| CC6.3 | Auth Mechanisms | §5 credential management |
| CC6.7 | Access Removal | §6.2 session revocation |

<!-- end: normative -->

---

## **END OF AUTH-001**

**Document Status:** APPROVED
**Next Review Date:** 2026-05-26

**Related Standards:**
- SEC-001: Security Architecture & Governance
- SEC-002: Security Controls & Compliance
- ORG-001: Organizational Hierarchy (Domain-Linked Identity)
- AUD-001: Audit Logging (Authentication Events)

⟡ S Y N A R A / authentication as cognitive function
