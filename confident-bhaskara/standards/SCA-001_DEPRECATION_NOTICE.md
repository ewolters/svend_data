⟡ **SCA-001: DEPRECATION NOTICE**

**Original Title:** Synara Canonical Architecture
**Status:** ⚠️ DEPRECATED
**Superseded By:** [SBL-001](./SBL-001.md) (Synara Biological Layering Standard)
**Deprecation Date:** 2025-11-15
**Reason:** Architectural evolution from 4-function to 10-layer biological model

---

## **NOTICE**

**SCA-001 has been superseded and is no longer maintained.**

All references to SCA-001 should be updated to reference **SBL-001**, which provides a comprehensive replacement with enhanced capabilities.

---

## **What SCA-001 Covered**

SCA-001 defined the original **4-function canonical architecture**:

1. **Publish:** `Cortex.publish()` - Event entry point
2. **Subscribe:** `Reflex.trigger_event` - Pattern matching
3. **Execute:** `LimbicPrimitive` - Action execution
4. **Emit:** `next_emission` - Cascade propagation

This architecture established:
- Event-driven reflex automation
- Database-driven configuration (replacing code-based subscribe patterns)
- Pure function primitives
- Event cascade chains

---

## **Migration to SBL-001**

**SBL-001 expands the 4-function model into a 10-layer biological architecture:**

| SCA-001 Function | SBL-001 Layers | Enhancement |
|------------------|----------------|-------------|
| **Publish** | Layer 1 (Hypothalamus) | Event normalization, validation, correlation ID assignment |
| **Subscribe** | Layers 2-5 (Governance → Condition Eval) | Multi-stage filtering: governance, pattern matching, condition evaluation, payload mapping |
| **Execute** | Layers 6-7 (Executor → Learning) | Action execution + Bayesian learning feedback |
| **Emit** | Layers 8-10 (Memory → Cascade) | CTG recording, lineage tracking, cascade propagation |

**Key Enhancements in SBL-001:**
- **Governance Layer** - Policy enforcement before execution (CGS-1001 integration)
- **Bayesian Learning** - Confidence tracking and adaptation
- **CTG Integration** - Continuous Trust Graph lineage preservation
- **Sensory Normalization** - Event schema validation (EVT-001 compliance)
- **Memory Consolidation** - Automatic audit trail generation
- **Tenant Isolation** - Multi-tenant filtering at every layer

---

## **Updated References**

**Instead of:**
```
SCA-001 §4 (Event Flow)
SCA-001 compliance
Canonical Architecture (SCA-001)
```

**Use:**
```
SBL-001 §3 (Event Pipeline)
SBL-001 compliance
Biological Layering Architecture (SBL-001)
```

**Code Comments:**
```python
# OLD
"""Event-driven automation rule (CANONICAL ARCHITECTURE - SCA-001)."""

# NEW
"""Event-driven automation rule (BIOLOGICAL LAYERING - SBL-001)."""
```

---

## **Related Standards**

For comprehensive event architecture understanding, refer to:

- **[SBL-001](./SBL-001.md)** - Biological Layering (10-layer pipeline) - **PRIMARY REFERENCE**
- **[EVT-001](./EVT-001.md)** - Event Taxonomy & Semantic Versioning
- **[REF-001](./REF-001.md)** - Reflex Orchestration (if exists)
- **[PRM-001](./PRM-001.md)** - Primitive Architecture (if exists)

---

## **Historical Context**

SCA-001 served as Synara's foundational architecture during Phases 1-6 development, establishing:
- Database-driven reflex patterns
- Pure function execution model
- Event-driven cascade chains
- CTG lineage concepts

The evolution to SBL-001 preserves these core principles while adding:
- Multi-layer processing depth (competitive MOAT)
- Governance integration
- Bayesian confidence tracking
- Federation mesh readiness
- ISO 27001/SOC 2 compliance alignment

---

## **For More Information**

- **Primary Documentation:** [SBL-001 Standard](./SBL-001.md)
- **Architecture Overview:** [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md)
- **Implementation Guide:** [docs/QUICKSTART.md](../docs/QUICKSTART.md)
- **Audit Report:** [reports/CANON/20251116_CANON AUDIT L1.md](../reports/CANON/20251116_CANON%20AUDIT%20L1.md)

---

**Status:** Archived
**Effective Date:** 2025-11-15
**Version:** Final (1.0)

⟡ **Evolving from canonical to biological - the Synara way.**
