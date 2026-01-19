⟡ **ERR-001: ERROR HANDLING AND RECOVERY STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-18
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- SBL-001 ≥ 1.0 (Biological Layering - Error Propagation)
- API-001 ≥ 1.0 (REST API Design - Error Response Formats §9)
- EVT-001 ≥ 1.0 (Event Taxonomy - Error Events)
- AUD-001 ≥ 1.0 (Audit Logging - Error Tracking)
- SEC-001 ≥ 1.0 (Security Architecture - Information Disclosure)
- DOC-001 ≥ 2.2 (Documentation Structure - Mandatory Sections §4.1, Machine Readability §5.2, Formatting §7)
- ISO 9001:2015 §10.1 (Nonconformity and Corrective Action)
- ISO 27001:2022 A.12.6.1 (Management of Technical Vulnerabilities)
**Machine-Readable:** ERR-001.yaml

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

ERR-001 defines the **Error Handling and Recovery Standard** for Synara—a comprehensive framework for detecting, classifying, handling, and recovering from errors across all system layers in a consistent, secure, and auditable manner.

This standard establishes:
- **Error taxonomy** for consistent categorization (client vs. server, transient vs. permanent)
- **Exception hierarchy** for Python-based error handling
- **Error context** requirements for debugging and traceability
- **Recovery strategies** including retry logic, fallbacks, and circuit breakers
- **Security considerations** to prevent information disclosure
- **Integration patterns** with logging, events, and monitoring systems

**Core Principle:**

<!-- begin: normative -->
<!-- rule: mandatory -->
> Errors are inevitable. Systems must fail gracefully, recover automatically when possible, provide actionable information to operators, and never expose sensitive details to untrusted parties.
<!-- end: normative -->

### **1.2 What is Error Handling?**

**Error Handling** encompasses the entire lifecycle of error management:

1. **Detection**: Identifying abnormal conditions or constraint violations
2. **Classification**: Categorizing errors by type, severity, and recoverability
3. **Enrichment**: Adding context (correlation_id, user, tenant, operation)
4. **Propagation**: Passing errors up the call stack with appropriate transformations
5. **Logging**: Recording errors for debugging and compliance (AUD-001)
6. **Recovery**: Attempting automatic remediation (retry, fallback, circuit breaker)
7. **Reporting**: Providing appropriate error information to clients
8. **Monitoring**: Tracking error rates and patterns for alerting

**Error vs. Exception:**

<!-- table: terminology-comparison -->
| Concept | Definition | Example |
|---------|-----------|---------|
| **Error** | Abnormal condition or result | 404 Not Found, validation failure |
| **Exception** | Runtime error that interrupts normal flow | `ValueError`, `DatabaseError` |
| **Fault** | Defect in code causing errors | Bug in validation logic |
| **Failure** | System inability to perform required function | Database unavailable |

### **1.3 Scope**

**Applies to:**
- All Python backend code (Django, Celery, primitives)
- REST API endpoints (API-001 integration)
- Celery tasks (CEL-001 integration)
- Primitive operations (PRM-001 integration)
- Reflex execution (REF-001 integration)
- Database operations (DB-001 integration)
- External service integrations

**Does NOT apply to:**
- Frontend JavaScript error handling (separate standard)
- Infrastructure failures (handled by operations)
- Third-party library internals (unless wrapped)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

**API-001: REST API Design Standard**
- §9: Response Formats and Error Structures
- Required for HTTP error response formatting

**EVT-001: Event Taxonomy Standard**
- §X: Error event naming (system.error.occurred)
- Required for error event emission

**AUD-001: Audit Logging Standard**
- §4: Log Levels and Error Logging
- Required for error audit trail

**SEC-001: Security Architecture Standard**
- §X: Information Disclosure Prevention
- Required for safe error messaging

**SBL-001: Biological Layering Standard**
- §X: Layer-specific error handling
- Required for error propagation patterns

**CEL-001: Celery Task Patterns**
- §X: Task failure and retry logic
- Required for async task error handling

**PRM-001: Primitive Architecture**
- §X: Primitive error outcomes
- Required for primitive error returns

**REF-001: Reflex Orchestration**
- §X: Reflex execution failures
- Required for reflex error handling

### **2.2 External Standards**

**ISO 9001:2015**
- §10.1: Nonconformity and Corrective Action

**ISO 27001:2022**
- A.12.6.1: Management of Technical Vulnerabilities
- A.16.1.5: Response to Information Security Incidents

---

## **3. TERMINOLOGY**

### **3.1 Error Classification Terms**

**Client Error (4xx)**
- Error caused by invalid client request
- Client must fix request to succeed
- Examples: 400 Bad Request, 404 Not Found, 422 Unprocessable Entity

**Server Error (5xx)**
- Error caused by server failure
- Client may retry without changes
- Examples: 500 Internal Server Error, 503 Service Unavailable

**Transient Error**
- Temporary failure that may resolve on retry
- Examples: network timeout, database connection pool exhausted

**Permanent Error**
- Failure that will persist on retry
- Examples: invalid syntax, missing required field, resource not found

**Recoverable Error**
- Error from which system can automatically recover
- Examples: transient network error (retry), cache miss (rebuild)

**Fatal Error**
- Error requiring manual intervention
- Examples: corrupted database, critical configuration missing

### **3.2 Recovery Strategy Terms**

**Retry**
- Attempt same operation again after delay
- Effective for transient errors

**Fallback**
- Use alternative method or degraded service
- Example: serve cached data when API fails

**Circuit Breaker**
- Prevent cascading failures by stopping requests to failing service
- States: CLOSED (normal), OPEN (failing), HALF_OPEN (testing recovery)

**Graceful Degradation**
- Continue operating with reduced functionality
- Example: disable non-critical features when dependency fails

**Fail Fast**
- Immediately return error without retry
- Used for permanent errors or when retries would harm system

---

## **4. ERROR TAXONOMY**

### **4.1 HTTP Status Code Usage**

**400-level (Client Errors):**

<!-- table: http-4xx-codes -->
| Code | Name | When to Use | Retry Appropriate |
|------|------|------------|-------------------|
| 400 | Bad Request | Malformed JSON, invalid syntax | No (fix request) |
| 401 | Unauthorized | Missing or invalid credentials | No (authenticate first) |
| 403 | Forbidden | Valid auth but insufficient permissions | No (request access) |
| 404 | Not Found | Resource doesn't exist | No (check URL) |
| 409 | Conflict | Duplicate create, version mismatch | No (resolve conflict) |
| 422 | Unprocessable Entity | Valid JSON but business rule violation | No (fix data) |
| 429 | Too Many Requests | Rate limit exceeded | Yes (after Retry-After) |

**500-level (Server Errors):**

<!-- table: http-5xx-codes -->
| Code | Name | When to Use | Retry Appropriate |
|------|------|------------|-------------------|
| 500 | Internal Server Error | Unexpected exception | Yes (may be transient) |
| 502 | Bad Gateway | Upstream service returned invalid response | Yes (may recover) |
| 503 | Service Unavailable | System overloaded or maintenance | Yes (after delay) |
| 504 | Gateway Timeout | Upstream service didn't respond in time | Yes (may succeed) |

### **4.2 Error Severity Levels**

```python
from enum import Enum

class ErrorSeverity(Enum):
    """Error severity classification aligned with AUD-001 log levels."""

    DEBUG = "debug"          # Development-only errors, expected in testing
    INFO = "info"            # Informational, not an error (e.g., graceful fallback used)
    WARNING = "warning"      # Handled error that may indicate problem (e.g., retry succeeded)
    ERROR = "error"          # Handled error requiring attention (e.g., validation failure)
    CRITICAL = "critical"    # System-level failure requiring immediate action
```

**Severity Assignment:**

- **DEBUG**: Test assertion failures, expected exceptions in dev
- **INFO**: Graceful degradation activated, cache miss with fallback
- **WARNING**: Transient error recovered via retry, rate limit soft threshold reached
- **ERROR**: Validation failure, database constraint violation, external API 4xx
- **CRITICAL**: Database unavailable, critical configuration missing, security breach

### **4.3 Error Categories**

```python
class ErrorCategory(Enum):
    """High-level error categorization for monitoring and alerting."""

    VALIDATION = "validation"        # Input validation failures
    AUTHENTICATION = "authentication"  # Auth failures (401)
    AUTHORIZATION = "authorization"    # Permission failures (403)
    NOT_FOUND = "not_found"          # Resource not found (404)
    CONFLICT = "conflict"            # State conflict (409)
    RATE_LIMIT = "rate_limit"        # Rate limiting (429)
    DEPENDENCY = "dependency"        # External service failures
    DATABASE = "database"            # Database errors
    TIMEOUT = "timeout"              # Operation timeout
    SYSTEM = "system"                # Internal system errors
```

---

## **5. EXCEPTION HIERARCHY**

### **5.1 Base Exception Classes**

