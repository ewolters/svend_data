⟡ **CACHE-001: CACHING PATTERNS STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-18
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- DB-001 ≥ 1.0 (Database Patterns - Query Optimization)
- API-001 ≥ 1.0 (REST API Design - Conditional Requests §15)
- SEC-001 ≥ 1.0 (Security Architecture - Multi-Tenancy)
- ERR-001 ≥ 1.0 (Error Handling - Fallback Strategies)
- LOG-001 ≥ 1.0 (General Logging - Performance Metrics)
- DOC-001 ≥ 2.0 (Canonical Documentation Structure)
- ISO 9001:2015 §8.5 (Production Process Control)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

CACHE-001 defines the **Caching Patterns Standard** for Synara—a comprehensive framework for implementing caching strategies that improve performance while maintaining data consistency, security, and observability.

This standard establishes:
- **Cache layers** (application, distributed, HTTP/CDN)
- **Cache strategies** (cache-aside, write-through, write-behind)
- **Invalidation patterns** (TTL, event-based, manual)
- **Multi-tenancy** requirements for secure cache isolation
- **Performance targets** and monitoring
- **Integration patterns** with Django, Redis, and external services

**Core Principle:**

> Cache aggressively, invalidate precisely. Performance gains must never compromise data consistency or security.

### **1.2 What is Caching?**

**Caching** is storing computed results or frequently accessed data in fast-access storage to reduce:
- Database query load (DB-001 integration)
- External API calls (reduce latency and costs)
- Expensive computations (avoid repeated work)

**Cache Hit vs. Miss:**
- **Cache Hit**: Data found in cache, served immediately
- **Cache Miss**: Data not in cache, fetch from source and cache for future requests

### **1.3 Scope**

**Applies to:**
- Django application caching (views, querysets, templates)
- Redis distributed caching
- HTTP response caching (ETags, Cache-Control headers)
- External API response caching
- Computed result caching (reports, aggregations)

**Does NOT apply to:**
- CDN configuration (infrastructure layer)
- Browser caching (client-side standard)
- Database query plans (managed by database)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

**DB-001: Database Patterns Standard**
- §11: Query Optimization
- Required for cache vs. database tradeoffs

**API-001: REST API Design Standard**
- §15: Conditional Requests (ETag, If-None-Match)
- Required for HTTP caching

**SEC-001: Security Architecture Standard**
- §12.3: Tenant Isolation
- Required for multi-tenant cache security

**ERR-001: Error Handling Standard**
- §7.2: Fallback Strategies
- Required for cache failure handling

**LOG-001: General Logging Standard**
- §7: Performance Considerations
- Required for cache performance logging

---

## **3. TERMINOLOGY**

### **3.1 Core Caching Terms**

**Cache Key**
- Unique identifier for cached data
- Pattern: `{namespace}:{entity_type}:{identifier}`
- Example: `synara:document:123:v2`

**Time-to-Live (TTL)**
- Duration before cache entry expires
- After TTL, entry is evicted or marked stale

**Cache Invalidation**
- Process of removing or updating stale cache entries
- Triggered by data changes, TTL expiration, or manual flush

**Cache Warming**
- Pre-populating cache with anticipated data
- Prevents cache misses after deployment or cache flush

**Cache Stampede**
- Multiple requests simultaneously fetch and cache same data
- Occurs when popular cache entry expires under high load

---

## **4. CACHE LAYERS**

### **4.1 Cache Layer Architecture**

```
┌─────────────────────────────────────────┐
│  Layer 1: Local Memory Cache            │  ← Fastest, request-scoped
│  (Django per-request cache)             │
├─────────────────────────────────────────┤
│  Layer 2: Distributed Cache             │  ← Shared, persistent
│  (Redis)                                │
├─────────────────────────────────────────┤
│  Layer 3: Database                      │  ← Source of truth
│  (PostgreSQL)                           │
└─────────────────────────────────────────┘
```

### **4.2 Cache Layer Selection**

| Layer | Scope | TTL | Use Case |
|-------|-------|-----|----------|
| **Local** | Single request | Request lifetime | Repeated computations in single request |
| **Redis** | All servers | Seconds to hours | User sessions, API responses, computed results |
| **Database** | Persistent | Infinite | Source of truth, fallback when cache misses |

