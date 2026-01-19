# R-BRIDGE-001: R Statistical Computing Bridge

**Version**: 1.0.0
**Status**: Active
**Created**: 2025-12-30
**Author**: Synara Core Team

## 1. Purpose

This standard defines the specification for the R Statistical Computing Bridge, a foreign execution enclave that enables R-powered primitives within the Synara cognitive pipeline.

## 2. Scope

This standard applies to:
- All R code executed by Synara primitives
- Python-R type conversions
- R function invocation patterns
- Security and isolation requirements

## 3. Critical Invariant

**Synara NEVER executes an R script. Synara executes a NAMED R FUNCTION inside a script.**

This distinction enables:
- **Explicit contracts**: Named function = explicit entrypoint
- **Input/output validation**: Function signature = contract
- **Static introspection**: Governance can reason about invocations
- **Capability scoping**: Only `canonicalize_*` in Transform primitives

## 4. Design Principles

### 4.1 Function-Centric Execution
R execution is always via named function invocation, never script execution. This ensures:
- Predictable entrypoints
- Contractual input/output
- Audit trail clarity

### 4.2 Pure Functions
R functions MUST be pure:
- Receive input, return output
- No side effects beyond declared operations
- No file system access outside sandbox
- No network access
- No global state mutation

### 4.3 Schema Validation at Boundary
R never decides admissibility:
- Inputs are validated by Pydantic before R invocation
- Outputs are validated by Pydantic after R returns
- R operates on already-mapped, already-typed data

### 4.4 Sandboxed Execution
R stays a witness, not an actor:
- Isolated execution environment
- Memory limits enforced
- Execution timeout prevents infinite loops
- No access to host filesystem beyond sandbox

### 4.5 Observable
Full telemetry for governance:
- Execution time tracked
- Memory usage tracked
- Lossy conversions flagged
- Learning drift detectable via telemetry patterns

### 4.6 Tenant Isolated
Per SEC-001 §5.2:
- R scripts scoped to tenant context
- No cross-tenant data access
- Tenant ID propagated through execution context

## 5. Function Signature Contract

Every R function invoked by Synara MUST follow this pattern:

```r
function_name <- function(input) {
    # input: Named R list with validated, schema-mapped fields
    # Returns: Named R list with output fields

    # ... function logic ...

    return(list(
        field1 = value1,
        field2 = value2
    ))
}
```

### 5.1 Input Contract
- Single argument: named R list
- All fields pre-validated by Python
- Types already converted from Python

### 5.2 Output Contract
- Returns named R list
- Structure matches declared OutputSchema
- Types convert back to Python

## 6. Capability Scoping

Functions are scoped by naming convention:

| Prefix | Usage | Capabilities |
|--------|-------|--------------|
| `canonicalize_*` | Transform primitives | Deterministic transforms only |
| `propose_*` | May emit ProposalArtifacts | Suggestion generation |
| `analyze_*` | Read-only analysis | No state changes |
| `simulate_*` | Counterfactual simulation | What-if scenarios |

### 6.1 Transform Primitives (Phase 1)
Only `canonicalize_*` functions allowed:
- Feature construction
- Deterministic normalization
- Data canonicalization

### 6.2 Learning Primitives (Phase 2)
`propose_*` and `analyze_*` functions:
- Hypothesis generation
- Statistical inference
- Pattern detection

### 6.3 Simulation Primitives (Future)
`simulate_*` functions:
- Counterfactual analysis
- What-if scenarios
- Monte Carlo simulations

## 7. Type System (§3)

### 7.1 Type Mappings

| JSON Schema | R Type |
|-------------|--------|
| string | character |
| integer | integer |
| number | numeric |
| boolean | logical |
| null | NULL |
| array | vector/list |
| object | list/data.frame |

### 7.2 Lossy Conversion Tracking

Conversions are classified as lossless or potentially lossy:

**Lossless Conversions:**
- `python:float` → `r:numeric` (IEEE 754 double)
- `python:str` → `r:character` (UTF-8)
- `python:bool` → `r:logical` (TRUE/FALSE)

**Potentially Lossy:**
- `python:int` → `r:numeric` (large int precision loss)
- `python:datetime` → `r:POSIXct` (timezone handling)
- `python:Decimal` → `r:numeric` (precision loss)
- `r:NA` → `python:None` (NA semantics lost)
- `r:factor` → `python:str` (levels lost)

### 7.3 Governance Implications
Lossy conversions are tracked in `RExecutionResult.lossy_conversions`. During audits, governance can reason about:
- "This proposal was derived from a lossy conversion"
- Data provenance integrity

## 8. Execution Flow

```
Synara Event
    ↓
[1] Validate input (Pydantic InputSchema)
    ↓
[2] Convert Python → R (track lossy conversions)
    ↓
[3] Invoke named R function
    ↓
[4] Convert R → Python (track lossy conversions)
    ↓
[5] Validate output (Pydantic OutputSchema)
    ↓
TransformArtifact / ProposalArtifact
```

## 9. Security Considerations

### 9.1 Sandboxing
- R runs in isolated environment
- No filesystem access beyond scripts directory
- No network access
- Memory limits enforced via R's `memory.limit()`

### 9.2 Timeout Protection
- Default: 300 seconds
- Configurable per-primitive
- Prevents infinite loops

### 9.3 Input Sanitization
- All inputs validated before R
- No user-supplied R code execution
- Function names must match allowed patterns

## 10. File Structure

```
syn/primitives/stdlib/r_bridge/
├── __init__.py          # Module exports
├── executor.py          # R execution engine
├── types.py             # Type system and conversions
├── primitives.py        # V2 primitives
└── scripts/             # R script files
    ├── __init__.py
    └── example_stats.R
```

## 11. Compliance Requirements

| Standard | Requirement |
|----------|-------------|
| PRM-001 §4.1 | Pydantic V2 schema validation |
| PRM-001 §6.2.1 | Pure functions (no event emission) |
| PRM-002 §9 | Full telemetry integration |
| SEC-001 §5.2 | Tenant isolation |
| TEL-001 | Observability |

## 12. Changelog

### v1.0.0 (2025-12-30)
- Initial specification
- Function-centric execution model
- Type conversion lossiness tracking
- Capability scoping by function prefix