```python
"""
ERR-001 Exception Hierarchy
All custom exceptions inherit from SynaraError base class.
"""
from typing import Optional, Dict, Any
import uuid


class SynaraError(Exception):
    """
    Base exception for all Synara errors.

    Attributes:
        message: Human-readable error message
        error_code: Machine-readable error code (e.g., "ERR_VALIDATION_001")
        category: ErrorCategory enum value
        severity: ErrorSeverity enum value
        correlation_id: Request correlation ID for tracing
        context: Additional error context (user_id, tenant_id, etc.)
        original_exception: Wrapped exception if re-raising
    """

    def __init__(
        self,
        message: str,
        error_code: str,
        category: ErrorCategory,
        severity: ErrorSeverity = ErrorSeverity.ERROR,
        correlation_id: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None,
        original_exception: Optional[Exception] = None,
    ):
        self.message = message
        self.error_code = error_code
        self.category = category
        self.severity = severity
        self.correlation_id = correlation_id or str(uuid.uuid4())
        self.context = context or {}
        self.original_exception = original_exception
        super().__init__(message)

    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary for API responses (API-001 §9)."""
        return {
            "error": {
                "code": self.error_code,
                "message": self.message,
                "category": self.category.value,
                "correlation_id": self.correlation_id,
                # Context excluded for security (may contain sensitive data)
            }
        }


class ValidationError(SynaraError):
    """Raised when input validation fails (422 Unprocessable Entity)."""

    def __init__(self, message: str, field: Optional[str] = None, **kwargs):
        kwargs.setdefault("error_code", "ERR_VALIDATION_001")
        kwargs.setdefault("category", ErrorCategory.VALIDATION)
        if field:
            kwargs.setdefault("context", {})["field"] = field
        super().__init__(message, **kwargs)


class AuthenticationError(SynaraError):
    """Raised when authentication fails (401 Unauthorized)."""

    def __init__(self, message: str = "Authentication required", **kwargs):
        kwargs.setdefault("error_code", "ERR_AUTH_001")
        kwargs.setdefault("category", ErrorCategory.AUTHENTICATION)
        super().__init__(message, **kwargs)


class AuthorizationError(SynaraError):
    """Raised when authorization fails (403 Forbidden)."""

    def __init__(self, message: str = "Insufficient permissions", **kwargs):
        kwargs.setdefault("error_code", "ERR_AUTHZ_001")
        kwargs.setdefault("category", ErrorCategory.AUTHORIZATION)
        kwargs.setdefault("severity", ErrorSeverity.WARNING)
        super().__init__(message, **kwargs)


class NotFoundError(SynaraError):
    """Raised when resource not found (404 Not Found)."""

    def __init__(self, resource_type: str, resource_id: Any, **kwargs):
        message = f"{resource_type} with id {resource_id} not found"
        kwargs.setdefault("error_code", "ERR_NOT_FOUND_001")
        kwargs.setdefault("category", ErrorCategory.NOT_FOUND)
        kwargs.setdefault("context", {})["resource_type"] = resource_type
        kwargs["context"]["resource_id"] = str(resource_id)
        super().__init__(message, **kwargs)


class ConflictError(SynaraError):
    """Raised when operation conflicts with current state (409 Conflict)."""

    def __init__(self, message: str, **kwargs):
        kwargs.setdefault("error_code", "ERR_CONFLICT_001")
        kwargs.setdefault("category", ErrorCategory.CONFLICT)
        super().__init__(message, **kwargs)


class RateLimitError(SynaraError):
    """Raised when rate limit exceeded (429 Too Many Requests)."""

    def __init__(self, retry_after: int, **kwargs):
        message = f"Rate limit exceeded. Retry after {retry_after} seconds."
        kwargs.setdefault("error_code", "ERR_RATE_LIMIT_001")
        kwargs.setdefault("category", ErrorCategory.RATE_LIMIT)
        kwargs.setdefault("context", {})["retry_after"] = retry_after
        super().__init__(message, **kwargs)


class DependencyError(SynaraError):
    """Raised when external dependency fails (502/503)."""

    def __init__(self, service_name: str, original_exception: Exception, **kwargs):
        message = f"Dependency '{service_name}' unavailable"
        kwargs.setdefault("error_code", "ERR_DEPENDENCY_001")
        kwargs.setdefault("category", ErrorCategory.DEPENDENCY)
        kwargs.setdefault("severity", ErrorSeverity.WARNING)
        kwargs.setdefault("context", {})["service_name"] = service_name
        kwargs["original_exception"] = original_exception
        super().__init__(message, **kwargs)


class TimeoutError(SynaraError):
    """Raised when operation times out (504 Gateway Timeout)."""

    def __init__(self, operation: str, timeout_seconds: float, **kwargs):
        message = f"Operation '{operation}' timed out after {timeout_seconds}s"
        kwargs.setdefault("error_code", "ERR_TIMEOUT_001")
        kwargs.setdefault("category", ErrorCategory.TIMEOUT)
        kwargs.setdefault("context", {})["operation"] = operation
        kwargs["context"]["timeout_seconds"] = timeout_seconds
        super().__init__(message, **kwargs)
```

### **5.2 Exception Usage Guidelines**

**DO:**
- ✅ Always include correlation_id for traceability
- ✅ Add relevant context (user_id, tenant_id, operation)
- ✅ Use specific exception classes over generic SynaraError
- ✅ Wrap third-party exceptions in SynaraError hierarchy
- ✅ Log exceptions at appropriate severity level (AUD-001)

**DON'T:**
- ❌ Include sensitive data in error messages (passwords, tokens)
- ❌ Expose internal implementation details to clients
- ❌ Use generic Exception class for business logic errors
- ❌ Suppress exceptions without logging
- ❌ Create new exception classes without documenting in ERR-001

---

## **6. ERROR CONTEXT AND TRACEABILITY**

### **6.1 Required Error Context**

Every error must include:

```python
{
    "correlation_id": "uuid-v4",          # Links error across services
    "timestamp": "ISO-8601 datetime",     # When error occurred
    "tenant_id": "uuid or None",          # Tenant context (SEC-001)
    "user_id": "uuid or None",            # User context if authenticated
    "operation": "string",                # Operation attempted (e.g., "create_document")
    "layer": "string",                    # SBL-001 layer (e.g., "Layer 4: Integration")
    "severity": "ErrorSeverity",          # Error severity
    "category": "ErrorCategory",          # Error category
}
```

### **6.2 Error Correlation**

Errors must propagate correlation_id through:

1. **HTTP Requests**: X-Request-ID header (generated if missing)
2. **Celery Tasks**: correlation_id in task context
3. **Reflex Chains**: correlation_id in reflex execution context
4. **Database Operations**: Include in transaction metadata
5. **External API Calls**: Pass as header to dependencies

**Implementation:**

```python
from contextvars import ContextVar

# Thread-local correlation context
_correlation_context: ContextVar[str] = ContextVar("correlation_id", default=None)


def get_correlation_id() -> str:
    """Get current correlation ID or generate new one."""
    correlation_id = _correlation_context.get()
    if not correlation_id:
        correlation_id = str(uuid.uuid4())
        _correlation_context.set(correlation_id)
    return correlation_id


def set_correlation_id(correlation_id: str):
    """Set correlation ID for current context."""
    _correlation_context.set(correlation_id)
```

---

## **7. RETRY STRATEGIES**

### **7.1 Retry Decision Matrix**

<!-- table: retry-decision-matrix -->
| Error Type | Retry | Backoff | Max Attempts | Timeout |
|-----------|-------|---------|--------------|---------|
| Network timeout | Yes | Exponential | 3 | 30s |
| Database connection | Yes | Exponential | 5 | 60s |
| Rate limit (429) | Yes | Fixed (Retry-After) | 3 | 300s |
| Validation (422) | No | N/A | N/A | N/A |
| Not Found (404) | No | N/A | N/A | N/A |
| Auth (401) | No | N/A | N/A | N/A |
| Server Error (500) | Yes | Exponential | 3 | 30s |
| Service Unavailable (503) | Yes | Exponential | 5 | 120s |

### **7.2 Exponential Backoff Implementation**

```python
import time
import random
from typing import Callable, TypeVar, Optional

T = TypeVar('T')


def retry_with_backoff(
    func: Callable[[], T],
    max_attempts: int = 3,
    base_delay: float = 1.0,
    max_delay: float = 60.0,
    exponential_base: float = 2.0,
    jitter: bool = True,
    retryable_exceptions: tuple = (DependencyError, TimeoutError),
) -> T:
    """
    Retry function with exponential backoff.

    Backoff formula: min(base_delay * (exponential_base ** attempt), max_delay)
    Jitter: Add randomness to prevent thundering herd

    Args:
        func: Function to retry
        max_attempts: Maximum retry attempts
        base_delay: Initial delay in seconds
        max_delay: Maximum delay in seconds
        exponential_base: Base for exponential calculation (default 2 = doubling)
        jitter: Add random jitter to delay
        retryable_exceptions: Tuple of exception types to retry

    Returns:
        Function result if successful

    Raises:
        Last exception if all attempts fail
    """
    last_exception = None

    for attempt in range(max_attempts):
        try:
            return func()
        except retryable_exceptions as e:
            last_exception = e

            if attempt < max_attempts - 1:  # Don't sleep after last attempt
                # Calculate delay with exponential backoff
                delay = min(base_delay * (exponential_base ** attempt), max_delay)

                # Add jitter: randomize delay ±25%
                if jitter:
                    jitter_range = delay * 0.25
                    delay = delay + random.uniform(-jitter_range, jitter_range)

                # Log retry attempt (AUD-001)
                logger.warning(
                    f"Attempt {attempt + 1}/{max_attempts} failed. "
                    f"Retrying in {delay:.2f}s",
                    extra={
                        "correlation_id": get_correlation_id(),
                        "error_category": getattr(e, "category", "unknown"),
                        "attempt": attempt + 1,
                        "delay": delay,
                    }
                )

                time.sleep(delay)
        except Exception as e:
            # Non-retryable exception, fail immediately
            raise

    # All attempts exhausted
    raise last_exception
```

### **7.3 Circuit Breaker Pattern**

```python
from enum import Enum
from datetime import datetime, timedelta
from threading import Lock


class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered


class CircuitBreaker:
    """
    Circuit breaker prevents cascading failures.

    States:
    - CLOSED: Normal operation, track failures
    - OPEN: Too many failures, reject requests immediately
    - HALF_OPEN: Test if service recovered with single request

    Transitions:
    - CLOSED → OPEN: failure_threshold consecutive failures
    - OPEN → HALF_OPEN: After recovery_timeout
    - HALF_OPEN → CLOSED: Successful request
    - HALF_OPEN → OPEN: Failed request
    """

    def __init__(
        self,
        failure_threshold: int = 5,
        recovery_timeout: timedelta = timedelta(seconds=60),
        expected_exception: type = DependencyError,
    ):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception

        self.state = CircuitState.CLOSED
        self.failure_count = 0
        self.last_failure_time: Optional[datetime] = None
        self._lock = Lock()

    def call(self, func: Callable[[], T]) -> T:
        """Execute function through circuit breaker."""
        with self._lock:
            if self.state == CircuitState.OPEN:
                if datetime.now() - self.last_failure_time >= self.recovery_timeout:
                    self.state = CircuitState.HALF_OPEN
                    self.failure_count = 0
                else:
                    raise DependencyError(
                        service_name="circuit_breaker",
                        original_exception=Exception("Circuit breaker OPEN"),
                    )

        try:
            result = func()

            with self._lock:
                if self.state == CircuitState.HALF_OPEN:
                    self.state = CircuitState.CLOSED
                self.failure_count = 0

            return result

        except self.expected_exception as e:
            with self._lock:
                self.failure_count += 1
                self.last_failure_time = datetime.now()

                if self.state == CircuitState.HALF_OPEN:
                    self.state = CircuitState.OPEN
                elif self.failure_count >= self.failure_threshold:
                    self.state = CircuitState.OPEN

                    # Emit circuit breaker opened event (EVT-001)
                    emit_event(
                        event_type="system.circuit_breaker.opened",
                        context={"service": func.__name__}
                    )

            raise
```

### **7.4 Bulkhead Pattern**

**Purpose:** Isolate resources to prevent cascading failures across system components.