---

## **5. CACHING STRATEGIES**

### **5.1 Cache-Aside (Lazy Loading)**

**Pattern:** Application checks cache, fetches from DB on miss, then caches result.

```python
from django.core.cache import cache
import logging

logger = logging.getLogger(__name__)


def get_document(document_id: str, tenant_id: str):
    """
    Retrieve document using cache-aside pattern.

    Cache key includes tenant_id for isolation (SEC-001).
    """
    cache_key = f"synara:document:{tenant_id}:{document_id}"

    # Try cache first
    document = cache.get(cache_key)
    if document is not None:
        logger.debug("Cache hit", extra={"context": {"cache_key": cache_key}})
        return document

    # Cache miss - fetch from database
    logger.info("Cache miss", extra={"context": {"cache_key": cache_key}})
    document = Document.objects.get(id=document_id, tenant_id=tenant_id)

    # Cache for 5 minutes
    cache.set(cache_key, document, timeout=300)

    return document
```

**Pros:**
- Simple to implement
- Only caches requested data
- Cache failures don't block application

**Cons:**
- Cache misses cause latency spikes
- Susceptible to cache stampede

### **5.2 Write-Through**

**Pattern:** Write to cache and database simultaneously.

```python
def create_document(data: dict, tenant_id: str):
    """Create document with write-through caching."""
    # Write to database
    document = Document.objects.create(tenant_id=tenant_id, **data)

    # Write to cache immediately
    cache_key = f"synara:document:{tenant_id}:{document.id}"
    cache.set(cache_key, document, timeout=300)

    logger.info("Document created and cached", extra={
        "context": {"document_id": str(document.id), "tenant_id": tenant_id}
    })

    return document
```

**Pros:**
- Cache always consistent with database
- No cache miss penalty on reads after write

**Cons:**
- Slower writes (two operations)
- May cache data that's never read

### **5.3 Write-Behind (Write-Back)**

**Pattern:** Write to cache immediately, persist to database asynchronously.

```python
from celery import shared_task

def update_document_async(document_id: str, data: dict, tenant_id: str):
    """Update document with write-behind caching."""
    cache_key = f"synara:document:{tenant_id}:{document_id}"

    # Update cache immediately
    document = cache.get(cache_key)
    if document:
        for key, value in data.items():
            setattr(document, key, value)
        cache.set(cache_key, document, timeout=300)

    # Persist to database asynchronously
    persist_document.delay(document_id, data, tenant_id)

    return document


@shared_task
def persist_document(document_id: str, data: dict, tenant_id: str):
    """Background task to persist cached changes."""
    Document.objects.filter(id=document_id, tenant_id=tenant_id).update(**data)
    logger.info("Document persisted from cache", extra={
        "context": {"document_id": document_id}
    })
```

**Pros:**
- Fastest writes (cache-speed)
- Batching potential for multiple updates

**Cons:**
- Risk of data loss if cache fails before persistence
- Complex error handling

**Recommendation:** Use write-through for critical data, write-behind only for high-frequency, low-criticality updates.

---

## **6. CACHE INVALIDATION**

### **6.1 TTL-Based Invalidation**

**Pattern:** Cache entries expire after fixed duration.

```python
# Short TTL for frequently changing data
cache.set("user:session:123", session_data, timeout=900)  # 15 minutes

# Long TTL for stable data
cache.set("config:feature_flags", flags, timeout=3600)  # 1 hour

# Very long TTL for rarely changing data
cache.set("tenant:settings:tenant-123", settings, timeout=86400)  # 24 hours
```

**TTL Guidelines:**

| Data Type | TTL | Rationale |
|-----------|-----|-----------|
| User sessions | 15 min | Balance UX and security |
| API responses | 5 min | Fresh data, tolerate staleness |
| Configuration | 1 hour | Infrequent changes |
| Static content | 24 hours | Rarely changes |
| Computed reports | 30 min | Expensive to compute, tolerate staleness |

### **6.2 Event-Based Invalidation**

**Pattern:** Invalidate cache when underlying data changes.

