⟡ **TRACE-001: OPENTELEMETRY INTEGRATION STANDARD**

**Version:** 1.0
**Status:** Canonical Architecture Standard
**Date:** 2025-12-12
**Supersedes:** None (Foundation Document)
**Compliance:**
- DOC-001 ≥ 3.0 (Documentation Structure)
- SBL-001 ≥ 2.0 (Biological Layering)
- SEC-001 ≥ 1.0 (Security Architecture)
- TEL-001 ≥ 1.0 (Telemetry Standard)
**Machine-Readable:** machine-readable/TRACE-001.yaml
**Related Standards:**
- TEL-001 ≥ 1.0 (Telemetry Base)
- CTG-001 ≥ 2.0 (Causal Trace Graph)
- LOG-001 ≥ 1.0 (Logging Standard)
- AUD-001 ≥ 1.1 (Audit Logging)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

TRACE-001 defines **OpenTelemetry integration patterns** for Synara:

- **Distributed tracing** across services
- **Metrics collection** and export
- **Log correlation** with trace context
- **Span propagation** patterns
- **Exporter configuration** for observability backends

### **1.2 OpenTelemetry Pillars**

| Pillar | Description | Integration |
|--------|-------------|-------------|
| **Traces** | Request flow across services | W3C Trace Context |
| **Metrics** | Quantitative measurements | Prometheus/OTLP |
| **Logs** | Structured event records | Correlated with spans |

---

## **2. TRACE CONFIGURATION**

### **2.1 Service Configuration**

```python
# syn/telemetry/otel.py
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.django import DjangoInstrumentor
from opentelemetry.instrumentation.psycopg2 import Psycopg2Instrumentor
from opentelemetry.instrumentation.redis import RedisInstrumentor

def configure_tracing(service_name: str, otlp_endpoint: str):
    """Configure OpenTelemetry tracing per TRACE-001 §2.1."""

    # Create tracer provider
    provider = TracerProvider(
        resource=Resource.create({
            SERVICE_NAME: service_name,
            SERVICE_VERSION: settings.VERSION,
            DEPLOYMENT_ENVIRONMENT: settings.ENVIRONMENT,
        })
    )

    # Configure OTLP exporter
    otlp_exporter = OTLPSpanExporter(endpoint=otlp_endpoint)
    provider.add_span_processor(BatchSpanProcessor(otlp_exporter))

    # Set as global tracer
    trace.set_tracer_provider(provider)

    # Instrument Django
    DjangoInstrumentor().instrument()

    # Instrument databases
    Psycopg2Instrumentor().instrument()
    RedisInstrumentor().instrument()
```

### **2.2 Span Context Propagation**

```python
from opentelemetry import trace
from opentelemetry.propagate import inject, extract

class TraceContext:
    """Trace context propagation per TRACE-001 §2.2."""

    @staticmethod
    def extract_from_request(request) -> Context:
        """Extract trace context from HTTP headers."""
        return extract(request.headers)

    @staticmethod
    def inject_into_headers(headers: dict) -> dict:
        """Inject trace context into outgoing headers."""
        inject(headers)
        return headers

    @staticmethod
    def get_current_trace_id() -> str:
        """Get current trace ID."""
        span = trace.get_current_span()
        if span:
            return format(span.get_span_context().trace_id, '032x')
        return None

    @staticmethod
    def get_current_span_id() -> str:
        """Get current span ID."""
        span = trace.get_current_span()
        if span:
            return format(span.get_span_context().span_id, '016x')
        return None
```

---

## **3. CUSTOM SPANS**

### **3.1 Span Decorator**

```python
from opentelemetry import trace
from functools import wraps

tracer = trace.get_tracer(__name__)

def traced(span_name: str = None, attributes: dict = None):
    """Decorator to trace function execution per TRACE-001 §3.1."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            name = span_name or f"{func.__module__}.{func.__name__}"
            with tracer.start_as_current_span(name) as span:
                # Add attributes
                if attributes:
                    for key, value in attributes.items():
                        span.set_attribute(key, value)

                try:
                    result = func(*args, **kwargs)
                    span.set_status(StatusCode.OK)
                    return result
                except Exception as e:
                    span.set_status(StatusCode.ERROR)
                    span.record_exception(e)
                    raise
        return wrapper
    return decorator
```

### **3.2 Business Span Attributes**

| Attribute | Type | Description |
|-----------|------|-------------|
| `synara.tenant_id` | string | Tenant identifier |
| `synara.user_id` | string | User identifier |
| `synara.correlation_id` | string | CTG correlation ID |
| `synara.entity_type` | string | Business entity type |
| `synara.entity_id` | string | Business entity ID |
| `synara.operation` | string | Operation name |

---