```python
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeoutError
import threading

class BulkheadExecutor:
    """
    Resource isolation via bulkhead pattern.

    Compliance: ERR-001 §7.4, PRM-001 (Primitive Isolation)
    """

    _executors = {}
    _lock = threading.Lock()

    @classmethod
    def get_executor(cls, service_name: str, max_workers: int = 10):
        """Get or create isolated thread pool for service."""
        with cls._lock:
            if service_name not in cls._executors:
                cls._executors[service_name] = ThreadPoolExecutor(
                    max_workers=max_workers,
                    thread_name_prefix=f"bulkhead-{service_name}"
                )
            return cls._executors[service_name]

    @classmethod
    def execute_isolated(
        cls,
        service_name: str,
        func: Callable,
        timeout: float = 30.0,
        max_workers: int = 10
    ):
        """
        Execute function in isolated thread pool.

        Prevents resource exhaustion in one service from affecting others.
        """
        executor = cls.get_executor(service_name, max_workers)

        try:
            future = executor.submit(func)
            return future.result(timeout=timeout)

        except FutureTimeoutError:
            raise TimeoutError(
                operation=f"{service_name}.{func.__name__}",
                timeout_seconds=timeout,
                correlation_id=get_correlation_id()
            )

        except Exception as e:
            raise DependencyError(
                service_name=service_name,
                original_exception=e,
                correlation_id=get_correlation_id()
            )

# Usage Example
def call_external_api():
    """Call external API with bulkhead isolation."""
    return BulkheadExecutor.execute_isolated(
        service_name="stripe_api",
        func=lambda: stripe.Charge.create(...),
        timeout=10.0,
        max_workers=5  # Limit Stripe API to 5 concurrent threads
    )
```

### **7.5 Degraded Mode Patterns**

**Purpose:** Continue operating with reduced functionality when dependencies fail.

```python
from enum import Enum
from typing import Optional

class SystemMode(Enum):
    NORMAL = "normal"
    DEGRADED = "degraded"
    READ_ONLY = "read_only"
    EMERGENCY = "emergency"

class DegradedModeManager:
    """
    Manage system degradation levels.

    Compliance: ERR-001 §7.5, SBL-001 (Graceful Degradation)
    """

    _mode = SystemMode.NORMAL
    _degraded_services = set()

    @classmethod
    def mark_service_degraded(cls, service_name: str):
        """Mark service as degraded."""
        cls._degraded_services.add(service_name)
        cls._update_mode()

        logger.warning(
            f"Service degraded: {service_name}",
            extra={
                "service": service_name,
                "mode": cls._mode.value,
                "degraded_services": list(cls._degraded_services)
            }
        )

    @classmethod
    def mark_service_recovered(cls, service_name: str):
        """Mark service as recovered."""
        cls._degraded_services.discard(service_name)
        cls._update_mode()

        logger.info(
            f"Service recovered: {service_name}",
            extra={"service": service_name, "mode": cls._mode.value}
        )

    @classmethod
    def _update_mode(cls):
        """Update system mode based on degraded services."""
        if not cls._degraded_services:
            cls._mode = SystemMode.NORMAL
        elif len(cls._degraded_services) <= 2:
            cls._mode = SystemMode.DEGRADED
        elif "database" in cls._degraded_services:
            cls._mode = SystemMode.READ_ONLY
        else:
            cls._mode = SystemMode.EMERGENCY

    @classmethod
    def is_feature_available(cls, feature_name: str) -> bool:
        """Check if feature is available in current mode."""
        feature_requirements = {
            "document_create": [SystemMode.NORMAL, SystemMode.DEGRADED],
            "document_read": [SystemMode.NORMAL, SystemMode.DEGRADED, SystemMode.READ_ONLY],
            "search": [SystemMode.NORMAL],
            "analytics": [SystemMode.NORMAL]
        }

        required_modes = feature_requirements.get(feature_name, [SystemMode.NORMAL])
        return cls._mode in required_modes

    @classmethod
    def execute_with_fallback(cls, func: Callable, fallback: Callable):
        """Execute function with degraded mode fallback."""
        if cls._mode == SystemMode.NORMAL:
            return func()
        else:
            logger.info(
                f"Using fallback due to {cls._mode.value} mode",
                extra={"mode": cls._mode.value}
            )
            return fallback()

# Usage Example
def get_user_documents(user_id: str):
    """Get user documents with degraded mode support."""
    def normal_mode():
        # Full query with joins, aggregations
        return Document.objects.select_related('author').filter(
            user_id=user_id
        ).order_by('-created_at')

    def degraded_mode():
        # Simplified query from cache
        cached = cache.get(f"user_docs:{user_id}")
        if cached:
            return cached
        # Fallback to basic query
        return Document.objects.filter(user_id=user_id)[:10]

    return DegradedModeManager.execute_with_fallback(normal_mode, degraded_mode)
```

---

## **8. INTEGRATION WITH OTHER STANDARDS**

### **8.1 API-001 Error Responses**

All API errors must follow API-001 §9 response format:

```python
from rest_framework.views import exception_handler as drf_exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    """
    Custom DRF exception handler implementing ERR-001.

    Integrates with:
    - API-001 §9: Error response format
    - AUD-001 §4: Error logging
    - SEC-001 §X: Safe error messages
    """
    # Get DRF default response
    response = drf_exception_handler(exc, context)

    # Handle SynaraError exceptions
    if isinstance(exc, SynaraError):
        response = Response(
            exc.to_dict(),
            status=_error_to_http_status(exc),
            headers={"X-Request-ID": exc.correlation_id}
        )

        # Log error (AUD-001)
        logger.log(
            level=_severity_to_log_level(exc.severity),
            msg=exc.message,
            extra={
                "correlation_id": exc.correlation_id,
                "error_code": exc.error_code,
                "category": exc.category.value,
                "context": exc.context,
            }
        )

        # Emit error event (EVT-001)
        if exc.severity >= ErrorSeverity.ERROR:
            emit_event(
                event_type=f"system.error.{exc.category.value}",
                context={
                    "error_code": exc.error_code,
                    "correlation_id": exc.correlation_id,
                }
            )

    return response


def _error_to_http_status(error: SynaraError) -> int:
    """Map SynaraError to HTTP status code."""
    mapping = {
        ValidationError: 422,
        AuthenticationError: 401,
        AuthorizationError: 403,
        NotFoundError: 404,
        ConflictError: 409,
        RateLimitError: 429,
        DependencyError: 502,
        TimeoutError: 504,
    }
    return mapping.get(type(error), 500)
```

### **8.2 AUD-001 Error Logging**

```python
import logging

logger = logging.getLogger(__name__)


def log_error(error: SynaraError, request=None):
    """
    Log error per AUD-001 requirements.

    Includes:
    - Correlation ID for tracing
    - User and tenant context
    - Error severity
    - Stack trace for server errors
    """
    log_data = {
        "correlation_id": error.correlation_id,
        "error_code": error.error_code,
        "category": error.category.value,
        "severity": error.severity.value,
        **error.context,
    }

    if request:
        log_data["path"] = request.path
        log_data["method"] = request.method
        log_data["user_id"] = getattr(request.user, "id", None)

    logger.log(
        level=_severity_to_log_level(error.severity),
        msg=error.message,
        extra=log_data,
        exc_info=error.original_exception,
    )
```

---

## **9. LAYER-SPECIFIC ERROR HANDLING**

### **9.1 SBL-001 Layer Integration**

Error handling strategies vary by biological layer:

<!-- diagram: layer-hierarchy | layers: 1,2,7,8 | standards: SBL-001 -->
```
┌─────────────────────────────────────────────────────────┐
│ LAYER 1: PRESENTATION (UI/API)                          │
│ - Catch all errors                                      │
│ - Convert to API-001 §9 format                          │
│ - Return appropriate HTTP status                        │
│ - Never expose internal details                         │
└────────────────┬────────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────────────┐
│ LAYER 2: GOVERNANCE (Security/Validation)               │
│ - Validate inputs, raise ValidationError               │
│ - Check permissions, raise AuthorizationError          │
│ - Enrich errors with governance context                │
└────────────────┬────────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────────────┐
│ LAYER 7: EXECUTOR (Primitive Execution)                │
│ - Execute primitives, capture outcomes                 │
│ - Wrap primitive errors in SynaraError                 │
│ - Propagate with correlation_id                        │
└────────────────┬────────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────────────┐
│ LAYER 8: PERSISTENCE (Database)                         │
│ - Handle database errors (constraints, locks)          │
│ - Wrap in DependencyError for transient issues         │
│ - Raise ConflictError for constraint violations        │
└─────────────────────────────────────────────────────────┘
```

### **9.2 Layer 1: API Error Handling**

**Pattern:**

```python
# Compliance: ERR-001 §9.2, API-001 §9, SBL-001 Layer 1
from rest_framework.views import APIView
from rest_framework.response import Response

class DocumentCreateView(APIView):
    """
    Layer 1 view with comprehensive error handling.

    Compliance: API-001 §5.2, ERR-001 §9.2
    """

    def post(self, request):
        """Create document with proper error handling."""
        correlation_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        set_correlation_id(correlation_id)

        try:
            # Validate input (Layer 2: Governance)
            serializer = DocumentSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            # Execute business logic
            document = self._create_document(serializer.validated_data)

            return Response(
                DocumentSerializer(document).data,
                status=201,
                headers={"X-Request-ID": correlation_id}
            )

        except ValidationError as e:
            # Client error - return 422
            return Response(
                e.to_dict(),
                status=422,
                headers={"X-Request-ID": correlation_id}
            )

        except AuthorizationError as e:
            # Permission denied - return 403
            log_error(e, request)
            return Response(
                e.to_dict(),
                status=403,
                headers={"X-Request-ID": correlation_id}
            )

        except DependencyError as e:
            # External service failure - return 502
            log_error(e, request)
            return Response(
                e.to_dict(),
                status=502,
                headers={"X-Request-ID": correlation_id}
            )

        except SynaraError as e:
            # Other Synara errors
            log_error(e, request)
            return Response(
                e.to_dict(),
                status=_error_to_http_status(e),
                headers={"X-Request-ID": correlation_id}
            )

        except Exception as e:
            # Unexpected error - log with full context, return safe message
            logger.critical(
                "Unexpected error in document creation",
                exc_info=e,
                extra={
                    "correlation_id": correlation_id,
                    "user_id": request.user.id if request.user else None,
                    "path": request.path,
                }
            )
            return Response(
                {
                    "error": {
                        "code": "ERR_SYSTEM_001",
                        "message": "An unexpected error occurred",
                        "correlation_id": correlation_id,
                    }
                },
                status=500,
                headers={"X-Request-ID": correlation_id}
            )
```

### **9.3 Layer 7: Primitive Error Handling**

**Pattern:**