```python
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver


@receiver(post_save, sender=Document)
def invalidate_document_cache(sender, instance, **kwargs):
    """Invalidate document cache on save."""
    cache_key = f"synara:document:{instance.tenant_id}:{instance.id}"
    cache.delete(cache_key)

    logger.info("Cache invalidated", extra={
        "context": {
            "cache_key": cache_key,
            "trigger": "post_save",
        }
    })


@receiver(post_delete, sender=Document)
def invalidate_document_cache_on_delete(sender, instance, **kwargs):
    """Invalidate document cache on delete."""
    cache_key = f"synara:document:{instance.tenant_id}:{instance.id}"
    cache.delete(cache_key)
```

**Pros:**
- Cache always reflects current data
- No stale data served

**Cons:**
- More complex implementation
- Increased invalidation overhead

### **6.3 Tag-Based Invalidation**

**Pattern:** Group related cache entries with tags for bulk invalidation.

```python
from django.core.cache import cache


def cache_with_tags(cache_key: str, value, tags: list[str], timeout: int):
    """Cache value with associated tags."""
    # Store main value
    cache.set(cache_key, value, timeout=timeout)

    # Associate cache key with each tag
    for tag in tags:
        tag_key = f"cache_tag:{tag}"
        tagged_keys = cache.get(tag_key, set())
        tagged_keys.add(cache_key)
        cache.set(tag_key, tagged_keys, timeout=timeout)


def invalidate_by_tag(tag: str):
    """Invalidate all cache entries with given tag."""
    tag_key = f"cache_tag:{tag}"
    tagged_keys = cache.get(tag_key, set())

    for cache_key in tagged_keys:
        cache.delete(cache_key)

    cache.delete(tag_key)

    logger.info("Tag invalidated", extra={
        "context": {"tag": tag, "keys_invalidated": len(tagged_keys)}
    })


# Usage
cache_with_tags(
    cache_key="document:123",
    value=document,
    tags=["tenant:tenant-456", "user:user-789"],
    timeout=300
)

# Invalidate all documents for tenant
invalidate_by_tag("tenant:tenant-456")
```

---

## **7. MULTI-TENANT CACHE ISOLATION**

### **7.1 Tenant-Scoped Cache Keys**

**Requirement:** All cache keys MUST include tenant_id to prevent cross-tenant data leakage (SEC-001).

```python
def make_cache_key(entity_type: str, entity_id: str, tenant_id: str, version: str = "v1") -> str:
    """
    Generate tenant-isolated cache key.

    Format: synara:{entity_type}:{tenant_id}:{entity_id}:{version}
    """
    if not tenant_id:
        raise ValueError("tenant_id required for cache key (SEC-001 compliance)")

    return f"synara:{entity_type}:{tenant_id}:{entity_id}:{version}"


# Usage
cache_key = make_cache_key(
    entity_type="document",
    entity_id="123",
    tenant_id="tenant-456",
    version="v1"
)
# Result: "synara:document:tenant-456:123:v1"
```

### **7.2 Cache Key Validation**

```python
def validate_cache_key(cache_key: str, expected_tenant_id: str):
    """
    Validate cache key contains correct tenant_id.

    Prevents tenant isolation bugs.
    """
    parts = cache_key.split(":")
    if len(parts) < 4:
        raise ValueError(f"Invalid cache key format: {cache_key}")

    actual_tenant_id = parts[2]
    if actual_tenant_id != expected_tenant_id:
        raise SecurityError(
            f"Tenant mismatch: expected {expected_tenant_id}, got {actual_tenant_id}"
        )

    return True
```

---

## **8. CACHE STAMPEDE PREVENTION**

### **8.1 Probabilistic Early Expiration**

**Pattern:** Refresh cache probabilistically before TTL expires.

```python
import random
import time


def get_with_early_expiration(cache_key: str, fetch_func, ttl: int = 300, beta: float = 1.0):
    """
    Get from cache with probabilistic early expiration.

    Args:
        cache_key: Cache key
        fetch_func: Function to fetch data on miss
        ttl: Time to live in seconds
        beta: Early expiration factor (higher = more aggressive)
    """
    result = cache.get(cache_key, version=None)

    if result is None:
        # Cache miss - fetch and store
        result = fetch_func()
        cache.set(cache_key, result, timeout=ttl)
        return result

    # Check if we should refresh early
    # Formula: random() * beta * log(ttl) > time_since_stored
    cached_time = cache.get(f"{cache_key}:timestamp")
    if cached_time:
        delta = time.time() - cached_time
        if delta * random.random() * beta > ttl:
            # Refresh cache asynchronously
            refresh_cache_async.delay(cache_key, fetch_func, ttl)

    return result
```

