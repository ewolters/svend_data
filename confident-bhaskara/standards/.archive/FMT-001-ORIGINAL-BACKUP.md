⟡ **FMT-001: FORMATTING & STRUCTURE STANDARD**

**Version:** 1.0
**Status:** APPROVED
**Date:** 2025-11-18
**Supersedes:** None (Foundation Document)
**Author:** Claude (Systems Architect)
**Compliance:**
- DOC-001 ≥ 2.0 (Canonical Documentation Structure)
- SCG-001 ≥ 1.0 (Schema Code Generator - Generated Code Must Follow FMT-001)
- LST-001 ≥ 1.0 (Linting Standard - Validates FMT-001 Compliance)
- XRF-001 ≥ 1.0 (Cross-Reference Engine - Reference Placement)
- PRM-001 ≥ 1.0 (Primitive Architecture - Module Structure)
- REF-001 ≥ 1.0 (Reflex Orchestration - Reflex Structure)
- TST-001 ≥ 1.0 (Testing Standard - Test File Structure)
- ISO 9001:2015 §7.5.3 (Control of Documented Information)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

FMT-001 defines the **Formatting & Structure Standard**—a canonical, rigid specification for organizing all code in the Synara ecosystem, ensuring consistency between generated and manual code.

This standard establishes:
- **Django code structure** (models, serializers, views, managers)
- **Pydantic schema structure** (Input/Output patterns)
- **Primitive module organization** (category-based structure)
- **Reflex module organization** (workflow-oriented structure)
- **Test file structure** (AAA pattern, fixture organization)
- **Migration structure** (timestamp naming, reversibility)
- **App folder layout** (canonical directory hierarchy)
- **Import ordering** (standard import sections)
- **File naming conventions** (snake_case, consistent patterns)

**Core Principle:**

> Structure is not negotiable. FMT-001 defines the ONE TRUE WAY to organize Synara code. Both humans and SCG-001 follow the same rigid structure, creating a uniform codebase where any file can be understood instantly.

### **1.2 Why Rigid Structure Matters**

**Benefits:**
1. **Zero cognitive load**: Every file follows the same pattern
2. **Instant navigation**: Know exactly where to find any code
3. **SCG alignment**: Generated code indistinguishable from manual code
4. **Automated validation**: LST-001 enforces structure automatically
5. **Onboarding speed**: New developers learn one pattern, apply everywhere

**Anti-Pattern (Without FMT-001):**
```python
# ❌ Chaotic structure - every file different
# File 1: imports at bottom, class at top
# File 2: multiple classes, no organization
# File 3: mixed imports with code
```

**Correct (With FMT-001):**
```python
# ✅ Every file follows identical structure
# Section 1: Imports (standard order)
# Section 2: Constants
# Section 3: Class/Function definitions
# Section 4: Main execution (if applicable)
```

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

**DOC-001: Canonical Documentation Structure**
- §2: Standard structure - FMT-001 follows DOC-001 v2.0
- Required for standard format compliance

**SCG-001: Schema Code Generator**
- §4.5: Generated code templates - Must follow FMT-001 structure
- §4.6: Stage 4.5 validation - LST-001 validates FMT-001 compliance
- Required for code generation alignment

**LST-001: Linting Standard**
- §4: Naming conventions - Enforces FMT-001 naming rules
- §9.3: SCG integration - Validates FMT-001 structure in generated code
- Required for automated structure validation

**PRM-001: Primitive Architecture**
- §5: Primitive structure - Module organization, category-based layout
- Required for primitive module design

**REF-001: Reflex Orchestration**
- §X: Reflex structure - Workflow module organization
- Required for reflex module design

**TST-001: Testing Standard**
- §X: Test structure - AAA pattern, fixture placement
- Required for test file organization

### **2.2 External Standards**

**PEP 8: Python Style Guide**
- Import ordering, naming conventions
- Required baseline for Python formatting

**Django Coding Style**
- Model Meta ordering, manager placement
- Required for Django-specific structure

**Black Code Formatter**
- Line length (88 chars default, FMT-001 uses 120)
- Automatic formatting enforcement

---

## **3. TERMINOLOGY**

**Canonical Structure**
- The ONE official way to organize code in Synara
- Non-negotiable, enforced by LST-001

**Module Layout**
- Top-level organization of a Python module (.py file)
- Sections: imports, constants, classes, functions, main

**App Layout**
- Directory structure of a Django app
- Standard folders: models/, serializers/, primitives/, tests/

**Section Ordering**
- Mandatory order of code sections within a file
- Example: imports → constants → classes → functions

**Import Blocks**
- Three distinct import sections: stdlib, third-party, local
- Separated by blank lines, sorted alphabetically

---

## **4. DJANGO MODEL STRUCTURE**

### **4.1 Canonical Model File Layout**

**File:** `syn/models/<model_name>.py`

```python
"""
<Model Name> Django model.

Compliance:
- FMT-001 §4 (Django Model Structure)
- MOD-001 §4 (Model Patterns - Registry, Soft Delete, Tenant-Scoped Managers)
- DAT-001 §4 (Data Model Design)
"""

# ============================================================================
# SECTION 1: IMPORTS (3 blocks)
# ============================================================================

# Standard library imports
import uuid
from datetime import datetime
from typing import Optional

# Third-party imports
from django.db import models
from django.utils import timezone

# Local imports
from syn.managers import ActiveManager, TenantScopedManager


# ============================================================================
# SECTION 2: CONSTANTS (if needed)
# ============================================================================

MAX_NAME_LENGTH = 255
DEFAULT_STATUS = "draft"


# ============================================================================
# SECTION 3: MODEL CLASS
# ============================================================================

class Order(models.Model):
    """
    Order model representing customer orders.

    Compliance:
    - MOD-001 §4 (Registry Pattern)
    - DAT-001 §4.2 (Mandatory Fields)
    - SEC-001 §4 (Tenant Isolation)
    """

    # ========================================================================
    # SUBSECTION 3.1: Primary Key
    # ========================================================================
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    # ========================================================================
    # SUBSECTION 3.2: Tenant Isolation (SEC-001 §4)
    # ========================================================================
    tenant_id = models.CharField(
        max_length=255,
        db_index=True,
        help_text="Multi-tenant isolation"
    )

    # ========================================================================
    # SUBSECTION 3.3: CTG Integration (Correlation Tracking)
    # ========================================================================
    correlation_id = models.CharField(
        max_length=255,
        db_index=True,
        null=True,
        blank=True,
        help_text="CTG event lineage tracking"
    )

    # Business Fields (Alphabetical Order)
    customer_name = models.CharField(max_length=255)
    order_date = models.DateTimeField(default=timezone.now)
    order_number = models.CharField(max_length=50, unique=True)
    order_total = models.DecimalField(max_digits=19, decimal_places=4)
    status = models.CharField(max_length=50, default=DEFAULT_STATUS)

    # Soft Delete (MOD-001 §9)
    is_deleted = models.BooleanField(default=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    # Audit Fields (DAT-001 §4.2) - Always Last
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=255)
    updated_by = models.CharField(max_length=255)

    # Managers (MOD-001 §7)
    objects = models.Manager()
    active = ActiveManager()
    tenant_scoped = TenantScopedManager()

    # Meta Class
    class Meta:
        db_table = 'synara_order'
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['tenant_id'], name='idx_order_tenant'),
            models.Index(fields=['correlation_id'], name='idx_order_correlation'),
            models.Index(fields=['order_number'], name='idx_order_number'),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'order_number'],
                name='unique_order_per_tenant'
            )
        ]

    # String Representation
    def __str__(self):
        return f"Order({self.order_number})"

    # Business Methods (Alphabetical Order)
    def calculate_tax(self) -> Decimal:
        """Calculate tax for this order."""
        from syn.primitives.finance import calculate_order_tax
        return calculate_order_tax(self.order_total)

    def soft_delete(self, deleted_by: str):
        """Soft delete this order (MOD-001 §9)."""
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.updated_by = deleted_by
        self.save()
```

### **4.2 Model File Structure Rules**

**Mandatory Order:**
1. Module docstring with compliance references
2. Imports (3 blocks: stdlib, third-party, local)
3. Constants (if any)
4. Model class with subsections:
   - Primary key
   - Tenant isolation fields
   - CTG correlation field
   - Business fields (alphabetical)
   - Soft delete fields
   - Audit fields (always last)
   - Managers
   - Meta class
   - `__str__` and `__repr__`
   - Business methods (alphabetical)