```python
# Compliance: ERR-001 §9.3, PRM-001 §7 (Error Outcomes)
from syn.primitives.base import BasePrimitive, PrimitiveOutcome

class ReadFilePrimitive(BasePrimitive):
    """
    Primitive with ERR-001 compliant error handling.

    Compliance: PRM-001 §4.1, ERR-001 §9.3
    """

    def execute(self, context: PrimitiveContext) -> PrimitiveOutcome:
        """
        Execute file read with comprehensive error handling.

        Returns:
            PrimitiveOutcome with success=True/False and error details
        """
        file_path = context.inputs.get("file_path")

        try:
            # Validate inputs
            if not file_path:
                raise ValidationError(
                    "file_path is required",
                    field="file_path",
                    correlation_id=context.correlation_id
                )

            # Check file existence
            if not os.path.exists(file_path):
                raise NotFoundError(
                    resource_type="file",
                    resource_id=file_path,
                    correlation_id=context.correlation_id
                )

            # Check permissions
            if not os.access(file_path, os.R_OK):
                raise AuthorizationError(
                    f"Permission denied reading {file_path}",
                    correlation_id=context.correlation_id
                )

            # Execute with timeout
            content = self._read_with_timeout(file_path, timeout=30.0)

            return PrimitiveOutcome(
                success=True,
                outputs={"content": content},
                correlation_id=context.correlation_id
            )

        except SynaraError as e:
            # Synara error - return as outcome
            log_error(e)
            return PrimitiveOutcome(
                success=False,
                error_code=e.error_code,
                error_message=e.message,
                error_category=e.category.value,
                correlation_id=context.correlation_id
            )

        except IOError as e:
            # System I/O error - wrap in DependencyError
            error = DependencyError(
                service_name="filesystem",
                original_exception=e,
                correlation_id=context.correlation_id
            )
            log_error(error)
            return PrimitiveOutcome(
                success=False,
                error_code=error.error_code,
                error_message=error.message,
                correlation_id=context.correlation_id
            )

        except Exception as e:
            # Unexpected error - log and return safe outcome
            logger.critical(
                f"Unexpected error in {self.__class__.__name__}",
                exc_info=e,
                extra={"correlation_id": context.correlation_id}
            )
            return PrimitiveOutcome(
                success=False,
                error_code="ERR_PRIMITIVE_SYSTEM_001",
                error_message="Primitive execution failed",
                correlation_id=context.correlation_id
            )

    def _read_with_timeout(self, file_path: str, timeout: float) -> str:
        """Read file with timeout protection."""
        # Implementation with timeout
        pass
```

### **9.4 Layer 8: Database Error Handling**

**Pattern:**

```python
# Compliance: ERR-001 §9.4, DB-001 (Database Standards)
from django.db import IntegrityError, OperationalError, transaction
from django.db.utils import DatabaseError as DjangoDatabaseError

def create_document_with_error_handling(data: dict) -> Document:
    """
    Create document with comprehensive database error handling.

    Compliance: ERR-001 §9.4, DB-001 §5 (Transaction Management)
    """
    try:
        with transaction.atomic():
            # Create document
            document = Document.objects.create(**data)

            # Create audit log
            AuditLog.objects.create(
                action="document.created",
                document_id=document.id,
                correlation_id=get_correlation_id()
            )

            return document

    except IntegrityError as e:
        # Constraint violation (unique, foreign key, check)
        if "unique constraint" in str(e).lower():
            raise ConflictError(
                f"Document with identifier '{data.get('identifier')}' already exists",
                correlation_id=get_correlation_id(),
                context={"identifier": data.get("identifier")},
                original_exception=e
            )
        elif "foreign key constraint" in str(e).lower():
            raise ValidationError(
                "Referenced resource does not exist",
                correlation_id=get_correlation_id(),
                original_exception=e
            )
        else:
            raise ValidationError(
                "Data integrity constraint violated",
                correlation_id=get_correlation_id(),
                original_exception=e
            )

    except OperationalError as e:
        # Transient database error (connection, lock timeout)
        raise DependencyError(
            service_name="database",
            original_exception=e,
            correlation_id=get_correlation_id(),
            severity=ErrorSeverity.WARNING,  # Retryable
            context={"operation": "create_document"}
        )

    except DjangoDatabaseError as e:
        # Other database errors
        logger.error(
            "Database error in document creation",
            exc_info=e,
            extra={"correlation_id": get_correlation_id()}
        )
        raise DependencyError(
            service_name="database",
            original_exception=e,
            correlation_id=get_correlation_id()
        )
```

---

## **10. CELERY TASK ERROR HANDLING**

### **10.1 Task Retry Configuration**

**Pattern:**

```python
# Compliance: ERR-001 §10.1, CEL-001 §4 (Retry Patterns)
from celery import shared_task
from celery.exceptions import Retry

@shared_task(
    name="process_document",
    bind=True,
    max_retries=3,
    default_retry_delay=60,  # 1 minute
    autoretry_for=(DependencyError, TimeoutError),
    retry_backoff=True,
    retry_backoff_max=600,  # 10 minutes
    retry_jitter=True,
)
def process_document(self, document_id: str, correlation_id: str = None):
    """
    Process document with automatic retry for transient errors.

    Compliance: ERR-001 §10.1, CEL-001 §4.3
    """
    # Set correlation context
    if correlation_id:
        set_correlation_id(correlation_id)
    else:
        correlation_id = get_correlation_id()

    try:
        # Fetch document
        document = Document.objects.get(id=document_id)

        # Process document
        result = _process_document_content(document)

        # Update document
        document.status = "processed"
        document.processed_at = timezone.now()
        document.save()

        # Emit success event
        emit_event(
            event_type="document.processed",
            context={
                "document_id": document_id,
                "correlation_id": correlation_id
            }
        )

        return {"success": True, "document_id": document_id}

    except Document.DoesNotExist:
        # Permanent error - don't retry
        logger.error(
            f"Document {document_id} not found",
            extra={"correlation_id": correlation_id}
        )
        raise NotFoundError(
            resource_type="Document",
            resource_id=document_id,
            correlation_id=correlation_id
        )

    except ValidationError as e:
        # Permanent error - don't retry
        log_error(e)
        raise

    except (DependencyError, TimeoutError) as e:
        # Transient error - retry automatically via autoretry_for
        log_error(e)

        # Manual retry with custom countdown
        raise self.retry(
            exc=e,
            countdown=min(60 * (2 ** self.request.retries), 600)
        )

    except Exception as e:
        # Unexpected error - log and fail
        logger.critical(
            f"Unexpected error processing document {document_id}",
            exc_info=e,
            extra={"correlation_id": correlation_id}
        )

        # Mark document as failed
        try:
            document = Document.objects.get(id=document_id)
            document.status = "failed"
            document.error_message = str(e)
            document.save()
        except:
            pass  # Best effort

        raise
```

### **10.2 Task Error Callbacks**

**Pattern:**

```python
# Compliance: ERR-001 §10.2, CEL-001 §6 (Error Callbacks)
from celery import chain

@shared_task(name="process_document_error_handler")
def process_document_error_handler(
    request,
    exc,
    traceback,
    document_id: str,
    correlation_id: str
):
    """
    Error callback for document processing failures.

    Called when task exhausts all retries.

    Compliance: ERR-001 §10.2, CEL-001 §6.2
    """
    logger.error(
        f"Document processing failed after {request.retries} retries",
        extra={
            "document_id": document_id,
            "correlation_id": correlation_id,
            "exception": str(exc),
            "task_id": request.id,
        }
    )

    # Update document status
    try:
        document = Document.objects.get(id=document_id)
        document.status = "failed"
        document.error_message = str(exc)
        document.failed_at = timezone.now()
        document.save()
    except Exception as e:
        logger.error(f"Failed to update document status: {e}")

    # Emit failure event
    emit_event(
        event_type="document.processing.failed",
        context={
            "document_id": document_id,
            "correlation_id": correlation_id,
            "error": str(exc),
            "retries": request.retries,
        }
    )

    # Notify administrators for critical failures
    if isinstance(exc, (DependencyError, DatabaseError)):
        send_admin_alert(
            subject=f"Critical: Document processing failure",
            message=f"Document {document_id} failed after {request.retries} retries",
            context={
                "document_id": document_id,
                "correlation_id": correlation_id,
                "error": str(exc),
            }
        )


# Usage: Link error callback to task
process_document.apply_async(
    args=[document_id],
    kwargs={"correlation_id": correlation_id},
    link_error=process_document_error_handler.s(
        document_id=document_id,
        correlation_id=correlation_id
    )
)
```

### **10.3 Event Bus Error Handling**

**Pattern:**

```python
# Compliance: ERR-001 §10.3, EVT-001 §X, SBL-001 Layer 1
from syn.synara.cortex import Cortex
from syn.errors import DependencyError, TimeoutError, get_correlation_id

def publish_event_with_error_handling(
    event_name: str,
    payload: dict,
    correlation_id: str = None
):
    """
    Publish event to Cortex with comprehensive error handling.

    Compliance: ERR-001 §10.3, EVT-001 (Event Publishing)
    """
    correlation_id = correlation_id or get_correlation_id()

    try:
        Cortex.publish(
            event_name=event_name,
            payload=payload,
            correlation_id=correlation_id,
            timeout=30.0  # 30 second timeout
        )

        logger.info(
            f"Event published: {event_name}",
            extra={"correlation_id": correlation_id, "event": event_name}
        )

    except TimeoutError as e:
        # Event bus timeout - retry with backoff
        raise retry_with_backoff(
            lambda: Cortex.publish(event_name, payload, correlation_id),
            max_attempts=3,
            retryable_exceptions=(TimeoutError,)
        )

    except ConnectionError as e:
        # Event bus unavailable - use circuit breaker
        raise DependencyError(
            service_name="event_bus",
            original_exception=e,
            correlation_id=correlation_id,
            context={
                "event_name": event_name,
                "action": "publish"
            }
        )

    except ValidationError as e:
        # Event schema validation failed - permanent error
        logger.error(
            f"Event schema invalid: {event_name}",
            exc_info=e,
            extra={"correlation_id": correlation_id}
        )
        raise  # Don't retry schema errors

    except Exception as e:
        # Unexpected event bus error
        logger.critical(
            "Unexpected event bus error",
            exc_info=e,
            extra={
                "correlation_id": correlation_id,
                "event_name": event_name
            }
        )
        raise DependencyError(
            service_name="event_bus",
            original_exception=e,
            correlation_id=correlation_id
        )
```

**Dead Letter Queue Pattern:**

```python
def handle_failed_event(event_data: dict, error: Exception):
    """
    Route failed events to dead letter queue.

    Compliance: ERR-001 §10.3, QUEUE-001 (Queue Management)
    """
    FailedEvent.objects.create(
        event_name=event_data["event_name"],
        payload=event_data["payload"],
        correlation_id=event_data["correlation_id"],
        error_message=str(error),
        error_code=getattr(error, "error_code", "ERR_UNKNOWN"),
        retry_count=event_data.get("retry_count", 0),
        failed_at=timezone.now()
    )

    # Emit DLQ event for monitoring
    Cortex.publish(
        event_name="system.event.dlq.added",
        payload={
            "original_event": event_data["event_name"],
            "correlation_id": event_data["correlation_id"],
            "error_category": getattr(error, "category", "unknown")
        }
    )
```