### **8.2 Lock-Based Stampede Prevention**

**Pattern:** Use distributed lock to ensure only one process rebuilds cache.

```python
from django.core.cache import cache
import time


def get_with_lock(cache_key: str, fetch_func, ttl: int = 300, lock_timeout: int = 10):
    """
    Get from cache with distributed lock on miss.

    Prevents cache stampede by ensuring only one process fetches data.
    """
    result = cache.get(cache_key)
    if result is not None:
        return result

    # Cache miss - try to acquire lock
    lock_key = f"{cache_key}:lock"
    lock_acquired = cache.add(lock_key, "locked", timeout=lock_timeout)

    if lock_acquired:
        try:
            # We have the lock - fetch and cache
            result = fetch_func()
            cache.set(cache_key, result, timeout=ttl)
            return result
        finally:
            # Release lock
            cache.delete(lock_key)
    else:
        # Lock held by another process - wait and retry
        time.sleep(0.1)
        result = cache.get(cache_key)
        if result is not None:
            return result

        # Still no cache - fetch without caching (fallback)
        return fetch_func()
```

---

## **9. PERFORMANCE AND MONITORING**

### **9.1 Cache Performance Metrics**

**Key Metrics:**

```python
from dataclasses import dataclass
from typing import Optional


@dataclass
class CacheMetrics:
    """Cache performance metrics."""
    hits: int = 0
    misses: int = 0
    sets: int = 0
    deletes: int = 0
    errors: int = 0

    @property
    def hit_rate(self) -> float:
        """Calculate cache hit rate."""
        total = self.hits + self.misses
        return self.hits / total if total > 0 else 0.0

    @property
    def miss_rate(self) -> float:
        """Calculate cache miss rate."""
        return 1.0 - self.hit_rate


# Track metrics
def track_cache_operation(operation: str, cache_key: str, hit: Optional[bool] = None):
    """Track cache operation for monitoring."""
    logger.info(f"Cache {operation}", extra={
        "context": {
            "operation": operation,
            "cache_key": cache_key,
            "hit": hit,
        }
    })
```

**Target Metrics:**
- Hit Rate: > 80% (good), > 90% (excellent)
- Miss Rate: < 20%
- Average Latency: < 5ms for cache hit
- P99 Latency: < 20ms

### **9.2 Cache Size Monitoring**

```python
def get_cache_size_estimate() -> dict:
    """Estimate cache size and key count."""
    # Redis-specific example
    import redis
    r = redis.Redis()

    return {
        "keys": r.dbsize(),
        "memory_used_bytes": r.info("memory")["used_memory"],
        "memory_used_mb": r.info("memory")["used_memory"] / 1024 / 1024,
        "eviction_policy": r.config_get("maxmemory-policy"),
    }
```

---

## **10. INTEGRATION PATTERNS**

### **10.1 Django View Caching**

```python
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator


@cache_page(60 * 5)  # Cache for 5 minutes
def document_list_view(request):
    """List documents with HTTP caching."""
    documents = Document.objects.filter(tenant_id=request.tenant.id)
    return render(request, "documents.html", {"documents": documents})


# Class-based view
class DocumentDetailView(DetailView):
    model = Document

    @method_decorator(cache_page(60 * 5))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
```

### **10.2 QuerySet Caching**

```python
def get_cached_queryset(queryset, cache_key: str, timeout: int = 300):
    """Cache Django queryset results."""
    cached = cache.get(cache_key)
    if cached is not None:
        return cached

    # Evaluate queryset and cache
    results = list(queryset)
    cache.set(cache_key, results, timeout=timeout)

    return results


# Usage
cache_key = f"documents:{tenant_id}:active"
documents = get_cached_queryset(
    Document.objects.filter(tenant_id=tenant_id, is_active=True),
    cache_key=cache_key,
    timeout=300
)
```

