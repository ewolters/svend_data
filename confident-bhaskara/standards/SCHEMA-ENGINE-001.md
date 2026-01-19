# SCHEMA-ENGINE-001: Schema Engine API Standard

**Version:** 1.0.0
**Status:** Active
**Authors:** Claude
**Created:** 2025-12-31
**Last Updated:** 2025-12-31

---

## 1. Purpose and Scope

This standard defines the public API for Synara's Schema Engine, enabling
external consumers to leverage schema matching, drift analysis, compliance
mapping, and semantic inference capabilities.

### 1.1 Scope

- Schema comparison and compatibility scoring
- Schema drift detection and breaking change analysis
- Regulatory compliance mapping
- M&A integration field mapping
- Legacy field semantic inference
- Compatibility matrix computation

### 1.2 Non-Scope

- Internal reflex pipeline schema mapping (covered by SCHEMA-MAPPER-001)
- R-Bridge type conversion (covered by R-BRIDGE-001)
- Event schema registration (covered by EVT-001)

---

## 2. Normative References

- EVT-CATALOG-001: Event Schema Catalog
- SCHEMA-MAPPER-001: Visual Schema Mapper
- API-001: REST API Standards
- SRX-001: Serializer Boundaries
- SEC-001 §5.2: Multi-Tenant Isolation

---

## 3. Architecture

### 3.1 Component Diagram

```
┌──────────────────────────────────────────────────────────────┐
│                     API Layer                                 │
│  syn/api/schema_engine/                                       │
│  ├── views.py          (DRF APIViews)                        │
│  ├── serializers.py    (Input/Output validation)             │
│  └── urls.py           (Route definitions)                   │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│                   Service Layer                               │
│  cognition/schema_engine_api.py                               │
│  └── SchemaEngineService                                      │
│      ├── compare_schemas()                                    │
│      ├── analyze_drift()                                      │
│      ├── map_to_compliance()                                  │
│      ├── map_for_integration()                                │
│      ├── infer_field_semantics()                              │
│      └── compute_matrix()                                     │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│                    Core Engine                                │
│  cognition/schema_matcher.py                                  │
│  └── EventPrimitiveSchemaComparer                             │
│      ├── compare()                                            │
│      ├── _match_exact_name()                                  │
│      ├── _match_semantic_name()                               │
│      ├── _check_type_compatibility()                          │
│      └── _calculate_overall_confidence()                      │
└──────────────────────────────────────────────────────────────┘
```

### 3.2 Thread Safety

All components are stateless and thread-safe. Create one `SchemaEngineService`
instance per request or reuse across threads.

---

## 4. API Endpoints

### 4.1 Schema Compare

**Endpoint:** `POST /api/v1/schema-engine/compare/`

**Purpose:** Compare two schemas with confidence scoring.

**Request:**
```json
{
  "source_schema": {"type": "object", "properties": {...}},
  "target_schema": {"type": "object", "properties": {...}},
  "source_name": "api_v1_response",
  "target_name": "api_v2_request"
}
```

**Response:**
```json
{
  "source_name": "api_v1_response",
  "target_name": "api_v2_request",
  "confidence_score": 0.85,
  "confidence_tier": "suggested",
  "field_mappings": [
    {
      "source_field": "user_id",
      "target_field": "userId",
      "confidence": 0.95,
      "strategy": "semantic",
      "type_compatible": true,
      "constraint_compatible": true
    }
  ],
  "unmapped_source_fields": ["legacy_field"],
  "unmapped_target_fields": ["new_field"],
  "warnings": [],
  "lossy_conversions": []
}
```

### 4.2 Drift Analysis

**Endpoint:** `POST /api/v1/schema-engine/drift-analysis/`

**Purpose:** Detect schema drift between versions.

**Request:**
```json
{
  "baseline_schema": {"type": "object", "properties": {...}},
  "current_schema": {"type": "object", "properties": {...}},
  "baseline_name": "v1.0.0",
  "current_name": "v2.0.0"
}
```

**Response:**
```json
{
  "baseline_name": "v1.0.0",
  "current_name": "v2.0.0",
  "total_changes": 5,
  "breaking_changes": 2,
  "non_breaking_changes": 3,
  "changes": [
    {
      "drift_type": "field_removed",
      "field_name": "deprecated_field",
      "baseline_value": "string",
      "current_value": null,
      "severity": "high",
      "recommendation": "Field was removed. Breaking change."
    }
  ],
  "compatibility_score": 0.75,
  "is_backward_compatible": false
}
```

### 4.3 Compliance Map

**Endpoint:** `POST /api/v1/schema-engine/compliance-map/`

**Purpose:** Map organizational data to regulatory requirements.

**Request:**
```json
{
  "data_schema": {"type": "object", "properties": {...}},
  "regulation_schema": {"type": "object", "required": [...], "properties": {...}},
  "data_source_name": "customer_records",
  "regulation_name": "GDPR Article 30"
}
```

**Response:**
```json
{
  "regulation_name": "GDPR Article 30",
  "data_source_name": "customer_records",
  "compliance_status": "partial",
  "coverage_percentage": 85.0,
  "gaps": [
    {
      "required_field": "retention_period",
      "status": "missing",
      "mapped_from": null,
      "confidence": 0.0,
      "recommendation": "No mapping. Manual collection needed."
    }
  ],
  "mappings": [...],
  "recommendations": [
    "Address 1 compliance gap before certification."
  ]
}
```

### 4.4 Integration Map

**Endpoint:** `POST /api/v1/schema-engine/integration-map/`