**Violations:**
- ❌ Audit fields before business fields
- ❌ Managers after Meta class
- ❌ Unsorted business fields
- ❌ Missing compliance docstrings

---

## **5. DJANGO SERIALIZER STRUCTURE**

**File:** `syn/serializers/<model_name>_serializer.py`

```python
"""
<Model Name> DRF serializer.

Compliance:
- FMT-001 §5 (Serializer Structure)
- SER-001 §2 (Three-Layer Validation Hierarchy)
"""

# Imports
from rest_framework import serializers
from syn.models import Order


class OrderSerializer(serializers.ModelSerializer):
    """Order serializer with SER-001 validation."""

    # Extra Fields (computed, read-only)
    order_total_with_tax = serializers.SerializerMethodField()

    # Meta Class
    class Meta:
        model = Order
        fields = ['id', 'tenant_id', 'order_number', 'order_total',
                  'order_total_with_tax', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    # Field Validators (validate_<field>) - Alphabetical
    def validate_order_number(self, value):
        """Validate order number format (SER-001 §2.2)."""
        if not value.startswith('ORD-'):
            raise serializers.ValidationError("Order number must start with 'ORD-'")
        return value

    # Cross-Field Validation (validate method)
    def validate(self, attrs):
        """Cross-field validation (SER-001 §2.3)."""
        return attrs

    # Computed Fields (get_<field>) - Alphabetical
    def get_order_total_with_tax(self, obj):
        """Calculate order total including tax."""
        return obj.calculate_tax() + obj.order_total
```

---

## **6. PYDANTIC SCHEMA STRUCTURE**

### **6.1 Primitive Input/Output Schemas**

**File:** `syn/primitives/schemas/<primitive_name>_schema.py`

```python
"""
<Primitive Name> Pydantic schemas.

Compliance:
- FMT-001 §6 (Pydantic Schema Structure)
- PRM-001 §6 (Primitive Architecture - Schema Design)
- VAL-001 §3 (Validation Patterns)
"""

# Imports
from typing import Optional
from decimal import Decimal
from pydantic import BaseModel, Field, validator


# ============================================================================
# INPUT SCHEMA
# ============================================================================

class CalculateDiscountInput(BaseModel):
    """Input schema for calculate_discount primitive."""

    # Required System Fields (Always First)
    tenant_id: str = Field(..., description="Multi-tenant isolation")
    correlation_id: Optional[str] = Field(None, description="CTG event lineage")

    # Business Fields (Alphabetical Order)
    discount_rate: Decimal = Field(..., ge=0.0, le=1.0, description="Discount rate")
    original_price: Decimal = Field(..., gt=0, description="Original price")

    # Field Validators (Alphabetical Order)
    @validator('discount_rate')
    def validate_discount_rate(cls, v):
        if v > 0.9:
            raise ValueError("Discount rate cannot exceed 90%")
        return v

    # Config
    class Config:
        json_schema_extra = {
            "example": {
                "tenant_id": "tenant-123",
                "original_price": "100.00",
                "discount_rate": "0.15"
            }
        }


# ============================================================================
# OUTPUT SCHEMA
# ============================================================================

class CalculateDiscountOutput(BaseModel):
    """Output schema for calculate_discount primitive."""

    # Required Output Fields (Always First)
    success: bool = Field(..., description="Execution status")

    # Business Result Fields (Alphabetical Order)
    discount_amount: Decimal = Field(..., description="Calculated discount")
    final_price: Decimal = Field(..., description="Price after discount")

    # Metadata Fields (Always Last)
    confidence: float = Field(..., ge=0.0, le=1.0, description="Result confidence")
    metadata: dict = Field(default_factory=dict, description="Additional context")
```

---

## **7. PRIMITIVE MODULE STRUCTURE**

**File:** `syn/primitives/<category>/<primitive_name>.py`

```python
"""
<Primitive Name> primitive.

Category: <category> (e.g., finance, io.read, compute)

Compliance:
- FMT-001 §7 (Primitive Module Structure)
- PRM-001 §6 (Primitive Architecture)
- ERR-001 §4 (Error Handling)
"""

# ============================================================================
# IMPORTS
# ============================================================================
import logging
from decimal import Decimal
from typing import Optional

from syn.primitives.schemas.calculate_discount_schema import (
    CalculateDiscountInput,
    CalculateDiscountOutput,
)
from syn.exceptions import PrimitiveValidationError

# ============================================================================
# LOGGER
# ============================================================================
logger = logging.getLogger(__name__)


# ============================================================================
# PRIMITIVE FUNCTION
# ============================================================================

def calculate_discount(input_data: CalculateDiscountInput) -> CalculateDiscountOutput:
    """Calculate discount amount and final price."""

    # Entry Logging (ERR-001 §4)
    logger.info(f"calculate_discount invoked", extra={
        'correlation_id': input_data.correlation_id,
        'tenant_id': input_data.tenant_id
    })

    # Business Logic
    try:
        discount_amount = input_data.original_price * input_data.discount_rate
        final_price = input_data.original_price - discount_amount

        return CalculateDiscountOutput(
            success=True,
            discount_amount=discount_amount,
            final_price=final_price,
            confidence=1.0,
            metadata={"primitive": "calculate_discount"}
        )

    # Error Handling (ERR-001 §4)
    except Exception as e:
        logger.error(f"calculate_discount error", extra={
            'correlation_id': input_data.correlation_id,
            'error': str(e)
        })
        raise PrimitiveValidationError(
            f"Discount calculation failed: {e}",
            correlation_id=input_data.correlation_id
        )
```

---

## **8. REFLEX MODULE STRUCTURE**

**File:** `syn/reflexes/<workflow_name>_reflex.py`

```python
"""
<Workflow Name> reflex.

Compliance:
- FMT-001 §8 (Reflex Module Structure)
- REF-001 §X (Reflex Orchestration)
"""

# Imports
import logging
from syn.reflex import ReflexContext, ReflexResult
from syn.primitives.finance import calculate_discount

logger = logging.getLogger(__name__)


def order_approval_reflex(context: ReflexContext) -> ReflexResult:
    """
    Order approval workflow reflex.

    Compliance:
    - REF-001 §X (Reflex Pattern)
    - PRM-001 §7 (Primitive Orchestration)
    """
    # Step 1: Validate order
    # Step 2: Calculate discount
    # Step 3: Approve order
    # Step 4: Return result
    pass
```

---

## **9. TEST STRUCTURE**

**File:** `tests/<module>/test_<functionality>.py`

```python
"""Tests for <functionality>."""

import pytest
from decimal import Decimal
from syn.primitives.finance import calculate_discount
from syn.primitives.schemas.calculate_discount_schema import CalculateDiscountInput

@pytest.fixture
def valid_input():
    """Fixture for valid input data."""
    return CalculateDiscountInput(
        tenant_id="tenant-123",
        original_price=Decimal("100.00"),
        discount_rate=Decimal("0.15")
    )

def test_calculate_discount_happy_path(valid_input):
    """Test calculate_discount with valid input (AAA Pattern)."""
    # Act
    result = calculate_discount(valid_input)

    # Assert
    assert result.success is True
    assert result.discount_amount == Decimal("15.00")
    assert result.final_price == Decimal("85.00")
```

---

## **10. APP FOLDER LAYOUT**

### **10.1 Canonical App Structure**