---

## **11. SECURITY CONSIDERATIONS**

### **11.1 Information Disclosure Prevention**

**Security Principle:**

<!-- begin: normative -->
<!-- rule: prohibited -->
> Error messages exposed to clients MUST NOT reveal internal system details, file paths, database schemas, or business logic that could aid attackers.
<!-- end: normative -->

**Safe vs. Unsafe Error Messages:**

<!-- table: security-safe-messages -->
| Scenario | ❌ UNSAFE (Information Disclosure) | ✅ SAFE (SEC-001 Compliant) |
|----------|-----------------------------------|---------------------------|
| File not found | `FileNotFoundError: /var/app/secrets/config.json` | `Resource not found` |
| Database error | `IntegrityError: duplicate key violates constraint "users_email_key"` | `Unable to process request` |
| Authentication | `User 'admin' does not exist` | `Invalid credentials` |
| Authorization | `User lacks 'admin.delete_user' permission` | `Insufficient permissions` |
| External API | `Stripe API key invalid: sk_test_...` | `Payment processing unavailable` |

**Implementation:**

```python
# Compliance: ERR-001 §11.1, SEC-001 §5 (Information Disclosure)

def sanitize_error_message(error: Exception, is_internal: bool = False) -> str:
    """
    Sanitize error message for client exposure.

    Args:
        error: Original exception
        is_internal: True if error for internal logging, False for client

    Returns:
        Safe error message
    """
    if is_internal:
        # Internal logging - include full details
        return str(error)

    # Client-facing - use safe generic messages
    if isinstance(error, ValidationError):
        return error.message  # Validation messages are safe
    elif isinstance(error, AuthenticationError):
        return "Authentication required"  # Don't reveal if user exists
    elif isinstance(error, AuthorizationError):
        return "Insufficient permissions"  # Don't reveal permission names
    elif isinstance(error, NotFoundError):
        return "Resource not found"  # Don't reveal resource types
    elif isinstance(error, ConflictError):
        return "Request conflicts with existing data"  # Don't reveal constraints
    elif isinstance(error, DependencyError):
        return "Service temporarily unavailable"  # Don't reveal service names
    else:
        return "An error occurred"  # Generic fallback
```

### **11.2 Sensitive Data in Error Context**

**❌ FORBIDDEN:**

```python
# ❌ NEVER include sensitive data in error context
raise ValidationError(
    "Payment failed",
    context={
        "credit_card": "4111-1111-1111-1111",  # ❌ PCI violation
        "password": user_password,              # ❌ Security violation
        "api_key": stripe_api_key,              # ❌ Credential exposure
        "ssn": user_ssn,                        # ❌ PII exposure
    }
)
```

**✅ CORRECT:**

```python
# ✅ Use safe identifiers only
raise ValidationError(
    "Payment failed",
    context={
        "user_id": user.id,                     # ✅ Safe UUID
        "payment_method_id": payment_method.id, # ✅ Safe identifier
        "amount": amount,                       # ✅ Non-sensitive numeric
        "currency": currency,                   # ✅ Non-sensitive string
    }
)

# Log sensitive details separately (encrypted, access-controlled)
logger.error(
    "Payment processing failed",
    extra={
        "correlation_id": correlation_id,
        "payment_gateway": "stripe",  # Safe service name
        # Sensitive details in secure logging system only
    }
)
```

### **11.3 Error-Based Timing Attacks**

**Vulnerability:**

```python
# ❌ Timing attack vulnerability - reveals if user exists
def authenticate_user(email: str, password: str):
    user = User.objects.filter(email=email).first()
    if not user:
        raise AuthenticationError("User not found")  # Fast response

    if not check_password(password, user.password_hash):
        raise AuthenticationError("Invalid password")  # Slow response (bcrypt)

    return user  # Timing difference reveals user existence
```

**Mitigation:**

```python
# ✅ Constant-time error response
def authenticate_user(email: str, password: str):
    """
    Authenticate user with timing attack mitigation.

    Compliance: ERR-001 §11.3, SEC-001 §4.2
    """
    user = User.objects.filter(email=email).first()

    if user:
        # User exists - check password (slow)
        password_valid = check_password(password, user.password_hash)
    else:
        # User doesn't exist - perform dummy hash check (same timing)
        password_valid = check_password(password, settings.DUMMY_PASSWORD_HASH)

    if not password_valid or not user:
        # Always same generic error message with constant timing
        raise AuthenticationError("Invalid credentials")

    return user
```

### **11.4 Error Rate Limiting & DoS Prevention**

**Security Principle:**

<!-- begin: normative -->
<!-- rule: mandatory -->
> Excessive error rates from a single source may indicate an attack. Rate limit error-generating behavior to prevent denial-of-service.
<!-- end: normative -->

**Pattern:**

```python
from django.core.cache import cache
from datetime import timedelta

class ErrorRateLimiter:
    """
    Rate limit error-generating requests.

    Compliance: ERR-001 §11.4, SEC-001 (DoS Prevention)
    """

    @staticmethod
    def check_error_rate_limit(
        identifier: str,  # IP address, user_id, or API key
        error_type: str,  # "auth_failure", "validation", etc.
        max_errors: int = 10,
        window_seconds: int = 60
    ) -> tuple[bool, int]:
        """
        Check if error rate limit exceeded.

        Returns:
            (is_allowed, errors_remaining)
        """
        cache_key = f"error_rate:{error_type}:{identifier}"
        current_count = cache.get(cache_key, 0)

        if current_count >= max_errors:
            logger.warning(
                f"Error rate limit exceeded",
                extra={
                    "identifier": identifier,
                    "error_type": error_type,
                    "count": current_count,
                    "limit": max_errors
                }
            )
            return False, 0

        # Increment error count
        cache.set(
            cache_key,
            current_count + 1,
            timeout=window_seconds
        )

        return True, max_errors - current_count - 1

    @staticmethod
    def record_error(identifier: str, error_type: str):
        """Record error occurrence for rate limiting."""
        is_allowed, remaining = ErrorRateLimiter.check_error_rate_limit(
            identifier, error_type
        )

        if not is_allowed:
            raise RateLimitError(
                retry_after=60,
                context={
                    "error_type": error_type,
                    "reason": "Too many errors"
                }
            )

        return remaining

# Usage Example: Authentication Failure Rate Limiting
def authenticate_user_with_rate_limit(request, email: str, password: str):
    """
    Authenticate user with error rate limiting.

    Prevents brute-force attacks by rate limiting failed auth attempts.

    Compliance: ERR-001 §11.4, SEC-001 §4.2
    """
    ip_address = request.META.get("REMOTE_ADDR")

    # Check if IP has exceeded auth failure rate
    is_allowed, remaining = ErrorRateLimiter.check_error_rate_limit(
        identifier=ip_address,
        error_type="auth_failure",
        max_errors=5,  # 5 failures per minute per IP
        window_seconds=60
    )

    if not is_allowed:
        logger.security(
            "Authentication rate limit exceeded",
            extra={
                "ip": ip_address,
                "email": email  # OK to log email, not password
            }
        )
        raise RateLimitError(
            retry_after=60,
            context={"reason": "Too many authentication failures"}
        )

    # Attempt authentication
    user = authenticate(email=email, password=password)

    if not user:
        # Record failed attempt
        ErrorRateLimiter.record_error(ip_address, "auth_failure")
        raise AuthenticationError("Invalid credentials")

    return user
```

**Suspicious Pattern Detection:**

```python
def detect_suspicious_error_pattern(identifier: str):
    """
    Detect suspicious error patterns indicating attack.

    Compliance: ERR-001 §11.4, SEC-001 (Threat Detection)
    """
    error_types = ["auth_failure", "validation", "not_found", "rate_limit"]
    error_counts = {
        error_type: cache.get(f"error_rate:{error_type}:{identifier}", 0)
        for error_type in error_types
    }

    # Suspicious if multiple error types exceed thresholds
    suspicious_count = sum(1 for count in error_counts.values() if count > 10)

    if suspicious_count >= 3:
        logger.security(
            "Suspicious error pattern detected",
            extra={
                "identifier": identifier,
                "error_counts": error_counts
            }
        )

        # Emit security event
        emit_event(
            event_type="security.suspicious_pattern.detected",
            context={
                "identifier": identifier,
                "error_counts": error_counts,
                "correlation_id": get_correlation_id()
            }
        )

        # Block identifier temporarily
        cache.set(f"blocked:{identifier}", True, timeout=3600)  # 1 hour
```

---

## **12. PIPELINE INTEGRATION**

### **12.1 XRF-SCG-LST-FMT Pipeline**

ERR-001 integrates with the development pipeline at multiple stages:

```
SPEC-001/002 (Schema Definition)
        ↓
    XRF-001 Phase 1 (Validate Spec)
        ↓
    SCG-001 Stage 1-3 (Parse, Validate, Expand)
        ↓
    SCG-001 Stage 4 (Generate Code with ERR-001 patterns)
        ↓  <-- ERROR HANDLING TEMPLATES INJECTED HERE
    SCG-001 Stage 4.5 → LST-001 (Validate error handling)
        ↓
    SCG-001 Stage 5 (Emit)
        ↓
    LST-001 Pre-commit (Check error patterns)
        ↓
    XRF-001 Phase 2 (Validate references)
        ↓
    Git Commit
```

### **12.2 SCG-001 Error Handling Templates**

**Template Location:** `syn/scg/templates/error_handling/`

**View Template with ERR-001 Patterns:**