**Purpose:** Generate field mappings for M&A integration.

**Request:**
```json
{
  "source_schema": {"type": "object", "properties": {...}},
  "target_schema": {"type": "object", "properties": {...}},
  "source_system": "acquired_co",
  "target_system": "parent_co"
}
```

**Response:**
```json
{
  "source_system": "acquired_co",
  "target_system": "parent_co",
  "total_source_fields": 25,
  "total_target_fields": 30,
  "auto_mapped": 18,
  "needs_review": 5,
  "unmapped": 7,
  "mappings": [
    {
      "source_field": "cust_id",
      "target_field": "customer_id",
      "confidence": 0.95,
      "match_strategy": "semantic",
      "needs_review": false,
      "transform_suggestion": "RENAME: cust_id → customer_id",
      "notes": ""
    }
  ],
  "unmapped_source": [...],
  "unmapped_target": [...]
}
```

### 4.5 Infer Semantics

**Endpoint:** `POST /api/v1/schema-engine/infer-semantics/`

**Purpose:** Infer semantic meaning from legacy field names.

**Request:**
```json
{
  "field_name": "CUST_NO",
  "max_results": 5
}
```

**Response:**
```json
{
  "input_field": "CUST_NO",
  "top_inferences": [
    {
      "field_name": "CUST_NO",
      "semantic_category": "identity",
      "canonical_name": "customer_id",
      "confidence": 0.85,
      "reasoning": "Possible abbreviation of 'customer_id'"
    }
  ],
  "best_guess": {
    "field_name": "CUST_NO",
    "semantic_category": "identity",
    "canonical_name": "customer_id",
    "confidence": 0.85,
    "reasoning": "Possible abbreviation of 'customer_id'"
  }
}
```

### 4.6 Compatibility Matrix

**Endpoint:** `POST /api/v1/schema-engine/matrix/`

**Purpose:** Compute full compatibility matrix for multiple schemas.

**Request:**
```json
{
  "sources": [
    {"name": "source_a", "schema": {...}},
    {"name": "source_b", "schema": {...}}
  ],
  "targets": [
    {"name": "target_x", "schema": {...}},
    {"name": "target_y", "schema": {...}}
  ]
}
```

**Response:**
```json
{
  "matrix": [
    {
      "source": "source_a",
      "target": "target_x",
      "confidence_score": 0.92,
      "confidence_tier": "auto",
      "mapped_fields": 15,
      "unmapped_source": 2,
      "unmapped_target": 1,
      "lossy_conversions": 0
    }
  ],
  "total_comparisons": 4
}
```

---

## 5. Confidence Scoring

### 5.1 Confidence Tiers

| Tier | Score Range | Meaning |
|------|-------------|---------|
| auto | ≥ 0.90 | Safe for automated mapping |
| suggested | 0.60 - 0.89 | Recommend human review |
| manual | < 0.60 | Requires manual mapping |

### 5.2 Matching Strategies

| Strategy | Base Confidence | Description |
|----------|----------------|-------------|
| exact | 0.95 | Field names match exactly |
| semantic | 0.85 | Fields map to same semantic category |
| type_similar | 0.60 | Compatible types + similar names |
| weak | 0.50 | Shared suffix/prefix |
| nested | 0.75 | Nested path matches flat name |

### 5.3 Confidence Calculation

```
weighted_score = Σ(mapping.confidence × field_weight)
total_weight = Σ(field_weight)

For required fields: weight = 2.0
For optional fields: weight = 1.0
For unmapped required: weight = 3.0, score = 0.0

confidence = weighted_score / total_weight
```

---

## 6. Invariants

### INV-SCHEMA-ENGINE-001: Tenant Isolation
All operations MUST respect tenant boundaries. Tenant ID MUST be extracted
from the authenticated request context.

### INV-SCHEMA-ENGINE-002: Schema Validation
Input schemas MUST be valid JSON Schema format. Invalid schemas MUST return
HTTP 400 with descriptive error.

### INV-SCHEMA-ENGINE-003: Idempotency
All operations are read-only and idempotent. Same inputs MUST produce
identical outputs.

### INV-SCHEMA-ENGINE-004: No Side Effects
Schema engine operations MUST NOT modify any database state or emit events.
They are pure computations.

---

## 7. Security Considerations

### 7.1 Authentication
All endpoints require authentication via JWT token (SEC-001 §4).

### 7.2 Authorization
Access is granted to authenticated users. Future versions may add
role-based restrictions.

### 7.3 Input Validation
All schemas are validated before processing. Maximum schema size
SHOULD be enforced to prevent DoS.

### 7.4 Output Sanitization
Field names and values in responses are passed through unchanged.
Consumers should sanitize before display.

---

## 8. Performance

### 8.1 SLOs

| Operation | Target | Max |
|-----------|--------|-----|
| Single comparison | 10ms | 100ms |
| Matrix (10×10) | 200ms | 1s |
| Matrix (100×100) | 2s | 10s |

### 8.2 Caching

Comparison results MAY be cached by schema hash. Cache key:
```
sha256(source_schema) + sha256(target_schema) + tenant_id
```

TTL: 1 hour (schemas rarely change)

---

## 9. Related Documentation

- `docs/capabilities/SCHEMA_ENGINE_CAPABILITIES.md`: Usage guide
- `cognition/schema_matcher.py`: Core implementation
- `cognition/schema_engine_api.py`: Service layer
- `syn/api/schema_engine/`: API layer

---

## 10. Changelog

### v1.0.0 (2025-12-31)
- Initial release
- Six capability endpoints
- Full documentation and standard