```
syn/
├── __init__.py
├── models/                    # Django models (one file per model)
│   ├── __init__.py           # Import all models for registry
│   ├── order.py              # Order model
│   ├── customer.py           # Customer model
│   └── product.py            # Product model
├── serializers/               # DRF serializers
│   ├── __init__.py
│   ├── order_serializer.py
│   └── customer_serializer.py
├── views/                     # Django views/viewsets
│   ├── __init__.py
│   ├── order_views.py
│   └── customer_views.py
├── managers/                  # Custom model managers
│   ├── __init__.py
│   ├── active_manager.py
│   └── tenant_scoped_manager.py
├── primitives/                # Primitive functions (category-based)
│   ├── __init__.py
│   ├── schemas/              # Pydantic schemas
│   │   ├── __init__.py
│   │   └── calculate_discount_schema.py
│   ├── finance/              # Finance category
│   │   ├── __init__.py
│   │   └── calculate_discount.py
│   ├── io/                   # I/O category
│   │   ├── __init__.py
│   │   ├── read/
│   │   └── write/
│   └── compute/              # Compute category
│       ├── __init__.py
│       └── aggregate.py
├── reflexes/                  # Reflex orchestrations
│   ├── __init__.py
│   ├── order_approval_reflex.py
│   └── customer_onboarding_reflex.py
├── migrations/                # Django migrations
│   ├── __init__.py
│   ├── 0001_initial.py
│   └── 0002_add_order_fields.py
├── tests/                     # Tests (mirror source structure)
│   ├── __init__.py
│   ├── models/
│   │   └── test_order.py
│   ├── primitives/
│   │   └── test_calculate_discount.py
│   └── reflexes/
│       └── test_order_approval_reflex.py
└── urls.py                    # URL routing
```

---

## **11. IMPORT ORDERING**

### **11.1 Standard Import Blocks**

**Three blocks separated by blank lines:**

```python
# ============================================================================
# SECTION 1: STANDARD LIBRARY IMPORTS (Alphabetical)
# ============================================================================
import json
import logging
import uuid
from datetime import datetime
from decimal import Decimal
from typing import Optional, List, Dict

# ============================================================================
# SECTION 2: THIRD-PARTY IMPORTS (Alphabetical)
# ============================================================================
from django.db import models
from pydantic import BaseModel, Field
from rest_framework import serializers

# ============================================================================
# SECTION 3: LOCAL IMPORTS (Alphabetical by module)
# ============================================================================
from syn.exceptions import PrimitiveValidationError
from syn.managers import ActiveManager
from syn.models import Order
from syn.primitives.finance import calculate_discount
```

**Rules:**
- ✅ Three blocks: stdlib, third-party, local
- ✅ Alphabetical within each block
- ✅ One blank line between blocks
- ✅ Absolute imports for local code
- ❌ Relative imports (use absolute: `from syn.models` not `from .models`)

---

## **12. FILE NAMING CONVENTIONS**

**All Files: snake_case**

| Type | Pattern | Example |
|------|---------|---------|
| Models | `<name>.py` | `order.py`, `customer.py` |
| Serializers | `<name>_serializer.py` | `order_serializer.py` |
| Views | `<name>_views.py` | `order_views.py` |
| Primitives | `<action>_<noun>.py` | `calculate_discount.py` |
| Schemas | `<primitive>_schema.py` | `calculate_discount_schema.py` |
| Reflexes | `<workflow>_reflex.py` | `order_approval_reflex.py` |
| Tests | `test_<functionality>.py` | `test_calculate_discount.py` |
| Migrations | `<timestamp>_<description>.py` | `0001_initial.py` |

---

## **13. TYPE ANNOTATIONS AND TYPE SAFETY**

### **13.1 Required Type Annotations**

**All code MUST include comprehensive type annotations:**

```python
# ✅ CORRECT: Full type annotations
from typing import Optional, List, Dict, Union
from decimal import Decimal
from datetime import datetime

def calculate_order_total(
    items: List[Dict[str, Union[str, Decimal]]],
    discount_rate: Decimal,
    tax_rate: Decimal,
    tenant_id: str
) -> Decimal:
    """
    Calculate order total with discount and tax.

    Args:
        items: List of order items with price and quantity
        discount_rate: Discount as decimal (0.0-1.0)
        tax_rate: Tax rate as decimal
        tenant_id: Multi-tenant isolation identifier

    Returns:
        Total order amount including discount and tax

    Raises:
        ValueError: If discount_rate or tax_rate invalid

    Compliance:
        - FMT-001 §13.1 (Type Annotations)
        - PRM-001 §6.2 (Pure Function Contract)
    """
    if not (0.0 <= discount_rate <= 1.0):
        raise ValueError("Discount rate must be between 0.0 and 1.0")

    subtotal: Decimal = sum(
        Decimal(item['price']) * Decimal(item['quantity'])
        for item in items
    )
    discounted: Decimal = subtotal * (Decimal('1.0') - discount_rate)
    total: Decimal = discounted * (Decimal('1.0') + tax_rate)

    return total

# ❌ WRONG: Missing type annotations
def calculate_order_total(items, discount_rate, tax_rate, tenant_id):  # LINT ERROR
    subtotal = sum(item['price'] * item['quantity'] for item in items)
    return subtotal * (1 - discount_rate) * (1 + tax_rate)
```

### **13.2 Complex Type Annotations**

**Use typing module for complex types:**

```python
from typing import TypedDict, Protocol, Callable, Literal
from pydantic import BaseModel

# TypedDict for structured dictionaries
class OrderItem(TypedDict):
    """Order item structure."""
    product_id: str
    price: Decimal
    quantity: int

# Protocol for duck-typing
class TenantScopedModel(Protocol):
    """Protocol for models with tenant isolation."""
    tenant_id: str

    def for_tenant(self, tenant_id: str) -> 'QuerySet':
        """Filter by tenant."""
        ...

# Literal for exact values
OrderStatus = Literal["draft", "pending", "approved", "rejected"]

def update_order_status(
    order_id: str,
    new_status: OrderStatus,  # Only accept specific values
    tenant_id: str
) -> bool:
    """Update order status with type-safe status values."""
    pass
```

### **13.3 Pydantic V2 Schemas**

**Use Pydantic V2 for all schemas:**

```python
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional
from decimal import Decimal

class CalculateDiscountInput(BaseModel):
    """Input schema for calculate_discount primitive."""

    # System fields
    tenant_id: str = Field(..., min_length=1, description="Multi-tenant isolation")
    correlation_id: Optional[str] = Field(None, description="CTG event lineage")

    # Business fields
    original_price: Decimal = Field(..., gt=0, description="Original price")
    discount_rate: Decimal = Field(..., ge=0.0, le=1.0, description="Discount rate")

    # Field-level validation (Pydantic V2 syntax)
    @field_validator('discount_rate')
    @classmethod
    def validate_discount_rate(cls, v: Decimal) -> Decimal:
        """Validate discount rate doesn't exceed 90%."""
        if v > Decimal('0.9'):
            raise ValueError("Discount rate cannot exceed 90%")
        return v

    # Model-level validation
    @model_validator(mode='after')
    def validate_business_rules(self) -> 'CalculateDiscountInput':
        """Validate cross-field business rules."""
        # Add any cross-field validation here
        return self

    class Config:
        """Pydantic configuration."""
        frozen = True  # Immutable
        json_schema_extra = {
            "example": {
                "tenant_id": "tenant-123",
                "original_price": "100.00",
                "discount_rate": "0.15"
            }
        }
```

---

## **14. DOCSTRING STANDARDS**

### **14.1 Module Docstrings**

**Every module MUST have a docstring with compliance references:**

```python
"""
Order processing primitives.

This module contains pure functions for order calculations,
discount application, and tax computation.

Compliance:
- FMT-001 §7 (Primitive Module Structure)
- PRM-001 §6 (Pure Function Contract)
- ERR-001 §4 (Error Handling)

Category: finance
"""
```

### **14.2 Function/Method Docstrings**

**Use Google-style docstrings with Args, Returns, Raises:**

```python
def process_refund(
    order_id: str,
    refund_amount: Decimal,
    reason: str,
    tenant_id: str,
    correlation_id: Optional[str] = None
) -> RefundResult:
    """
    Process customer refund with validation.

    Calculates refund amount, validates against order total,
    and creates refund record. Does not modify order directly
    (pure function).

    Args:
        order_id: UUID of order to refund
        refund_amount: Amount to refund (must not exceed order total)
        reason: Refund reason for audit trail
        tenant_id: Multi-tenant isolation identifier
        correlation_id: Optional CTG event lineage tracking

    Returns:
        RefundResult with success status, refund details, and metadata

    Raises:
        ValueError: If refund_amount exceeds order total
        PrimitiveValidationError: If order not found or invalid state

    Example:
        >>> result = process_refund(
        ...     order_id="ord-123",
        ...     refund_amount=Decimal("50.00"),
        ...     reason="Customer request",
        ...     tenant_id="tenant-abc"
        ... )
        >>> assert result.success is True

    Compliance:
        - PRM-001 §6.2 (Pure Function - No Side Effects)
        - ERR-001 §4 (Error Context with correlation_id)
        - SEC-001 §4 (Tenant Isolation)
    """
    # Implementation
    pass
```