## **4. METRICS**

### **4.1 Counter Metrics**

```python
from opentelemetry import metrics

meter = metrics.get_meter(__name__)

# Request counter
request_counter = meter.create_counter(
    name="synara.requests.total",
    description="Total requests processed",
    unit="1",
)

# Error counter
error_counter = meter.create_counter(
    name="synara.errors.total",
    description="Total errors encountered",
    unit="1",
)
```

### **4.2 Histogram Metrics**

```python
# Request duration
request_duration = meter.create_histogram(
    name="synara.request.duration",
    description="Request duration in milliseconds",
    unit="ms",
)

# Database query duration
db_query_duration = meter.create_histogram(
    name="synara.db.query.duration",
    description="Database query duration",
    unit="ms",
)
```

### **4.3 Standard Metrics**

| Metric | Type | Description |
|--------|------|-------------|
| `synara.requests.total` | Counter | Total HTTP requests |
| `synara.requests.duration` | Histogram | Request latency |
| `synara.errors.total` | Counter | Total errors |
| `synara.db.queries.total` | Counter | Database queries |
| `synara.db.query.duration` | Histogram | Query latency |
| `synara.cache.hits` | Counter | Cache hits |
| `synara.cache.misses` | Counter | Cache misses |
| `synara.active.users` | Gauge | Active users |
| `synara.queue.depth` | Gauge | Task queue depth |

---

## **5. LOG CORRELATION**

### **5.1 Trace-Aware Logging**

```python
import logging
from opentelemetry import trace

class TraceContextFilter(logging.Filter):
    """Add trace context to log records per TRACE-001 §5.1."""

    def filter(self, record):
        span = trace.get_current_span()
        if span:
            ctx = span.get_span_context()
            record.trace_id = format(ctx.trace_id, '032x')
            record.span_id = format(ctx.span_id, '016x')
        else:
            record.trace_id = '0' * 32
            record.span_id = '0' * 16
        return True

# Log format with trace context
LOG_FORMAT = '%(asctime)s [%(levelname)s] [trace_id=%(trace_id)s span_id=%(span_id)s] %(name)s: %(message)s'
```

---

## **6. EXPORTER CONFIGURATION**

### **6.1 Supported Exporters**

| Backend | Exporter | Configuration |
|---------|----------|---------------|
| Jaeger | OTLP | `OTEL_EXPORTER_OTLP_ENDPOINT` |
| Zipkin | Zipkin | `OTEL_EXPORTER_ZIPKIN_ENDPOINT` |
| Datadog | OTLP | Via Datadog Agent |
| Prometheus | Prometheus | `/metrics` endpoint |
| Grafana | OTLP | Via Grafana Agent |

### **6.2 Environment Variables**

```bash
# Service identification
OTEL_SERVICE_NAME=synara-api
OTEL_SERVICE_VERSION=1.0.0

# OTLP exporter
OTEL_EXPORTER_OTLP_ENDPOINT=http://collector:4317
OTEL_EXPORTER_OTLP_PROTOCOL=grpc

# Sampling
OTEL_TRACES_SAMPLER=parentbased_traceidratio
OTEL_TRACES_SAMPLER_ARG=0.1  # 10% sampling

# Resource attributes
OTEL_RESOURCE_ATTRIBUTES=deployment.environment=production
```

---

## **7. MIDDLEWARE INTEGRATION**

### **7.1 Django Middleware**

```python
class OpenTelemetryMiddleware:
    """OpenTelemetry middleware per TRACE-001 §7.1."""

    def __init__(self, get_response):
        self.get_response = get_response
        self.tracer = trace.get_tracer(__name__)

    def __call__(self, request):
        # Extract context from headers
        context = TraceContext.extract_from_request(request)

        with self.tracer.start_as_current_span(
            f"{request.method} {request.path}",
            context=context,
            kind=SpanKind.SERVER,
        ) as span:
            # Add request attributes
            span.set_attribute("http.method", request.method)
            span.set_attribute("http.url", request.build_absolute_uri())

            if hasattr(request, 'tenant'):
                span.set_attribute("synara.tenant_id", str(request.tenant.id))

            response = self.get_response(request)

            span.set_attribute("http.status_code", response.status_code)

            return response
```

---

## **8. IMPLEMENTATION CHECKLIST**

- [ ] Install opentelemetry packages
- [ ] Configure TracerProvider
- [ ] Add Django instrumentation
- [ ] Add database instrumentation
- [ ] Configure OTLP exporter
- [ ] Add custom span decorators
- [ ] Configure metrics collection
- [ ] Add log correlation filter
- [ ] Set up trace context propagation

---

**Document Control:**
- **Author:** Claude (Systems Architect)
- **Next Review:** 2026-06-12