```jinja2
{# syn/scg/templates/views/api_view.py.j2 #}
"""
Generated by: SCG-001 Stage 4 (Generate)
Compliance: ERR-001 §12.2, API-001 §5.2, SBL-001 Layer 1
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from syn.errors import (
    SynaraError,
    ValidationError,
    AuthorizationError,
    DependencyError,
    get_correlation_id,
    set_correlation_id,
    log_error
)
import uuid

class {{ view_name }}(APIView):
    """
    {{ view_description }}

    Generated by: SCG-001
    Compliance: ERR-001 §9.2 (Layer 1 Error Handling)
    """

    def {{ http_method }}(self, request{% if path_params %}, {{ path_params }}{% endif %}):
        """{{ method_description }}"""
        # ERR-001 §6.2: Establish correlation context
        correlation_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        set_correlation_id(correlation_id)

        try:
            # Validate input (Layer 2: Governance)
            serializer = {{ serializer_name }}(data=request.data)
            serializer.is_valid(raise_exception=True)

            # Execute business logic
            result = self._execute(serializer.validated_data)

            return Response(
                {{ response_serializer_name }}(result).data,
                status={{ success_status }},
                headers={"X-Request-ID": correlation_id}
            )

        except ValidationError as e:
            # ERR-001 §4.1: Client error (422)
            return Response(
                e.to_dict(),
                status=422,
                headers={"X-Request-ID": correlation_id}
            )

        except AuthorizationError as e:
            # ERR-001 §4.1: Permission denied (403)
            log_error(e, request)
            return Response(
                e.to_dict(),
                status=403,
                headers={"X-Request-ID": correlation_id}
            )

        except SynaraError as e:
            # ERR-001 §5: Other Synara errors
            log_error(e, request)
            return Response(
                e.to_dict(),
                status=self._error_to_http_status(e),
                headers={"X-Request-ID": correlation_id}
            )

        except Exception as e:
            # ERR-001 §11.1: Unexpected error - safe message
            logger.critical(
                "Unexpected error in {{ view_name }}",
                exc_info=e,
                extra={
                    "correlation_id": correlation_id,
                    "user_id": request.user.id if request.user.is_authenticated else None,
                }
            )
            return Response(
                {
                    "error": {
                        "code": "ERR_SYSTEM_001",
                        "message": "An unexpected error occurred",
                        "correlation_id": correlation_id,
                    }
                },
                status=500,
                headers={"X-Request-ID": correlation_id}
            )

    def _execute(self, validated_data: dict):
        """Execute business logic."""
        # Generated implementation
        pass

    @staticmethod
    def _error_to_http_status(error: SynaraError) -> int:
        """Map SynaraError to HTTP status code per ERR-001 §8.1."""
        from syn.errors import (
            ValidationError, AuthenticationError, AuthorizationError,
            NotFoundError, ConflictError, RateLimitError,
            DependencyError, TimeoutError
        )

        mapping = {
            ValidationError: 422,
            AuthenticationError: 401,
            AuthorizationError: 403,
            NotFoundError: 404,
            ConflictError: 409,
            RateLimitError: 429,
            DependencyError: 502,
            TimeoutError: 504,
        }
        return mapping.get(type(error), 500)
```

### **12.3 LST-001 Error Handling Rules**

**Rule Location:** `syn/linting/rules/error_handling_rules.py`

```python
# Compliance: ERR-001 §12.3, LST-001 §9.3.1
"""LST-001 rules for ERR-001 compliance validation."""

import ast
from typing import List
from syn.linting.base import LintRule, LintViolation

class ErrorHandlingRule(LintRule):
    """
    Validate error handling follows ERR-001 requirements.

    Checks:
    - All exception handlers log errors
    - No bare except clauses
    - SynaraError exceptions used for business logic
    - Correlation ID propagation

    Referenced by: ERR-001 §12.3, SCG-001 Stage 4.5
    Compliance: LST-001 §9.3.1 (Rule Engine Interface)
    """

    rule_id = "ERR-001-001"
    message = "Exception handler must log error before handling"

    def check(self, tree: ast.AST, filename: str) -> List[LintViolation]:
        """Check error handling patterns."""
        violations = []

        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler):
                # Check for bare except
                if node.type is None:
                    violations.append(LintViolation(
                        rule_id="ERR-001-002",
                        message="Bare except clause forbidden - use specific exceptions",
                        filename=filename,
                        line=node.lineno,
                        column=node.col_offset,
                    ))

                # Check for logging in exception handler
                has_logging = any(
                    isinstance(stmt, ast.Expr) and
                    isinstance(stmt.value, ast.Call) and
                    isinstance(stmt.value.func, ast.Attribute) and
                    stmt.value.func.attr in ('error', 'warning', 'critical', 'exception')
                    for stmt in node.body
                )

                if not has_logging and self._is_handled_exception(node):
                    violations.append(LintViolation(
                        rule_id=self.rule_id,
                        message=self.message,
                        filename=filename,
                        line=node.lineno,
                        column=node.col_offset,
                    ))

        return violations

    def _is_handled_exception(self, node: ast.ExceptHandler) -> bool:
        """Check if exception is handled (not just re-raised)."""
        # If body is only 'raise', it's a re-raise (acceptable without logging)
        if len(node.body) == 1 and isinstance(node.body[0], ast.Raise):
            return False
        return True


class CorrelationIdRule(LintRule):
    """
    Validate correlation_id propagation in error handling.

    Compliance: ERR-001 §6.2, LST-001 §9.3.1
    """

    rule_id = "ERR-001-003"
    message = "SynaraError must include correlation_id"

    def check(self, tree: ast.AST, filename: str) -> List[LintViolation]:
        """Check correlation_id usage."""
        violations = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Raise):
                if self._is_synara_error_raise(node):
                    if not self._has_correlation_id_kwarg(node):
                        violations.append(LintViolation(
                            rule_id=self.rule_id,
                            message=self.message,
                            filename=filename,
                            line=node.lineno,
                            column=node.col_offset,
                        ))

        return violations

    def _is_synara_error_raise(self, node: ast.Raise) -> bool:
        """Check if raising SynaraError or subclass."""
        if not node.exc:
            return False

        if isinstance(node.exc, ast.Call):
            if isinstance(node.exc.func, ast.Name):
                error_classes = (
                    'SynaraError', 'ValidationError', 'AuthenticationError',
                    'AuthorizationError', 'NotFoundError', 'ConflictError',
                    'RateLimitError', 'DependencyError', 'TimeoutError'
                )
                return node.exc.func.id in error_classes

        return False

    def _has_correlation_id_kwarg(self, node: ast.Raise) -> bool:
        """Check if call includes correlation_id kwarg."""
        if not isinstance(node.exc, ast.Call):
            return False

        return any(
            kw.arg == 'correlation_id'
            for kw in node.exc.keywords
        )
```

---

## **13. ANTI-PATTERNS**

### **13.1 Swallowing Exceptions**

❌ **FORBIDDEN:**

```python
try:
    risky_operation()
except Exception:
    pass  # ❌ Silently ignoring errors - violates ERR-001 §5.2
```

**Why This is Wrong:**
- Errors are lost, making debugging impossible
- Failures may cascade without detection
- Violates observability requirements (AUD-001)

✅ **CORRECT:**

```python
try:
    risky_operation()
except SpecificException as e:
    # ✅ Log error even if handling
    logger.error("Operation failed", exc_info=e)
    raise  # Re-raise to propagate
```

**Enforcement:** LST-001 rule ERR-001-001 detects exception handlers without logging

### **13.2 Exposing Sensitive Details**

❌ **FORBIDDEN:**

```python
# ❌ Exposes internal structure - violates SEC-001 §5
raise ValidationError(f"Database query failed: {sql_query}")
raise AuthenticationError(f"User {username} does not exist")
raise DependencyError(f"Stripe API key invalid: {api_key}")
```

**Why This is Wrong:**
- Reveals internal implementation details to attackers
- Enables enumeration attacks (user existence)
- Exposes credentials or sensitive configuration

✅ **CORRECT:**

```python
# ✅ Safe message for client, detailed logging internally
logger.error("Query failed", extra={"query": sql_query, "correlation_id": correlation_id})
raise ValidationError("Unable to process request", correlation_id=correlation_id)
```

**Enforcement:** Security review required for all error messages (SEC-001 §7)

### **13.3 Generic Exception Handling**

❌ **FORBIDDEN:**

```python
try:
    operation()
except Exception as e:  # ❌ Too broad - catches everything
    return {"error": "Something went wrong"}
```

**Why This is Wrong:**
- Catches system errors that should propagate (KeyboardInterrupt, SystemExit)
- Prevents proper error classification
- Loses error context and correlation

✅ **CORRECT:**

```python
try:
    operation()
except ValidationError as e:  # ✅ Specific exception
    return e.to_dict()
except DatabaseError as e:
    raise DependencyError("database", e, correlation_id=get_correlation_id())
except SynaraError as e:
    # Other business logic errors
    raise
# Let unexpected errors propagate to top-level handler
```

**Enforcement:** LST-001 rule ERR-001-002 detects bare except clauses

### **13.4 Retrying Non-Idempotent Operations**

❌ **FORBIDDEN:**

```python
# ❌ Dangerous retry - may create duplicate charges
@shared_task(autoretry_for=(TimeoutError,), max_retries=3)
def charge_credit_card(user_id, amount):
    stripe.Charge.create(
        amount=amount,
        customer=user_id,
        # No idempotency_key - retry may duplicate charge!
    )
```

**Why This is Wrong:**
- Retry of non-idempotent operation causes duplicate side effects
- Customer charged multiple times
- Violates financial transaction safety

✅ **CORRECT:**

```python
# ✅ Idempotent retry with idempotency key
@shared_task(autoretry_for=(TimeoutError,), max_retries=3)
def charge_credit_card(user_id, amount, correlation_id):
    stripe.Charge.create(
        amount=amount,
        customer=user_id,
        idempotency_key=correlation_id,  # ✅ Prevents duplicates
    )
```

**Enforcement:** CEL-001 §4.3 requires idempotency for all retryable tasks

### **13.5 Missing Correlation ID Propagation**

❌ **FORBIDDEN:**

```python
# ❌ Creates new correlation_id - breaks tracing
def process_reflex(reflex_id):
    try:
        reflex = Reflex.objects.get(id=reflex_id)
        # Execute primitives without correlation context
        for primitive in reflex.primitives:
            primitive.execute()  # ❌ No correlation_id
    except Exception as e:
        logger.error(f"Reflex failed: {e}")  # ❌ No correlation_id
```

**Why This is Wrong:**
- Breaks distributed tracing across operations
- Cannot correlate errors to original request
- Debugging becomes extremely difficult

✅ **CORRECT:**

```python
# ✅ Propagates correlation_id through execution chain
def process_reflex(reflex_id, correlation_id):
    set_correlation_id(correlation_id)  # ✅ Set context

    try:
        reflex = Reflex.objects.get(id=reflex_id)
        for primitive in reflex.primitives:
            # Primitives inherit correlation context
            primitive.execute(correlation_id=correlation_id)  # ✅ Explicit propagation
    except Exception as e:
        logger.error(
            f"Reflex failed: {e}",
            extra={"correlation_id": correlation_id}  # ✅ Traceable
        )
```

**Enforcement:** LST-001 rule ERR-001-003 validates correlation_id propagation

### **13.6 Not Using Circuit Breakers for External Dependencies**

❌ **FORBIDDEN:**

```python
# ❌ No circuit breaker - hammers failing service
def send_notification(user_id, message):
    while True:
        try:
            response = email_service.send(user_id, message)
            return response
        except TimeoutError:
            continue  # ❌ Infinite retry on failing service
```

**Why This is Wrong:**
- Causes cascading failures across the system
- Exhausts connection pools and resources
- Prevents service recovery (thundering herd)