### **14.3 Class Docstrings**

**Document class purpose, attributes, and compliance:**

```python
class Order(models.Model):
    """
    Order model representing customer orders.

    Implements multi-tenant isolation, soft delete pattern,
    and correlation-based event tracking.

    Attributes:
        id: Primary key (UUID)
        tenant_id: Multi-tenant isolation (indexed)
        correlation_id: CTG event lineage tracking
        order_number: Unique order identifier per tenant
        order_total: Total order amount (Decimal 19,4)
        status: Order status (draft/pending/approved/rejected)
        is_deleted: Soft delete flag
        created_at/updated_at: Audit timestamps
        created_by/updated_by: Audit user tracking

    Managers:
        objects: Default manager (includes deleted)
        active: Active records only (excludes deleted)
        tenant_scoped: Tenant-filtered queryset

    Compliance:
        - FMT-001 §4 (Django Model Structure)
        - MOD-001 §4 (Registry Pattern)
        - DAT-001 §4.2 (Mandatory Fields)
        - SEC-001 §4 (Tenant Isolation)

    Example:
        >>> order = Order.active.filter(
        ...     tenant_id=tenant_id,
        ...     status='approved'
        ... ).first()
    """
    # Model definition
    pass
```

---

## **15. COMMENT STANDARDS**

### **15.1 Inline Comments**

**Use comments to explain WHY, not WHAT:**

```python
# ✅ CORRECT: Explains reasoning
def calculate_tax(amount: Decimal, region: str) -> Decimal:
    """Calculate tax based on region."""

    # SECURITY: Validate region against allowed list to prevent injection
    # SEC-001 §8 requires input validation at all boundaries
    if region not in VALID_REGIONS:
        raise ValueError(f"Invalid region: {region}")

    # BUSINESS RULE: EU VAT rates include digital services tax
    # See compliance/tax-rules-2024-Q4.pdf for rate sources
    if region.startswith('EU-'):
        base_rate = EU_VAT_RATES.get(region, Decimal('0.20'))
        digital_services_tax = Decimal('0.03')
        return amount * (base_rate + digital_services_tax)

    return amount * TAX_RATES.get(region, Decimal('0.0'))

# ❌ WRONG: States the obvious
def calculate_tax(amount, region):
    # Get the region from the input  ← Obvious from code
    region_code = region

    # Calculate the tax  ← Function name already says this
    tax = amount * TAX_RATES[region_code]

    # Return the result  ← Every function returns
    return tax
```

### **15.2 Compliance Comments**

**Mark security-critical code with compliance references:**

```python
# CRITICAL: Tenant isolation enforced per SEC-001 §3.1.2
# All queries MUST filter by tenant_id to prevent cross-tenant data leakage
queryset = Order.objects.filter(tenant_id=get_current_tenant())

# SECURITY: Rate limiting applied per SEC-001 §7.4
# API endpoints limited to 100 requests/minute per tenant
@ratelimit(key='tenant', rate='100/m', method='ALL')
def api_endpoint(request):
    pass

# AUDIT: All state changes logged per CGS-1001 Clause 06
# Creates immutable audit trail for compliance evidence
audit_log.record_event(
    event_type="order.status.changed",
    tenant_id=tenant_id,
    correlation_id=correlation_id,
    metadata={"old_status": old, "new_status": new}
)
```

### **15.3 TODO/FIXME Comments**

**Structure action items with owner and deadline:**

```python
# TODO(ewilters, 2025-12-01): Refactor this to use async primitives
# Current implementation blocks on external API call
# Target: PRM-001 §8 async primitive pattern
def fetch_external_data(product_id: str) -> dict:
    response = requests.get(f"{API_URL}/products/{product_id}")
    return response.json()

# FIXME(ewilters, URGENT): Race condition in concurrent reflex execution
# REF-001 §9 requires idempotent reflexes, current impl not safe
# See: https://github.com/ewolters/synara_qms/issues/245
def process_concurrent_reflex(event: Event) -> None:
    # Temporary lock until fixed
    with redis_lock(f"reflex:{event.id}"):
        execute_reflex(event)
```

---

## **16. ERROR HANDLING PATTERNS**

### **16.1 Exception Hierarchy**

**Use Synara exception hierarchy (ERR-001 §3):**

```python
from syn.exceptions import (
    SynaraException,
    PrimitiveValidationError,
    TenantIsolationError,
    ReflexExecutionError
)

def validate_order(order_data: dict, tenant_id: str) -> Order:
    """
    Validate order with proper exception handling.

    Compliance: ERR-001 §3 (Exception Hierarchy)
    """
    try:
        # Validation logic
        if not order_data.get('tenant_id'):
            raise TenantIsolationError(
                "Order missing tenant_id",
                correlation_id=order_data.get('correlation_id'),
                tenant_id=tenant_id
            )

        order = Order(**order_data)
        order.full_clean()

    except ValidationError as e:
        # Convert Django validation to Synara exception
        raise PrimitiveValidationError(
            f"Order validation failed: {e}",
            correlation_id=order_data.get('correlation_id'),
            context={'errors': e.message_dict}
        ) from e

    except Exception as e:
        # Catch-all with context
        logger.error(
            "Unexpected error validating order",
            exc_info=e,
            extra={
                'correlation_id': order_data.get('correlation_id'),
                'tenant_id': tenant_id
            }
        )
        raise

    return order
```

### **16.2 Error Context**

**Always include correlation_id and tenant_id in errors:**

```python
# ✅ CORRECT: Rich error context
try:
    result = execute_primitive(input_data)
except PrimitiveError as e:
    logger.error(
        "Primitive execution failed",
        exc_info=e,
        extra={
            'correlation_id': input_data.correlation_id,
            'tenant_id': input_data.tenant_id,
            'primitive': 'calculate_discount',
            'input': input_data.dict()
        }
    )
    raise

# ❌ WRONG: No context
try:
    result = execute_primitive(input_data)
except Exception as e:
    logger.error("Error")  # No context!
    raise
```

---

## **17. LOGGING STANDARDS**

### **17.1 Structured Logging**

**Use structured logging with extra context:**

```python
import logging
logger = logging.getLogger(__name__)

def process_order(order_id: str, tenant_id: str, correlation_id: str) -> None:
    """Process order with structured logging."""

    # Entry logging
    logger.info(
        "Processing order",
        extra={
            'correlation_id': correlation_id,
            'tenant_id': tenant_id,
            'order_id': order_id,
            'operation': 'process_order',
            'stage': 'entry'
        }
    )

    # Business logic
    try:
        order = Order.objects.get(id=order_id, tenant_id=tenant_id)

        # State transition logging
        logger.info(
            "Order status transition",
            extra={
                'correlation_id': correlation_id,
                'tenant_id': tenant_id,
                'order_id': order_id,
                'old_status': order.status,
                'new_status': 'processing'
            }
        )

        order.status = 'processing'
        order.save()

    except Order.DoesNotExist:
        logger.warning(
            "Order not found",
            extra={
                'correlation_id': correlation_id,
                'tenant_id': tenant_id,
                'order_id': order_id
            }
        )
        raise

    # Success logging
    logger.info(
        "Order processed successfully",
        extra={
            'correlation_id': correlation_id,
            'tenant_id': tenant_id,
            'order_id': order_id,
            'stage': 'complete',
            'duration_ms': 150
        }
    )
```

### **17.2 Log Levels**

**Use appropriate log levels:**

- **DEBUG**: Detailed information for debugging (not in production)
- **INFO**: General informational messages (entry/exit, state changes)
- **WARNING**: Unexpected but handled situations (missing optional data)
- **ERROR**: Error conditions that should be investigated
- **CRITICAL**: System-level failures requiring immediate action

---

## **18. INTEGRATION WITH XRF-SCG-LST PIPELINE**

### **18.1 Pipeline Overview**

**FMT-001 enforced at multiple stages:**