### **10.3 API Response Caching**

```python
from rest_framework.decorators import api_view
from django.core.cache import cache


@api_view(["GET"])
def api_documents_list(request):
    """API endpoint with response caching."""
    tenant_id = request.user.tenant_id
    cache_key = f"api:documents:{tenant_id}:list"

    # Try cache first
    cached_response = cache.get(cache_key)
    if cached_response:
        return Response(cached_response)

    # Generate response
    documents = Document.objects.filter(tenant_id=tenant_id)
    serializer = DocumentSerializer(documents, many=True)
    response_data = serializer.data

    # Cache for 5 minutes
    cache.set(cache_key, response_data, timeout=300)

    return Response(response_data)
```

---

## **11. ANTI-PATTERNS**

### **11.1 Caching Without TTL**

**Anti-Pattern:**
```python
# ❌ BAD: No TTL, cache grows unbounded
cache.set("data", value)
```

**Correct Pattern:**
```python
# ✅ GOOD: Always set TTL
cache.set("data", value, timeout=300)
```

### **11.2 Missing Tenant Isolation**

**Anti-Pattern:**
```python
# ❌ BAD: No tenant in key, cross-tenant leak
cache_key = f"document:{document_id}"
```

**Correct Pattern:**
```python
# ✅ GOOD: Tenant-scoped key
cache_key = f"document:{tenant_id}:{document_id}"
```

### **11.3 Caching Mutable Objects**

**Anti-Pattern:**
```python
# ❌ BAD: Mutable object, modifications affect cache
document = cache.get(cache_key)
document.title = "Modified"  # Modifies cached object!
```

**Correct Pattern:**
```python
# ✅ GOOD: Copy before modification
import copy
document = copy.deepcopy(cache.get(cache_key))
document.title = "Modified"
```

---

## **12. TESTING REQUIREMENTS**

### **12.1 Cache Testing Utilities**

```python
from django.core.cache import cache


class CacheTestMixin:
    """Mixin for cache testing."""

    def setUp(self):
        """Clear cache before each test."""
        cache.clear()

    def assertCached(self, cache_key):
        """Assert cache key exists."""
        self.assertIsNotNone(cache.get(cache_key))

    def assertNotCached(self, cache_key):
        """Assert cache key does not exist."""
        self.assertIsNone(cache.get(cache_key))


# Usage
class DocumentCacheTest(CacheTestMixin, TestCase):
    def test_document_cached_on_get(self):
        """Verify document is cached after retrieval."""
        doc = create_document(tenant_id="tenant-123")
        cache_key = f"document:tenant-123:{doc.id}"

        # First call - cache miss
        self.assertNotCached(cache_key)
        result = get_document(doc.id, "tenant-123")

        # Second call - cache hit
        self.assertCached(cache_key)
```

---

## **13. COMPLIANCE MAPPING**

### **13.1 ISO 9001:2015 Integration**

| ISO Clause | CACHE-001 Section | Compliance Evidence |
|------------|------------------|-------------------|
| 8.5 Production Control | §9 Performance Monitoring | Cache metrics tracked |

---

## **14. ACCEPTANCE CRITERIA**

### **14.1 Implementation Completeness**

- [ ] Redis configured as distributed cache backend
- [ ] All cache keys include tenant_id (SEC-001)
- [ ] TTL set for all cache entries
- [ ] Cache stampede prevention implemented for high-traffic endpoints
- [ ] Cache invalidation on data changes (signals)
- [ ] Cache metrics tracked and monitored

### **14.2 Quality Gates**

- [ ] Cache hit rate > 80%
- [ ] No cross-tenant cache leakage (security audit)
- [ ] Cache latency P99 < 20ms
- [ ] 100% test coverage for cache utilities

---

## **END OF CACHE-001**

**Document Status:** APPROVED
**Implementation Timeline:** 3 weeks
**Next Review Date:** 2026-05-18

---

**Related Standards:**
- DB-001: Database Patterns (query optimization)
- API-001: REST API Design (HTTP caching)
- SEC-001: Security Architecture (tenant isolation)
- ERR-001: Error Handling (fallback strategies)
- LOG-001: General Logging (performance metrics)