✅ **CORRECT:**

```python
# ✅ Circuit breaker prevents cascading failures
email_circuit_breaker = CircuitBreaker(failure_threshold=5, recovery_timeout=timedelta(seconds=60))

def send_notification(user_id, message):
    try:
        return email_circuit_breaker.call(
            lambda: email_service.send(user_id, message)
        )
    except DependencyError as e:
        if e.context.get("service") == "circuit_breaker":
            # Circuit open - use fallback
            logger.warning(f"Email circuit open, using fallback for user {user_id}")
            queue_for_later_delivery(user_id, message)
        else:
            raise
```

**Enforcement:** Required for all external service integrations per SBL-001 §6

---

## **14. TESTING**

### **14.1 Validation Strategy**

ERR-001 compliance is verified through:

1. **Unit Tests**: Exception class behavior and error context
2. **Integration Tests**: Error propagation across layers
3. **API Tests**: HTTP status code and response format validation
4. **Security Tests**: Information disclosure prevention
5. **Performance Tests**: Retry and circuit breaker behavior

### **14.2 Exception Class Tests**

```python
# Compliance: ERR-001 §14.2, LST-001 §8 (Test Requirements)
import pytest
from syn.errors import ValidationError, DependencyError, get_correlation_id

class TestSynaraError:
    """Test ERR-001 exception hierarchy."""

    def test_validation_error_includes_field_context(self):
        """ValidationError should capture field name in context."""
        error = ValidationError("Invalid email", field="email")

        assert error.error_code == "ERR_VALIDATION_001"
        assert error.category.value == "validation"
        assert error.context["field"] == "email"
        assert "email" in error.message

    def test_error_to_dict_excludes_context(self):
        """Error dict should not include sensitive context (SEC-001)."""
        error = ValidationError(
            "Invalid input",
            context={"internal_detail": "sensitive_value"}
        )

        error_dict = error.to_dict()

        assert "error" in error_dict
        assert error_dict["error"]["code"] == "ERR_VALIDATION_001"
        assert "context" not in error_dict["error"]  # ✅ Context excluded
        assert "internal_detail" not in str(error_dict)

    def test_correlation_id_auto_generated(self):
        """Errors should auto-generate correlation_id if not provided."""
        error = ValidationError("Test error")

        assert error.correlation_id is not None
        assert len(error.correlation_id) == 36  # UUID format

    def test_dependency_error_wraps_original_exception(self):
        """DependencyError should preserve original exception for debugging."""
        original = ConnectionError("Network unreachable")
        error = DependencyError("external_api", original)

        assert error.original_exception == original
        assert error.context["service_name"] == "external_api"
        assert error.severity.value == "warning"  # Retryable


class TestErrorCorrelation:
    """Test correlation ID propagation."""

    def test_correlation_id_propagates_through_layers(self):
        """Correlation ID should propagate from API to database."""
        from syn.errors import set_correlation_id, get_correlation_id

        correlation_id = "test-correlation-123"
        set_correlation_id(correlation_id)

        # Simulate Layer 1 (API)
        api_correlation = get_correlation_id()

        # Simulate Layer 7 (Primitive)
        primitive_correlation = get_correlation_id()

        # Simulate Layer 8 (Database)
        db_correlation = get_correlation_id()

        assert api_correlation == correlation_id
        assert primitive_correlation == correlation_id
        assert db_correlation == correlation_id
```

### **14.3 API Error Response Tests**

```python
# Compliance: ERR-001 §14.3, API-001 §9 (Error Responses)
from django.test import TestCase, Client
import json

class TestAPIErrorHandling(TestCase):
    """Test API error responses follow ERR-001 format."""

    def setUp(self):
        self.client = Client()

    def test_validation_error_returns_422(self):
        """ValidationError should return 422 Unprocessable Entity."""
        response = self.client.post(
            "/api/v1/documents/",
            data=json.dumps({"invalid": "data"}),
            content_type="application/json"
        )

        assert response.status_code == 422
        error = response.json()["error"]
        assert error["code"] == "ERR_VALIDATION_001"
        assert error["category"] == "validation"
        assert "correlation_id" in error

    def test_not_found_error_returns_404(self):
        """NotFoundError should return 404 Not Found."""
        response = self.client.get("/api/v1/documents/nonexistent-id/")

        assert response.status_code == 404
        error = response.json()["error"]
        assert error["code"] == "ERR_NOT_FOUND_001"
        assert error["category"] == "not_found"

    def test_authorization_error_returns_403(self):
        """AuthorizationError should return 403 Forbidden."""
        # Authenticate as user without permissions
        self.client.force_login(self.user_without_perms)

        response = self.client.delete("/api/v1/documents/protected-doc/")

        assert response.status_code == 403
        error = response.json()["error"]
        assert error["code"] == "ERR_AUTHZ_001"
        assert "permission" not in error["message"].lower()  # ✅ No permission disclosure

    def test_error_response_includes_correlation_id_header(self):
        """All error responses should include X-Request-ID header."""
        response = self.client.post("/api/v1/documents/", data={})

        assert "X-Request-ID" in response
        correlation_id = response["X-Request-ID"]
        error = response.json()["error"]
        assert error["correlation_id"] == correlation_id


class TestSecurityErrorHandling(TestCase):
    """Test security aspects of error handling."""

    def test_internal_errors_dont_expose_details(self):
        """System errors should return safe generic message."""
        # Simulate internal error by triggering exception in view
        with patch('app.views.DocumentCreateView._create_document', side_effect=RuntimeError("Internal detail")):
            response = self.client.post("/api/v1/documents/", data={"title": "Test"})

        assert response.status_code == 500
        error = response.json()["error"]
        assert "Internal detail" not in error["message"]  # ✅ Safe message
        assert error["message"] == "An unexpected error occurred"

    def test_authentication_errors_dont_reveal_user_existence(self):
        """Authentication errors should use constant-time responses."""
        import time

        # Time non-existent user authentication
        start = time.time()
        response1 = self.client.post("/api/v1/auth/login/", {
            "email": "nonexistent@example.com",
            "password": "wrong"
        })
        elapsed1 = time.time() - start

        # Time existing user with wrong password
        start = time.time()
        response2 = self.client.post("/api/v1/auth/login/", {
            "email": "existing@example.com",
            "password": "wrong"
        })
        elapsed2 = time.time() - start

        # Both should return same error
        assert response1.json()["error"]["message"] == response2.json()["error"]["message"]

        # Timing should be similar (within 50ms)
        assert abs(elapsed1 - elapsed2) < 0.05  # ✅ Constant-time
```

### **14.4 Retry and Circuit Breaker Tests**

```python
# Compliance: ERR-001 §14.4, CEL-001 §4.3 (Retry Testing)
import time
from unittest.mock import Mock, patch
from syn.errors import retry_with_backoff, CircuitBreaker, DependencyError

class TestRetryMechanism:
    """Test exponential backoff retry logic."""

    def test_retry_with_backoff_succeeds_on_third_attempt(self):
        """Retry should succeed after transient failures."""
        attempts = []

        def flaky_func():
            attempts.append(time.time())
            if len(attempts) < 3:
                raise DependencyError("test_service", Exception("Temporary failure"))
            return "success"

        result = retry_with_backoff(flaky_func, max_attempts=3, base_delay=0.1)

        assert result == "success"
        assert len(attempts) == 3

        # Verify exponential backoff
        assert attempts[1] - attempts[0] >= 0.1  # 1st retry: base_delay
        assert attempts[2] - attempts[1] >= 0.2  # 2nd retry: doubled

    def test_retry_exhaustion_raises_last_exception(self):
        """Retry should raise last exception after max_attempts."""
        def always_fails():
            raise DependencyError("test_service", Exception("Permanent failure"))

        with pytest.raises(DependencyError) as exc_info:
            retry_with_backoff(always_fails, max_attempts=3, base_delay=0.01)

        assert exc_info.value.context["service_name"] == "test_service"

    def test_retry_skips_non_retryable_exceptions(self):
        """Non-retryable exceptions should fail immediately."""
        def raises_validation_error():
            raise ValidationError("Invalid input")

        with pytest.raises(ValidationError):
            retry_with_backoff(
                raises_validation_error,
                retryable_exceptions=(DependencyError,)
            )  # Should not retry ValidationError


class TestCircuitBreaker:
    """Test circuit breaker pattern."""

    def test_circuit_opens_after_threshold_failures(self):
        """Circuit should open after failure_threshold consecutive failures."""
        circuit = CircuitBreaker(failure_threshold=3, recovery_timeout=timedelta(seconds=1))

        def failing_func():
            raise DependencyError("test_service", Exception("Failure"))

        # Execute until circuit opens
        for i in range(3):
            with pytest.raises(DependencyError):
                circuit.call(failing_func)

        # 4th call should fail immediately (circuit open)
        with pytest.raises(DependencyError) as exc_info:
            circuit.call(failing_func)

        assert "circuit_breaker" in str(exc_info.value)

    def test_circuit_half_opens_after_recovery_timeout(self):
        """Circuit should test recovery after timeout."""
        circuit = CircuitBreaker(failure_threshold=2, recovery_timeout=timedelta(milliseconds=100))

        def failing_func():
            raise DependencyError("test_service", Exception("Failure"))

        # Open the circuit
        for i in range(2):
            with pytest.raises(DependencyError):
                circuit.call(failing_func)

        # Wait for recovery timeout
        time.sleep(0.15)

        # Next call should attempt (HALF_OPEN state)
        with pytest.raises(DependencyError):
            circuit.call(failing_func)  # Fails again, back to OPEN

    def test_circuit_closes_on_successful_recovery(self):
        """Circuit should close after successful request in HALF_OPEN state."""
        circuit = CircuitBreaker(failure_threshold=2, recovery_timeout=timedelta(milliseconds=100))
        call_count = [0]

        def sometimes_fails():
            call_count[0] += 1
            if call_count[0] <= 2:
                raise DependencyError("test_service", Exception("Failure"))
            return "success"

        # Open the circuit (2 failures)
        for i in range(2):
            with pytest.raises(DependencyError):
                circuit.call(sometimes_fails)

        # Wait for recovery timeout
        time.sleep(0.15)

        # Successful call should close circuit
        result = circuit.call(sometimes_fails)
        assert result == "success"

        # Subsequent calls should work normally
        result = circuit.call(lambda: "still working")
        assert result == "still working"
```

---

## **15. MIGRATION PATH**

### **15.1 Adoption Strategy**

**For New Implementations:**
1. Import `SynaraError` hierarchy from `syn/errors/__init__.py`
2. Raise specific exception classes (ValidationError, AuthorizationError, etc.)
3. Include `correlation_id` in all error contexts
4. Use SCG-001 templates for automatic ERR-001 compliance
5. Run LST-001 validation to verify error handling patterns