```
SPEC-001/002 (Schema Definition)
        ↓
    XRF-001 (Validate Spec References)  ← Checks compliance comments
        ↓
    SCG-001 Stages 1-4 (Generate Code)   ← Templates follow FMT-001
        ↓
    SCG-001 Stage 4.5 (LST Validation)   ← Validates FMT-001 structure
        ↓
    LST-001 Pre-commit                   ← Enforces FMT-001 rules
        ↓
    Git Commit
```

### **18.2 SCG-001 Template Integration (SCG-001 Stage 4: Generate)**

**SCG-001 Stage 4 templates generate FMT-001 compliant code:**

```python
# syn/scg/templates/django_model.py.j2
"""
{{ model_name }} Django model.

Generated by: SCG-001 Stage 4 (Generate)
Validated by: SCG-001 Stage 4.5 → LST-001 §9.3.1

Compliance:
- FMT-001 §4 (Django Model Structure)
- MOD-001 §4 (Model Patterns)
- DAT-001 §4.2 (Mandatory Fields)
"""

# ============================================================================
# IMPORTS (FMT-001 §11)
# ============================================================================
import uuid
from decimal import Decimal
from typing import Optional

from django.db import models
from django.utils import timezone

from syn.managers import ActiveManager, TenantScopedManager

# ============================================================================
# MODEL CLASS (FMT-001 §4)
# ============================================================================
class {{ model_name }}(models.Model):
    """{{ model_description }}"""

    # Primary Key (FMT-001 §4.2.1)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Tenant Isolation (FMT-001 §4.2.2)
    tenant_id = models.CharField(max_length=255, db_index=True)

    # Fields follow FMT-001 §4 ordering
    {% for field in business_fields %}
    {{ field.name }} = {{ field.definition }}
    {% endfor %}

    # Audit fields (always last per FMT-001 §4.2.6)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

### **18.3 LST-001 Validation Rules (SCG-001 Stage 4.5)**

**LST-001 §9.3.1 validates FMT-001 compliance:**

```python
# syn/linting/rules/fmt_structure.py
"""LST-001 rules for FMT-001 compliance."""

class FMTStructureRule(LintRule):
    """
    Validate code follows FMT-001 structure.

    Referenced by: SCG-001 Invariant 11 (§5.11)
    Compliance: LST-001 §9.3.1 (Rule Engine Interface)
    """

    def check_model_field_ordering(self, tree: ast.ClassDef) -> List[LintViolation]:
        """Validate model fields ordered per FMT-001 §4."""
        violations = []

        field_order = self._extract_field_order(tree)
        expected_order = [
            'primary_key', 'tenant_id', 'correlation_id',
            'business_fields', 'soft_delete', 'audit_fields'
        ]

        if not self._matches_expected_order(field_order, expected_order):
            violations.append(LintViolation(
                file_path=str(self.file_path),
                line=tree.lineno,
                rule_code="LST-001-FMT-001",
                severity="ERROR",
                message="Model fields not ordered per FMT-001 §4.2"
            ))

        return violations
```

### **18.4 Common SCG Failure Modes and Prevention**

**SCG Stage 4.5 validation failures occur when generated code violates FMT-001 structure.**

#### **18.4.1 Field Ordering Violations**

**Problem:** SCG template generates fields in wrong order

```python
# ❌ SCG GENERATES (WRONG):
class Order(models.Model):
    order_number = models.CharField(max_length=50)  # Business field first!
    id = models.UUIDField(primary_key=True)  # PK should be first
    tenant_id = models.CharField(max_length=255)
```

**Root Cause:** Template iterates fields without grouping by type

**Solution:** Template MUST group fields by FMT-001 §4 categories

```jinja2
{# syn/scg/templates/django_model.py.j2 - CORRECT #}
class {{ model_name }}(models.Model):
    # PRIMARY KEY (FMT-001 §4.2.1)
    {% if primary_key_field %}
    {{ primary_key_field.name }} = {{ primary_key_field.definition }}
    {% else %}
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    {% endif %}

    # TENANT ISOLATION (FMT-001 §4.2.2)
    tenant_id = models.CharField(max_length=255, db_index=True)

    # CORRELATION TRACKING (FMT-001 §4.2.3)
    {% if include_correlation %}
    correlation_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)
    {% endif %}

    # BUSINESS FIELDS (FMT-001 §4.2.4 - alphabetical)
    {% for field in business_fields|sort(attribute='name') %}
    {{ field.name }} = {{ field.definition }}
    {% endfor %}

    # SOFT DELETE (FMT-001 §4.2.5)
    {% if include_soft_delete %}
    is_deleted = models.BooleanField(default=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    {% endif %}

    # AUDIT FIELDS (FMT-001 §4.2.6 - always last)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=255)
    updated_by = models.CharField(max_length=255)
```

**LST-001 Validation:** Stage 4.5 checks field order matches expected sequence

#### **18.4.2 Missing Type Annotations**

**Problem:** SCG generates primitive without return type

```python
# ❌ SCG GENERATES (WRONG):
def calculate_discount(input_data):  # Missing types!
    return input_data.original_price * input_data.discount_rate
```

**Root Cause:** Template doesn't include type annotations

**Solution:** Template MUST include full type annotations

```jinja2
{# syn/scg/templates/primitive.py.j2 - CORRECT #}
from typing import Optional
from decimal import Decimal

def {{ primitive_name }}(
    input_data: {{ input_schema_name }},
    tenant_id: str,
    correlation_id: Optional[str] = None
) -> {{ output_schema_name }}:
    """
    {{ primitive_description }}

    Args:
        input_data: Validated input schema
        tenant_id: Multi-tenant isolation
        correlation_id: Optional CTG event tracking

    Returns:
        {{ output_schema_name }} with results

    Compliance:
        - FMT-001 §13.1 (Type Annotations)
        - PRM-001 §6.2 (Pure Function Contract)
    """
    # Generated logic here
    pass
```

**LST-001 Validation:** Mypy strict mode catches missing annotations

#### **18.4.3 Import Order Violations**

**Problem:** SCG generates imports in random order

**Solution:** Template MUST use three import groups

```jinja2
{# syn/scg/templates/model.py.j2 - CORRECT #}
"""
{{ model_name }} Django model.

Compliance:
- FMT-001 §4 (Django Model Structure)
- DAT-001 §4.2 (Mandatory Fields)
"""

# ============================================================================
# STANDARD LIBRARY IMPORTS (FMT-001 §11.1)
# ============================================================================
{% for import in stdlib_imports|sort %}
{{ import }}
{% endfor %}

# ============================================================================
# THIRD-PARTY IMPORTS (FMT-001 §11.2)
# ============================================================================
{% for import in thirdparty_imports|sort %}
{{ import }}
{% endfor %}

# ============================================================================
# LOCAL IMPORTS (FMT-001 §11.3)
# ============================================================================
{% for import in local_imports|sort %}
{{ import }}
{% endfor %}
```

**LST-001 Validation:** Ruff `I` rules validate import ordering

#### **18.4.4 Missing Compliance Comments**

**Problem:** Generated code lacks compliance annotations

**Solution:** Templates MUST include compliance docstrings

```jinja2
{# Every generated file includes compliance header #}
"""
{{ module_description }}

Generated by SCG-001 on {{ generation_timestamp }}
Correlation ID: {{ correlation_id }}

Compliance:
- FMT-001 §{{ applicable_sections|join(', §') }}
- {{ standard_refs|join('\n- ') }}

DO NOT EDIT: This file is managed by SCG-001.
Manual changes will be overwritten on next generation.
To modify, update the SPEC and regenerate.
"""
```

**XRF-001 Validation:** Validates compliance references during pre-commit

#### **18.4.5 Hardcoded Values**

**Problem:** SCG embeds configuration values directly

```python
# ❌ WRONG:
MAX_RETRIES = 3  # Hardcoded in template!
```

**Solution:** Use settings module

```jinja2
{# Reference settings, don't hardcode #}
from django.conf import settings

MAX_RETRIES = settings.{{ setting_name }}
```

#### **18.4.6 Complexity Violations**

**Problem:** Generated method exceeds cyclomatic complexity limit (10)

**Root Cause:** Template nests too many conditionals

**Solution:** Break into smaller methods

```python
# ❌ WRONG: Complexity = 15
def process_order(self):
    if self.status == 'draft':
        if self.has_errors:
            if self.error_count > 5:
                if self.owner.is_admin:
                    # Many nested conditions...
                    pass

# ✅ CORRECT: Complexity = 4 per method
def process_order(self):
    if not self.can_process():
        return

    if self.has_critical_errors():
        self.handle_critical_errors()
    else:
        self.process_normal_flow()

def can_process(self) -> bool:
    """Check if order can be processed."""
    return self.status == 'draft'

def has_critical_errors(self) -> bool:
    """Check for critical validation errors."""
    return self.has_errors and self.error_count > 5
```

**LST-001 Validation:** Complexity rule blocks functions over limit

---

## **19. ANTI-PATTERNS**

### **19.1 Inconsistent Field Ordering**

**❌ FORBIDDEN: Random field ordering in models**

```python
# ❌ WRONG: Fields not following FMT-001 §4 order
class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)  # Audit fields first!
    order_number = models.CharField(max_length=50)
    id = models.UUIDField(primary_key=True)  # PK should be first!
    tenant_id = models.CharField(max_length=255)
```

**✅ CORRECT: FMT-001 §4 ordering**

```python
# ✅ CORRECT: Proper field ordering
class Order(models.Model):
    # 1. Primary Key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)

    # 2. Tenant Isolation
    tenant_id = models.CharField(max_length=255, db_index=True)

    # 3. Business Fields (alphabetical)
    order_number = models.CharField(max_length=50)

    # 4. Audit Fields (always last)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

**Why This Matters:** Consistent ordering makes code predictable and easier to review. SCG-001 generates code in this order, and LST-001 validates it.

**Enforcement:** LST-001 rule `LST-001-FMT-001` blocks commits with incorrect field ordering.

### **19.2 Missing Compliance Comments**

**❌ FORBIDDEN: Security-critical code without compliance annotations**

```python
# ❌ WRONG: No compliance comment
def get_all_orders():
    return Order.objects.all()  # Cross-tenant data leak!
```

**✅ CORRECT: Compliance annotation**

```python
# ✅ CORRECT: Compliance comment explains security requirement
def get_tenant_orders(tenant_id: str):
    """
    Get orders for specific tenant.

    Compliance: SEC-001 §4 (Tenant Isolation)
    """
    # CRITICAL: Tenant isolation enforced per SEC-001 §3.1.2
    return Order.objects.filter(tenant_id=tenant_id)
```

**Why This Matters:** Compliance comments create audit trail linking code to requirements. XRF-001 validates these references.

**Enforcement:** XRF-001 validates compliance comments during pre-commit.

### **19.3 Inconsistent Import Grouping**

**❌ FORBIDDEN: Mixed import groups**

```python
# ❌ WRONG: Imports not grouped
from django.db import models
import uuid
from syn.managers import ActiveManager
from typing import Optional
import logging
```

**✅ CORRECT: Three import groups (FMT-001 §11)**

```python
# ✅ CORRECT: Standard library
import logging
import uuid
from typing import Optional

# Third-party imports
from django.db import models

# Local imports
from syn.managers import ActiveManager
```

**Why This Matters:** Consistent import ordering improves readability and prevents circular import issues.

**Enforcement:** Ruff `I` rules auto-fix import ordering in pre-commit hooks.

### **19.4 Hardcoded Configuration**

**❌ FORBIDDEN: Magic numbers and hardcoded values**

```python
# ❌ WRONG: Hardcoded values
def calculate_late_fee(days_late: int) -> Decimal:
    if days_late > 30:  # What is 30?
        return Decimal('50.00')  # Why 50?
    return Decimal('10.00')
```

**✅ CORRECT: Named constants**

```python
# ✅ CORRECT: Named constants with documentation
# Late fee thresholds (business rule from finance team)
LATE_FEE_GRACE_PERIOD_DAYS = 30
LATE_FEE_STANDARD = Decimal('10.00')
LATE_FEE_EXTENDED = Decimal('50.00')

def calculate_late_fee(days_late: int) -> Decimal:
    """
    Calculate late fee based on days overdue.

    Compliance: FIN-001 §4 (Late Fee Calculation)
    """
    if days_late > LATE_FEE_GRACE_PERIOD_DAYS:
        return LATE_FEE_EXTENDED
    return LATE_FEE_STANDARD
```

**Why This Matters:** Named constants are self-documenting and easier to update.

**Enforcement:** Code review checklist includes constant extraction for magic numbers.

### **19.5 God Classes**

**❌ FORBIDDEN: Classes with too many responsibilities**

```python
# ❌ WRONG: Order class does everything
class Order(models.Model):
    # ... fields ...

    def calculate_total(self):
        """Calculate order total."""
        pass

    def apply_discount(self):
        """Apply discounts."""
        pass

    def calculate_tax(self):
        """Calculate tax."""
        pass

    def send_confirmation_email(self):  # Email in model!
        """Send email."""
        pass

    def charge_credit_card(self):  # Payment in model!
        """Charge card."""
        pass

    def update_inventory(self):  # Inventory in model!
        """Update stock."""
        pass
```

**✅ CORRECT: Separation of concerns with primitives**

```python
# ✅ CORRECT: Model is data, primitives are logic
class Order(models.Model):
    # ... fields only ...
    pass

# Primitives handle business logic (PRM-001)
@primitive(category="finance")
def calculate_order_total(order_id: str, tenant_id: str) -> Decimal:
    """Calculate order total (pure function)."""
    pass

@primitive(category="communication")
def send_order_confirmation(order_id: str, tenant_id: str) -> bool:
    """Send order confirmation email."""
    pass

# Reflexes orchestrate workflows (REF-001)
def order_approved_reflex(context: ReflexContext) -> ReflexResult:
    """Handle order approval workflow."""
    # 1. Calculate total
    # 2. Charge payment
    # 3. Update inventory
    # 4. Send confirmation
    pass
```

**Why This Matters:** Separation of concerns improves testability and maintainability. Models are data, primitives are logic.

**Enforcement:** LST-001 complexity rules limit method count per class.

### **19.6 Performance Anti-Patterns**

**❌ FORBIDDEN: N+1 Query Problems**

```python
# ❌ WRONG: N+1 queries (1 for orders + N for customers)
orders = Order.objects.filter(tenant_id=tenant_id)
for order in orders:
    customer_name = order.customer.name  # Separate query per order!
```

**✅ CORRECT: Use select_related**

```python
# ✅ CORRECT: Single query with JOIN
orders = Order.objects.filter(tenant_id=tenant_id).select_related('customer')
for order in orders:
    customer_name = order.customer.name  # No additional query
```

**Enforcement:** Django Debug Toolbar shows query count in development

---

## **20. COMPLEX MODEL PATTERNS (SCG TEMPLATES)**

### **20.1 Model Inheritance**

**Django supports three inheritance patterns that SCG MUST handle correctly:**

#### **20.1.1 Abstract Base Models**

```python
class TenantScopedModel(models.Model):
    """
    Abstract base for tenant-scoped models.

    Provides common tenant isolation fields.
    No database table created (abstract=True).

    Compliance: FMT-001 §4, SEC-001 §4
    """
    # Tenant isolation (inherited by all subclasses)
    tenant_id = models.CharField(max_length=255, db_index=True)

    # Audit fields (inherited)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=255)
    updated_by = models.CharField(max_length=255)

    class Meta:
        abstract = True  # No DB table
        ordering = ['-created_at']


class Order(TenantScopedModel):
    """Order inheriting tenant isolation."""

    # Explicit PK (always first)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Business fields (inherited fields implicit)
    order_number = models.CharField(max_length=50)
    order_total = models.DecimalField(max_digits=19, decimal_places=4)

    # Note: tenant_id, audit fields inherited

    class Meta(TenantScopedModel.Meta):
        db_table = 'orders_order'
```

**SCG Template Pattern:**
```jinja2
{% if base_model %}
class {{ model_name }}({{ base_model }}):
{% else %}
class {{ model_name }}(models.Model):
{% endif %}
```

#### **20.1.2 Proxy Models**

```python
class Order(models.Model):
    """Standard order model."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)
    status = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)


class PendingOrder(Order):
    """
    Proxy for pending orders.

    Same table, different queryset/methods.

    Compliance: FMT-001 §4, MOD-001 §7
    """

    class Meta:
        proxy = True

    objects = models.Manager()

    class PendingManager(models.Manager):
        def get_queryset(self):
            return super().get_queryset().filter(status='pending')

    pending = PendingManager()
```

### **20.2 Advanced Field Patterns**

#### **20.2.1 Monetary Fields (DAT-001 §4)**

```python
from decimal import Decimal
from django.core.validators import MinValueValidator

class Invoice(models.Model):
    """Invoice with precise monetary calculations."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)

    # MONETARY: Always DecimalField(19, 4)
    subtotal = models.DecimalField(
        max_digits=19,
        decimal_places=4,
        default=Decimal('0.0000')
    )

    discount = models.DecimalField(
        max_digits=19,
        decimal_places=4,
        default=Decimal('0.0000'),
        validators=[MinValueValidator(Decimal('0.0000'))]
    )

    tax = models.DecimalField(
        max_digits=19,
        decimal_places=4,
        default=Decimal('0.0000')
    )

    total = models.DecimalField(
        max_digits=19,
        decimal_places=4,
        default=Decimal('0.0000')
    )

    # Currency (ISO 4217)
    currency = models.CharField(max_length=3, default='USD')

    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

#### **20.2.2 Status Fields with Validation**

```python
class Order(models.Model):
    """Order with validated status transitions."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)

    class StatusChoices(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        COMPLETED = 'completed', 'Completed'

    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.DRAFT,
        db_index=True
    )

    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                check=models.Q(status__in=[
                    'draft', 'pending', 'approved', 'completed'
                ]),
                name='valid_order_status'
            )
        ]
```

#### **20.2.3 JSON Fields with Schema**

```python
from django.contrib.postgres.fields import JSONField

class Configuration(models.Model):
    """Configuration with JSON schema validation."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)

    # JSON with validation
    settings = models.JSONField(
        default=dict,
        help_text="Configuration settings"
    )

    config_name = models.CharField(max_length=100)

    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'config_name'],
                name='unique_config_per_tenant'
            )
        ]
```

### **20.3 Manager Patterns**

```python
class ActiveManager(models.Manager):
    """
    Excludes soft-deleted records.

    Compliance: MOD-001 §9
    """

    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class TenantScopedManager(models.Manager):
    """
    Auto-filters by tenant.

    Compliance: SEC-001 §4
    """

    def for_tenant(self, tenant_id: str):
        return self.get_queryset().filter(tenant_id=tenant_id)


class Order(models.Model):
    """Order with multiple managers."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)
    is_deleted = models.BooleanField(default=False, db_index=True)

    order_number = models.CharField(max_length=50)

    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # MANAGERS (FMT-001 §4.3)
    objects = models.Manager()  # Default
    active = ActiveManager()  # Excludes deleted
    tenant_scoped = TenantScopedManager()  # Tenant filter
```

---

## **21. ADVANCED SERIALIZER PATTERNS**

### **21.1 Nested Serializers**

```python
from rest_framework import serializers

class OrderLineItemSerializer(serializers.ModelSerializer):
    """Line item serializer."""

    line_total = serializers.SerializerMethodField()

    class Meta:
        model = OrderLineItem
        fields = ['id', 'product_id', 'quantity', 'unit_price', 'line_total']
        read_only_fields = ['id', 'line_total']

    def get_line_total(self, obj) -> Decimal:
        return obj.quantity * obj.unit_price


class OrderSerializer(serializers.ModelSerializer):
    """
    Order serializer with nested line items.

    Compliance:
        - FMT-001 §5 (Serializer Structure)
        - SER-001 §2 (Validation Hierarchy)
    """

    # Nested serializer
    line_items = OrderLineItemSerializer(many=True, required=False)
    order_total = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id', 'tenant_id', 'order_number',
            'line_items', 'order_total',
            'created_at'
        ]
        read_only_fields = ['id', 'order_total', 'created_at']

    def get_order_total(self, obj) -> Decimal:
        return sum(
            item.quantity * item.unit_price
            for item in obj.line_items.all()
        )

    def create(self, validated_data):
        """Create with nested line items."""
        line_items_data = validated_data.pop('line_items', [])
        order = Order.objects.create(**validated_data)

        for item_data in line_items_data:
            OrderLineItem.objects.create(order=order, **item_data)

        return order

    def validate(self, attrs):
        """Cross-field validation."""
        line_items = attrs.get('line_items', [])
        if not line_items:
            raise serializers.ValidationError({
                'line_items': 'Order must have at least one line item'
            })
        return attrs
```

### **21.2 Dynamic Fields**

```python
class DynamicFieldsSerializer(serializers.ModelSerializer):
    """
    Serializer with dynamic field selection.

    Usage:
        OrderSerializer(order, fields=['id', 'status'])

    Compliance: API-001 §5 (Sparse Fieldsets)
    """

    def __init__(self, *args, **kwargs):
        fields = kwargs.pop('fields', None)
        super().__init__(*args, **kwargs)

        if fields is not None:
            allowed = set(fields)
            existing = set(self.fields.keys())
            for field_name in existing - allowed:
                self.fields.pop(field_name)
```

---

## **22. PERFORMANCE CONSIDERATIONS**

### **26.1 Query Optimization**

```python
# ✅ CORRECT: Use select_related for ForeignKey
orders = Order.objects.filter(
    tenant_id=tenant_id
).select_related('customer')  # JOIN customer table

# ✅ CORRECT: Use prefetch_related for reverse FK/M2M
orders = Order.objects.filter(
    tenant_id=tenant_id
).prefetch_related('line_items')  # Separate query for items

# ✅ CORRECT: Use only() to limit fields
orders = Order.objects.filter(
    tenant_id=tenant_id
).only('id', 'order_number', 'status')  # SELECT only these columns
```

### **26.2 Bulk Operations**

```python
# ✅ CORRECT: Use bulk_create for multiple inserts
items = [
    OrderLineItem(order=order, product_id=p, quantity=1)
    for p in product_ids
]
OrderLineItem.objects.bulk_create(items)  # Single INSERT

# ✅ CORRECT: Use bulk_update for multiple updates
orders = Order.objects.filter(status='pending')
for order in orders:
    order.status = 'processing'
Order.objects.bulk_update(orders, ['status'])  # Single UPDATE
```

### **26.3 Database Indexes**

```python
class Order(models.Model):
    """Order with optimized indexes."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)
    status = models.CharField(max_length=20, db_index=True)
    order_number = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Composite index for common query
        indexes = [
            models.Index(fields=['tenant_id', 'status']),
            models.Index(fields=['tenant_id', '-created_at']),
            models.Index(fields=['order_number']),
        ]
```

---

## **23. VALIDATION PATTERNS**

### **27.1 Model-Level Validation**

```python
class Order(models.Model):
    """Order with comprehensive validation."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    tenant_id = models.CharField(max_length=255, db_index=True)

    total = models.DecimalField(max_digits=19, decimal_places=4)
    discount = models.DecimalField(max_digits=19, decimal_places=4)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        """Model-level validation."""
        super().clean()

        # Validate discount doesn't exceed total
        if self.discount > self.total:
            raise ValidationError({
                'discount': 'Discount cannot exceed total'
            })

        # Validate total is positive
        if self.total < Decimal('0.00'):
            raise ValidationError({
                'total': 'Total must be positive'
            })
```

### **27.2 Serializer-Level Validation**

```python
class OrderSerializer(serializers.ModelSerializer):
    """Order serializer with multi-layer validation."""

    class Meta:
        model = Order
        fields = '__all__'

    def validate_total(self, value):
        """Field-level validation (SER-001 §2.2)."""
        if value < Decimal('0.00'):
            raise serializers.ValidationError("Total must be positive")
        return value

    def validate(self, attrs):
        """Cross-field validation (SER-001 §2.3)."""
        if attrs['discount'] > attrs['total']:
            raise serializers.ValidationError({
                'discount': 'Discount cannot exceed total'
            })
        return attrs
```

---

## **24. TESTING**

### **24.1 Validation Strategy**

FMT-001 compliance is verified through:

1. **Automated Linting**: LST-001 validates structure at pre-commit
2. **Code Review**: Manual review of complex formatting decisions
3. **SCG Output Validation**: SCG Stage 4.5 validates generated code
4. **XRF Validation**: Cross-reference integrity for compliance comments

### **24.2 Pre-commit Validation**

**.pre-commit-config.yaml:**

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.1.8
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]
      - id: ruff-format

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.7.1
    hooks:
      - id: mypy
        additional_dependencies: [django-stubs]

  - repo: local
    hooks:
      - id: fmt-structure-check
        name: FMT-001 Structure Validation
        entry: python scripts/check_fmt_structure.py
        language: system
        types: [python]

      - id: xrf-validate
        name: XRF-001 Cross-Reference Validation
        entry: synara xrf validate --strict
        language: system
        pass_filenames: false
```

### **24.3 Manual Verification Checklist**

**Before Committing:**
- [ ] All imports grouped in 3 sections (stdlib, third-party, local)
- [ ] Model fields ordered per FMT-001 §4 (PK, tenant_id, business, audit)
- [ ] All functions have type annotations
- [ ] All modules have docstrings with compliance references
- [ ] Security-critical code has CRITICAL/SECURITY comments
- [ ] No magic numbers (use named constants)
- [ ] No print statements (use logger)
- [ ] Compliance comments reference valid standards (XRF validated)

---

## **25. MIGRATION PATH**

### **25.1 Adoption Strategy**

**For New Code:**
1. Use SCG-001 to generate FMT-001 compliant scaffolding
2. Pre-commit hooks enforce FMT-001 automatically
3. No action required beyond following templates

**For Existing Code:**
1. **Phase 1 (Week 1)**: Enable Ruff auto-formatting
   - Run `ruff format .` on entire codebase
   - Fix import ordering automatically
   - Commit with `[FMT-001] Auto-format codebase`

2. **Phase 2 (Week 2)**: Fix structural issues
   - Reorder model fields per FMT-001 §4
   - Add missing type annotations
   - Add module docstrings

3. **Phase 3 (Week 3)**: Add compliance comments
   - Annotate security-critical code
   - Add compliance references to docstrings
   - Validate with XRF-001

4. **Phase 4 (Week 4)**: Enable strict enforcement
   - Pre-commit hooks block non-compliant code
   - CI/CD enforces FMT-001 validation
   - Code review checklist includes FMT-001 items

### **25.2 Success Criteria**

**Completion Milestones:**
- [ ] 100% of files pass Ruff formatting
- [ ] 100% of models follow FMT-001 §4 field ordering
- [ ] 95% of functions have complete type annotations
- [ ] 100% of modules have compliance docstrings
- [ ] Pre-commit hooks block FMT-001 violations
- [ ] XRF-001 validates all compliance comments
- [ ] SCG-001 Stage 4.5 validates generated code

---

## **26. ACCEPTANCE CRITERIA**

### **26.1 Implementation Completeness**

FMT-001 is considered **fully implemented** when:

- [ ] All Django models follow §4 structure
- [ ] All serializers follow §5 structure
- [ ] All Pydantic schemas follow §6 structure (Pydantic V2)
- [ ] All primitives follow §7 structure
- [ ] All reflexes follow §8 structure
- [ ] All tests follow §9 structure (AAA pattern)
- [ ] All app folders follow §10 layout
- [ ] All imports follow §11 ordering (3 groups)
- [ ] All files follow §12 naming conventions (snake_case)
- [ ] All code has type annotations (§13)
- [ ] All modules have compliance docstrings (§14)
- [ ] Security-critical code has compliance comments (§15)
- [ ] All code uses structured logging (§17)
- [ ] SCG-001 Stage 4.5 validates generated code
- [ ] LST-001 pre-commit hooks enforce FMT-001
- [ ] XRF-001 validates compliance comments

### **26.2 Quality Gates**

**Code Quality:**
- [ ] 100% of generated code follows FMT-001 (SCG Stage 4.5)
- [ ] 100% of manual code follows FMT-001 (LST pre-commit)
- [ ] LST-001 FMT validation passes all files
- [ ] No FMT-001 violations in main branch
- [ ] Ruff formatting passes (120 char line length)
- [ ] Mypy type checking passes (strict mode)
- [ ] No unscoped database queries (SEC-001 compliance)

**Developer Experience:**
- [ ] FMT-001 documented with comprehensive examples
- [ ] LST-001 auto-fix available for import ordering
- [ ] VSCode snippets available for common patterns
- [ ] Developer training completed on FMT-001
- [ ] Code review checklist includes FMT-001 items

**Pipeline Integration:**
- [ ] XRF-001 validates spec compliance comments
- [ ] SCG-001 templates generate FMT-001 code
- [ ] LST-001 Stage 4.5 validates generated code
- [ ] Pre-commit hooks block non-compliant code
- [ ] CI/CD pipeline enforces FMT-001

### **26.3 Validation Evidence**

**Required Artifacts:**
- [ ] Pre-commit hook execution logs (all passing)
- [ ] LST-001 validation report (0 FMT violations)
- [ ] SCG-001 Stage 4.5 report (generated code compliant)
- [ ] XRF-001 validation report (compliance refs valid)
- [ ] Code review sign-offs (≥2 reviewers per PR)
- [ ] Developer training completion records

---

## **27. COMPLIANCE MAPPING**

### **27.1 Synara Standards Integration**

| Standard | FMT-001 Integration | Benefit |
|----------|-------------------|---------|
| **XRF-001** | §15.2 - Compliance comment validation | Broken references caught at pre-commit |
| **SCG-001** | §18.2 - Templates generate FMT code | Generated code indistinguishable from manual |
| **LST-001** | §18.3 - Structure validation rules | Automated enforcement at multiple stages |
| **PRM-001** | §7 - Primitive module structure | Pure functions, category organization |
| **MOD-001** | §4 - Model field ordering | Registry, soft delete, tenant managers |
| **DAT-001** | §4.3 - Mandatory fields | tenant_id, audit fields, UUID primary keys |
| **SEC-001** | §15.2 - Security annotations | Tenant isolation, rate limiting documented |
| **ERR-001** | §16 - Exception patterns | Synara exception hierarchy, error context |
| **TST-001** | §9 - Test structure | AAA pattern, fixture organization |
| **DOC-001** | All sections - Standard structure | Metadata, sections, compliance mapping |

### **27.2 Development Pipeline Integration**

**XRF → SCG → LST Pipeline:**

| Pipeline Stage | FMT-001 Role | Validation |
|----------------|--------------|------------|
| **SPEC Definition** | Developer writes specs | Compliance comments in YAML |
| **XRF Validation** | Validates spec references | Broken references blocked |
| **SCG Stages 1-4** | Templates follow FMT-001 | Code generation uses §4-12 |
| **SCG Stage 4.5** | LST validates structure | FMT violations block emission |
| **Pre-commit** | LST enforces FMT-001 | Import order, field order, types |
| **CI/CD** | Full validation pipeline | 0 violations required for merge |

### **27.3 ISO Standards Mapping**

| ISO Standard | FMT-001 Section | Implementation | Evidence |
|--------------|----------------|----------------|----------|
| ISO 9001:2015 §7.5.3 | §14 Docstrings | Documented code with compliance refs | Module docstrings, XRF validation |
| ISO 27001:2022 A.8.28 | §15.2 Security comments | Secure coding annotations | CRITICAL/SECURITY comments |

### **27.4 Benefits of FMT-001**

**For Developers:**
- Zero time deciding "where to put this code"
- Instant understanding of any file's structure
- Muscle memory for code organization
- Type safety catches bugs at development time
- Comprehensive docstrings aid code review

**For Code Generation:**
- SCG-001 templates produce human-like code
- Generated code passes manual review
- No distinction between manual and generated
- Stage 4.5 validation ensures quality

**For Code Quality:**
- LST-001 enforces structure automatically
- Pre-commit hooks prevent non-FMT code
- Entire codebase follows ONE pattern
- XRF-001 validates compliance audit trail
- Structured logging enables observability

---

## **END OF FMT-001**

**Document Status:** APPROVED
**Implementation Timeline:** 2 weeks
**Next Review Date:** 2026-05-18

---

**Related Standards:**
- SCG-001: Schema Code Generator (templates must follow FMT-001)
- LST-001: Linting Standard (validates FMT-001 compliance)
- PRM-001: Primitive Architecture (primitive module structure)
- MOD-001: Django Model Patterns (model field ordering)
- TST-001: Testing Standard (test structure)
- DOC-001: Canonical Documentation Structure (FMT-001 follows DOC-001 v2.0)

⟡ S Y N A R A / rigid structure, zero ambiguity