**For Existing Systems:**
1. **Audit Current Error Handling** (Week 1)
   - Scan codebase for bare `except` clauses
   - Identify custom exception classes not inheriting from SynaraError
   - Find error messages that may expose sensitive information

2. **Migrate Exception Classes** (Week 2-3)
   - Replace generic `Exception` with `SynaraError` subclasses
   - Add correlation_id to all exception contexts
   - Update error-to-HTTP-status mappings

3. **Implement Retry and Circuit Breakers** (Week 4-5)
   - Identify external dependencies requiring circuit breakers
   - Add retry logic to Celery tasks
   - Configure exponential backoff parameters

4. **Security Hardening** (Week 6)
   - Audit error messages for information disclosure
   - Implement constant-time authentication error responses
   - Add sanitization layer for client-facing errors

5. **Testing and Validation** (Week 7-8)
   - Run ERR-001 compliance test suite
   - Security review of error messages
   - Load test retry and circuit breaker logic

### **15.2 Rollout Phases**

**Phase 1: Core Infrastructure** (Weeks 1-2)
- [ ] Deploy `SynaraError` exception hierarchy to production
- [ ] Implement `get_correlation_id()` and `set_correlation_id()` context management
- [ ] Add custom DRF exception handler per §8.1
- [ ] Deploy LST-001 error handling validation rules

**Phase 2: Layer-Specific Migration** (Weeks 3-5)
- [ ] **Layer 1 (API)**: Update all views to use ERR-001 error responses
- [ ] **Layer 2 (Governance)**: Standardize ValidationError and AuthorizationError
- [ ] **Layer 7 (Primitives)**: Return PrimitiveOutcome with error details
- [ ] **Layer 8 (Database)**: Wrap IntegrityError/OperationalError in SynaraError

**Phase 3: Reliability Enhancements** (Weeks 6-7)
- [ ] Deploy circuit breakers for external services (email, payment, etc.)
- [ ] Add retry logic to all Celery tasks
- [ ] Configure error callbacks for task failure handling
- [ ] Implement fallback strategies for degraded mode

**Phase 4: Observability and Security** (Week 8)
- [ ] Deploy error monitoring dashboards (error rate by category)
- [ ] Conduct security review of all error messages
- [ ] Implement timing attack mitigation for authentication
- [ ] Configure alerts for circuit breaker openings

### **15.3 Success Criteria**

**Completion Criteria:**
- [ ] 100% of API endpoints return ERR-001 compliant error responses
- [ ] All custom exceptions inherit from SynaraError
- [ ] Correlation ID propagates across all SBL-001 layers
- [ ] Circuit breakers deployed for ≥5 critical external dependencies
- [ ] LST-001 validation passes with zero ERR-001 violations
- [ ] Security review confirms no information disclosure in errors

**Quality Metrics:**
- Error categorization accuracy ≥ 95%
- Correlation ID coverage ≥ 99% of requests
- Circuit breaker effectiveness: P95 latency reduced by ≥30% during dependency failures
- No PCI/PHI/PII data in error logs (security audit)

---

## **16. ACCEPTANCE CRITERIA**

### **16.1 Implementation Completeness**

<!-- checklist: acceptance-criteria | status: 0% -->
ERR-001 is considered **fully implemented** when:

**Core Requirements:**
- [x] All custom exceptions inherit from SynaraError base class
- [x] Exception handler integrated with DRF (API-001 §9)
- [x] Error logging integrated with AUD-001 §4
- [ ] Correlation ID propagated across all layers with ≥99% coverage
- [ ] Retry logic implemented for transient errors per §7.1 decision matrix
- [ ] Circuit breakers deployed for critical dependencies (≥5 services)
- [ ] SCG-001 templates include ERR-001 error handling patterns
- [ ] LST-001 validation rules enforce ERR-001 compliance

**Layer Integration:**
- [ ] Layer 1 (API): All views return ERR-001 formatted errors with correlation_id headers
- [ ] Layer 2 (Governance): ValidationError and AuthorizationError used consistently
- [ ] Layer 7 (Executor): Primitives return PrimitiveOutcome with error details
- [ ] Layer 8 (Persistence): Database errors wrapped in DependencyError/ConflictError

**Security:**
- [ ] No sensitive data (passwords, tokens, PII) in error messages
- [ ] Authentication errors use constant-time responses (§11.3)
- [ ] Error message sanitization layer prevents information disclosure
- [ ] Security review approved all client-facing error messages

### **16.2 Quality Gates**

**Code Quality:**
- [ ] Test coverage ≥95% for error handling paths
- [ ] Zero bare `except` clauses (LST-001 rule ERR-001-002)
- [ ] All exception handlers log errors (LST-001 rule ERR-001-001)
- [ ] All SynaraError raises include correlation_id (LST-001 rule ERR-001-003)

**Documentation:**
- [ ] All error codes cataloged in `docs/error_codes.md`
- [ ] SCG-001 templates documented in §12.2
- [ ] Anti-patterns documented with ✅/❌ examples (§13)
- [ ] Migration guide complete with phase-by-phase rollout plan

**Observability:**
- [ ] Monitoring dashboard tracks error rates by category
- [ ] Alerts configured for critical error rate thresholds
- [ ] Circuit breaker state changes emit EVT-001 events
- [ ] Correlation IDs link errors to CTG causality graph

**Performance:**
- [ ] Retry logic reduces transient error impact by ≥70%
- [ ] Circuit breakers prevent cascading failures (P95 latency ≤2x normal)
- [ ] Error handling overhead ≤5ms per request (P95)
- [ ] Correlation context management overhead ≤1ms per request

### **16.3 Validation Evidence**

**Required Artifacts:**
- [ ] Test suite execution report (≥95% coverage, all passing)
- [ ] Security review sign-off (no information disclosure)
- [ ] Performance benchmark results (retry/circuit breaker effectiveness)
- [ ] LST-001 validation report (zero ERR-001 violations)
- [ ] Error rate monitoring dashboard screenshot (last 30 days)
- [ ] Correlation ID coverage report (≥99% of requests)

**Approval Checklist:**
- [ ] Technical review approved (lead architect)
- [ ] Security review approved (security team)
- [ ] Compliance review approved (compliance officer)
- [ ] Standards board approved (ERR-001 v1.0 ratification)

---

## **17. COMPLIANCE MAPPING**

### **17.1 ISO 9001:2015 Quality Management**

<!-- table: iso-9001-compliance -->
| ISO Clause | ERR-001 Section | Implementation | Evidence |
|------------|-----------------|----------------|----------|
| §10.1 Nonconformity | §4 Error Taxonomy | Error categorization by type, severity, category | Error monitoring dashboard |
| §10.2 Corrective Action | §7 Retry Strategies | Automated recovery (retry, circuit breaker, fallback) | Retry success rate ≥70% |
| §10.2 Root Cause Analysis | §6.2 Error Correlation | Correlation ID links errors to root cause via CTG | 99% correlation coverage |

### **17.2 ISO 27001:2022 Information Security**

<!-- table: iso-27001-compliance -->
| ISO 27001 Control | ERR-001 Section | Implementation | Evidence |
|-------------------|-----------------|----------------|----------|
| A.12.6.1 Vulnerabilities | §11.1 Information Disclosure | Safe error messages, no internal details exposed | Security review sign-off |
| A.16.1.5 Incident Response | §6.2 Error Correlation | Correlation ID enables incident tracing | CTG integration |
| A.16.1.7 Collection of Evidence | §8.2 Error Logging | Comprehensive logging per AUD-001 | 7-year retention |
| A.9.2.1 User Registration | §11.3 Timing Attacks | Constant-time auth errors prevent enumeration | Security test results |

### **17.3 SOC 2 Trust Services Criteria**

<!-- table: soc2-compliance -->
| TSC Category | Criterion | ERR-001 Section | Implementation | Evidence |
|--------------|-----------|-----------------|----------------|----------|
| **CC7.2** | System Monitoring | §8.2 Error Logging | Real-time error monitoring | Dashboard |
| **CC7.3** | Incident Response | §6.2 Error Correlation | Correlation ID for incident tracking | CTG audit trail |
| **CC6.1** | Logical Access | §11.2 Sensitive Data | No credentials in error logs | Security audit |

### **17.4 Synara Standards Compliance**

<!-- table: synara-standards-compliance -->
| Synara Standard | ERR-001 Integration | Validation Method |
|----------------|---------------------|-------------------|
| **API-001 §9** | Error response format | HTTP status codes, JSON structure |
| **SBL-001 §4-8** | Layer-specific error handling | Error propagation tests |
| **AUD-001 §4** | Error logging | Log format, severity mapping |
| **EVT-001 §X** | Error events | Event emission for critical errors |
| **SEC-001 §5** | Information disclosure | Safe error messages, security review |
| **CEL-001 §4** | Task retry logic | Exponential backoff, idempotency |
| **PRM-001 §7** | Primitive error outcomes | PrimitiveOutcome with error details |
| **SCG-001 §4** | Code generation templates | Generated views include error handling |
| **LST-001 §9.3.1** | Linting rules | ERR-001-001, ERR-001-002, ERR-001-003 |

### **17.5 Compliance Evidence Repository**

**Evidence Location:** `standards/compliance/ERR-001/`

**Contents:**
- Test execution reports (pytest, coverage)
- Security review records (information disclosure audit)
- Performance benchmarks (retry, circuit breaker)
- LST-001 validation logs (linting violations)
- Error rate monitoring exports (last 12 months)
- Correlation ID coverage reports (monthly)

**Retention Period:** 7 years (ISO 27001 §A.12.4.1, SOC 2 CC7.3)

**Audit Trail:** All compliance evidence MUST link to CTG correlation IDs per AUD-001 §3 for immutable audit trail.

---

## **END OF ERR-001**

**Document Status:** APPROVED
**Version:** 1.0
**Implementation Timeline:** 8 weeks
**Next Review Date:** 2026-02-18

---

**Related Standards:**
- API-001: REST API Design (Error Response Format §9)
- AUD-001: Audit Logging (Error Logging §4)
- EVT-001: Event Taxonomy (Error Events)
- SEC-001: Security Architecture (Information Disclosure Prevention §5)
- SBL-001: Biological Layering (Layer-Specific Error Handling §4-8)
- CEL-001: Celery Task Patterns (Retry Logic §4)
- PRM-001: Primitive Architecture (Error Outcomes §7)
- REF-001: Reflex Orchestration (Reflex Error Handling)
- SCG-001: Source Code Generator (Error Handling Templates §4)
- LST-001: Linting and Static Analysis (Error Handling Rules §9.3.1)
- DOC-001: Canonical Documentation Structure (Standard Compliance v2.1)

⟡ S Y N A R A / resilient systems through disciplined error handling
