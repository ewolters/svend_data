# FORM-001: User-Defined Forms Generator Standard

| Metadata          | Value                                          |
|-------------------|------------------------------------------------|
| Standard ID       | FORM-001                                       |
| Title             | User-Defined Forms Generator Standard          |
| Version           | 2.0.0                                          |
| Status            | Active                                         |
| Classification    | Conceptual Framework                           |
| Author            | Synara Standards Committee                     |
| Effective Date    | 2025-11-28                                     |
| Review Cycle      | Annual                                         |

---

## Table of Contents

1. [Scope](#1-scope)
2. [Normative References](#2-normative-references)
3. [Form Architecture](#3-form-architecture)
4. [Field Type System](#4-field-type-system)
5. [User-Defined Enumerations](#5-user-defined-enumerations)
6. [Validation Framework](#6-validation-framework)
7. [Appearance Formatting](#7-appearance-formatting)
8. [Form Lifecycle](#8-form-lifecycle)
9. [Form Types (Polymorphic Taxonomy)](#9-form-types-polymorphic-taxonomy)
10. [Form Templates](#10-form-templates)
11. [Form Assignments](#11-form-assignments)
12. [Form Scheduling](#12-form-scheduling)
13. [Event-Driven Architecture](#13-event-driven-architecture)
14. [Security Integration](#14-security-integration)
15. [Plugin Architecture](#15-plugin-architecture)
16. [Forms API](#16-forms-api)
17. [Anti-Patterns](#17-anti-patterns)
18. [Acceptance Criteria](#18-acceptance-criteria)
19. [Compliance Mapping](#19-compliance-mapping)
20. [Revision History](#20-revision-history)

---

## 1. Scope

### 1.1 Purpose

This standard defines the conceptual framework for Synara's User-Defined Forms Generator, a schema-driven system enabling organizations to create, deploy, and manage custom forms with:

- **Dynamic Field Types**: Extensible field type system supporting text, numbers, dates, selections, files, signatures, and custom types
- **User-Defined Enumerations**: Polymorphic choice lists allowing custom options for select, multiselect, radio, and checkbox fields
- **Validation Framework**: Comprehensive validation rules including required fields, patterns, ranges, conditional logic, and custom validators
- **Appearance Formatting**: Configurable form layouts, field styling, grouping, and responsive design
- **Schema Versioning**: Form schema evolution with backward compatibility guarantees
- **Event-Driven Integration**: Cortex bus integration for form lifecycle events

### 1.2 Applicability

This standard applies to:

- Form template designers creating schema definitions
- Application developers integrating forms into workflows
- Quality assurance personnel validating form implementations
- System administrators configuring form storage and security

### 1.3 Design Principles

#### 1.3.1 Schema-First Design

All forms are defined using JSON Schema specifications:

```python
class FormSchemaVersion:
    """Versioned form schema with JSON Schema definition."""

    schema: dict  # JSON Schema structure
    conditional_rules: list  # Conditional logic rules
    version: int  # Incrementing version number
    is_published: bool  # Publication status
```

#### 1.3.2 Separation of Concerns

| Layer           | Responsibility                              | Implementation       |
|-----------------|---------------------------------------------|---------------------|
| Schema Layer    | Form structure and field definitions        | FormSchemaVersion   |
| Data Layer      | Submitted form data storage                 | FormInstance        |
| Validation Layer| Schema and business rule validation         | ConditionalLogicEngine |
| Presentation Layer| HTML/UI rendering                         | RendererPlugin      |
| Event Layer     | Lifecycle event emission                    | Cortex integration  |

#### 1.3.3 Polymorphic Field Types

All field types inherit from a common base with type-specific extensions:

```python
class FieldTypes(TextChoices):
    TEXT = "text", "Text Input"
    NUMBER = "number", "Number"
    DATE = "date", "Date"
    SELECT = "select", "Single Select"
    MULTISELECT = "multiselect", "Multi-Select"
    BOOLEAN = "boolean", "Boolean/Checkbox"
    FILE = "file", "File Upload"
    SIGNATURE = "signature", "Digital Signature"
    # ... additional types
```

---

## 2. Normative References

### 2.1 Internal Standards

| Standard   | Title                                    | Relevance                      |
|------------|------------------------------------------|--------------------------------|
| MOD-001    | Django Model Standard                    | Form model definitions         |
| DAT-001    | Field Naming and Typing Standard         | Field type conventions         |
| DAT-002    | Timestamped Model Standard               | Audit timestamps               |
| EVT-001    | Event Architecture Standard              | Event bus integration          |
| EVT-002    | Event Implementation Standard            | Event handler patterns         |
| SEC-001    | Security Architecture Standard           | Access control                 |
| SEC-002    | Security Implementation Standard         | Permission enforcement         |
| VAL-001    | Validation Standard                      | Input validation patterns      |
| SER-001    | Pydantic Serializer Standard             | API serialization              |
| API-002    | API Implementation Standard              | REST endpoint patterns         |
| BIND-001   | Document Binder Control System           | Form-to-document integration   |
| REF-002    | Reflex Implementation Standard           | Automation reflexes            |
| SIG-001    | Signature Capture and Validation         | Electronic signature hardening |

### 2.2 External Standards

| Standard          | Title                                    | Relevance                      |
|-------------------|------------------------------------------|--------------------------------|
| JSON Schema       | Draft 2020-12                            | Schema definition format       |
| ISO 27001         | A.6.1.2                                  | Form access controls           |
| SOC 2             | CC7.2                                    | Form monitoring                |
| 21 CFR Part 11    | Electronic Signatures                    | Digital signature compliance   |

---

## 3. Form Architecture

### 3.1 Core Models

#### 3.1.1 FormSchemaVersion

The primary model for form schema definitions with versioning support:

```python
class FormSchemaVersion(models.Model):
    """Versioned form schema with JSON Schema definition."""

    # Identification
    name: str  # Human-readable form name
    slug: str  # URL-friendly identifier (unique per version)
    version: int  # Schema version number (auto-incremented)
    description: str  # Optional form description

    # Schema Definition
    schema: dict  # JSON Schema defining form structure
    conditional_rules: list  # Conditional logic rules

    # Status
    is_active: bool  # Whether schema is usable
    is_published: bool  # Whether schema is publicly visible

    # Organization
    domain: ForeignKey  # OrgDomain for multi-tenancy
    tags: list[str]  # Categorization tags

    # Storage
    storage_backend: str  # local, s3, binder, ipfs
    storage_config: dict  # Backend-specific configuration

    # Reflex Integration
    trigger_reflex: bool  # Enable LLM automation
    reflex_llm_schema: ForeignKey  # ReflexLLMSchema reference

    class Meta:
        unique_together = [["slug", "version"]]
```

#### 3.1.2 FormInstance

Submitted form data based on a schema version:

```python
class FormInstance(models.Model):
    """Instance of a submitted form."""

    # Schema Reference
    schema: ForeignKey  # FormSchemaVersion (PROTECT on delete)

    # Submission Data
    data: dict  # Submitted form values (validated)

    # Status
    status: str  # draft, submitted, approved, rejected
    is_valid: bool  # Whether data passed validation
    validation_errors: list  # Error messages if invalid

    # Metadata
    submitted_by: ForeignKey  # User who submitted
    submitted_at: datetime  # Submission timestamp
    updated_at: datetime  # Last update timestamp

    # Integrations
    binder_document: ForeignKey  # BinderDocument on approval
    change_control_log: ForeignKey  # Audit trail entry
    governance_judgment: str  # ALLOW/BLOCK/ESCALATE
```

### 3.2 Schema Structure

Form schemas follow JSON Schema format with Synara extensions:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "title": "Customer Feedback Form",
  "description": "Collect customer satisfaction data",
  "properties": {
    "customer_name": {
      "type": "string",
      "title": "Customer Name",
      "minLength": 2,
      "maxLength": 100
    },
    "satisfaction_rating": {
      "type": "integer",
      "title": "Satisfaction Rating",
      "minimum": 1,
      "maximum": 5,
      "x-synara-field-type": "score",
      "x-synara-display": "stars"
    },
    "feedback_category": {
      "type": "string",
      "title": "Category",
      "enum": ["product", "service", "support", "other"],
      "x-synara-enum-id": "feedback_categories"
    }
  },
  "required": ["customer_name", "satisfaction_rating"]
}
```

### 3.3 Storage Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    FORM STORAGE ARCHITECTURE                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │ FormSchemaVersion│  │  FormInstance   │  │    FormField    │ │
│  │                 │  │                 │  │   (Indexed)     │ │
│  │ • name          │  │ • data (JSON)   │  │ • text_value    │ │
│  │ • schema (JSON) │──│ • status        │──│ • numeric_value │ │
│  │ • version       │  │ • is_valid      │  │ • date_value    │ │
│  │ • tags          │  │ • submitted_by  │  │ • boolean_value │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
│           │                    │                               │
│           ▼                    ▼                               │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                  STORAGE BACKENDS                        │   │
│  ├─────────────────────────────────────────────────────────┤   │
│  │  LOCAL    │   S3 (AWS)   │   BINDER    │    IPFS        │   │
│  │  Files    │   Object     │   Document  │   Distributed  │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.4 Version Control

Form schemas support versioning with migration paths:

```python
def create_new_version(self, schema_updates: dict, user=None) -> FormSchemaVersion:
    """Create new version of this schema."""
    latest = self.get_latest_version()
    new_version = latest.version + 1

    # Merge schema updates
    new_schema = {**self.schema, **schema_updates}

    return FormSchemaVersion.objects.create(
        name=self.name,
        slug=self.slug,
        version=new_version,
        schema=new_schema,
        conditional_rules=self.conditional_rules,
        created_by=user,
        domain=self.domain,
        tags=self.tags,
    )
```

**Version Compatibility Rules:**

| Change Type           | Action                    | Version Increment |
|-----------------------|---------------------------|-------------------|
| Add optional field    | Backward compatible       | Minor (+0.1)      |
| Add required field    | Breaking change           | Major (+1.0)      |
| Remove field          | Breaking change           | Major (+1.0)      |
| Modify field type     | Breaking change           | Major (+1.0)      |
| Update validation     | Evaluate compatibility    | Minor/Major       |
| Update display only   | Non-breaking              | Patch (+0.0.1)    |

---

## 4. Field Type System

### 4.1 Core Field Types

The Forms Generator supports a comprehensive set of field types:

| Field Type    | JSON Schema Type | Description                          | UI Component        |
|---------------|------------------|--------------------------------------|---------------------|
| text          | string           | Single-line text input               | `<input type="text">` |
| textarea      | string           | Multi-line text area                 | `<textarea>`        |
| number        | number/integer   | Numeric input with validation        | `<input type="number">` |
| email         | string (format)  | Email address with pattern validation| `<input type="email">` |
| phone         | string (format)  | Phone number with country patterns   | `<input type="tel">` |
| url           | string (format)  | URL with validation                  | `<input type="url">` |
| date          | string (date)    | Date picker                          | `<input type="date">` |
| datetime      | string (datetime)| Date and time picker                 | `<input type="datetime-local">` |
| select        | string (enum)    | Single selection dropdown            | `<select>`          |
| multiselect   | array            | Multiple selection                   | `<select multiple>` |
| boolean       | boolean          | Checkbox toggle                      | `<input type="checkbox">` |
| radio         | string (enum)    | Radio button group                   | `<input type="radio">` |
| checkbox_group| array            | Multiple checkboxes                  | Multiple checkboxes |
| file          | string (binary)  | File upload                          | `<input type="file">` |
| signature     | string (binary)  | Digital signature capture            | Canvas element      |
| score         | integer          | Rating/score input                   | Stars/slider        |
| relation      | string/integer   | Foreign key to another model         | Async select        |
| json          | object           | JSON data editor                     | Code editor         |

### 4.2 Field Type Definitions

#### 4.2.1 Text Fields

```python
@staticmethod
def text_input(
    label: str,
    placeholder: str = "",
    min_length: int = None,
    max_length: int = None,
    pattern: str = None,
    required: bool = False,
) -> dict:
    """Single-line text input field."""
    return {
        "type": "text",
        "label": label,
        "placeholder": placeholder,
        "required": required,
        "validation": {
            "minLength": min_length,
            "maxLength": max_length,
            "pattern": pattern,
        },
    }
```

#### 4.2.2 Selection Fields

```python
@staticmethod
def select(
    label: str,
    options: list[dict],  # [{"value": "val", "label": "Display"}]
    required: bool = False,
    placeholder: str = "Select an option...",
) -> dict:
    """Single select dropdown with user-defined options."""
    return {
        "type": "select",
        "label": label,
        "required": required,
        "placeholder": placeholder,
        "options": options,
    }

@staticmethod
def multiselect(
    label: str,
    options: list[dict],
    min_selections: int = None,
    max_selections: int = None,
    required: bool = False,
) -> dict:
    """Multi-select dropdown with polymorphic options."""
    return {
        "type": "multiselect",
        "label": label,
        "required": required,
        "options": options,
        "validation": {
            "minSelections": min_selections,
            "maxSelections": max_selections,
        },
    }
```

#### 4.2.3 Score/Rating Fields

```python
@staticmethod
def score(
    label: str,
    min_score: int = 1,
    max_score: int = 5,
    step: int = 1,
    display_type: str = "stars",  # stars, slider, buttons
    required: bool = False,
) -> dict:
    """Score/rating field with configurable display."""
    return {
        "type": "score",
        "label": label,
        "required": required,
        "display_type": display_type,
        "min": min_score,
        "max": max_score,
        "step": step,
    }
```

#### 4.2.4 File Upload Fields

```python
@staticmethod
def file_upload(
    label: str,
    allowed_types: list[str] = None,  # MIME types
    max_size_mb: float = 10,
    multiple: bool = False,
    required: bool = False,
) -> dict:
    """File upload field with type and size validation."""
    return {
        "type": "file",
        "label": label,
        "required": required,
        "multiple": multiple,
        "validation": {
            "allowedTypes": allowed_types or [],
            "maxSizeMB": max_size_mb,
        },
    }
```

#### 4.2.5 Digital Signature Fields

```python
@staticmethod
def signature(
    label: str = "Signature",
    required: bool = True,
    width: int = 400,
    height: int = 200,
) -> dict:
    """Digital signature field (21 CFR Part 11 compliant)."""
    return {
        "type": "signature",
        "label": label,
        "required": required,
        "width": width,
        "height": height,
        "validation": {
            "minStrokes": 1,
            "message": "Please provide your signature",
        },
    }
```

### 4.3 Composite Field Types

#### 4.3.1 Address Groups

```python
@staticmethod
def address(label: str = "Address", country: str = "US", required: bool = False) -> dict:
    """Composite address field group."""
    return {
        "type": "group",
        "label": label,
        "required": required,
        "fields": [
            {"id": "street1", "type": "text", "label": "Street Address", "required": required},
            {"id": "street2", "type": "text", "label": "Apt/Suite/Floor", "required": False},
            {"id": "city", "type": "text", "label": "City", "required": required},
            {"id": "state", "type": "text", "label": "State/Province", "required": required},
            {"id": "postal_code", "type": "text", "label": "ZIP/Postal Code", "required": required},
            {"id": "country", "type": "select", "label": "Country", "default": country, "required": required},
        ],
    }
```

#### 4.3.2 Repeater Fields

```python
@staticmethod
def repeater(
    label: str,
    item_label: str,
    fields: list[dict],
    min_items: int = 0,
    max_items: int = None,
) -> dict:
    """Repeater field (dynamic array of field groups)."""
    return {
        "type": "repeater",
        "label": label,
        "item_label": item_label,
        "fields": fields,
        "validation": {
            "minItems": min_items,
            "maxItems": max_items,
        },
    }
```

### 4.4 Model Relation Fields

```python
@staticmethod
def relation(
    label: str,
    related_model: str,  # e.g., "org.OrgDomain"
    display_field: str = "name",
    filter_field: str = None,
    filter_value: Any = None,
    required: bool = False,
    multiple: bool = False,
) -> dict:
    """Model relation field (ForeignKey/ManyToMany)."""
    return {
        "type": "relation",
        "label": label,
        "required": required,
        "multiple": multiple,
        "related_model": related_model,
        "display_field": display_field,
        "filter": {"field": filter_field, "value": filter_value} if filter_field else None,
    }
```

---

## 5. User-Defined Enumerations

### 5.1 Polymorphic Choice System

User-defined enumerations enable custom options for selection fields. The system supports polymorphic choices that can be:

- **Static**: Defined in schema at design time
- **Dynamic**: Loaded from database at runtime
- **Referenced**: Shared across multiple forms via enum registry

### 5.2 Choice Definition Patterns

#### 5.2.1 Inline Static Choices

```json
{
  "type": "string",
  "title": "Priority Level",
  "enum": ["low", "medium", "high", "critical"],
  "x-synara-enum-labels": {
    "low": "Low Priority",
    "medium": "Medium Priority",
    "high": "High Priority",
    "critical": "Critical - Immediate Action"
  }
}
```

#### 5.2.2 Option Objects Pattern

```python
options = [
    {"value": "draft", "label": "Draft", "icon": "edit", "color": "#gray"},
    {"value": "review", "label": "In Review", "icon": "eye", "color": "#blue"},
    {"value": "approved", "label": "Approved", "icon": "check", "color": "#green"},
    {"value": "rejected", "label": "Rejected", "icon": "x", "color": "#red"},
]

field = FieldLibrary.select(
    label="Document Status",
    options=options,
    required=True,
)
```

#### 5.2.3 Database-Driven Choices

```python
class FormChoice(models.Model):
    """User-defined choices for form items."""

    item: ForeignKey  # FormItem reference
    value: str  # Internal value (stored)
    display_text: str  # User-visible label
    order: int  # Display order
    metadata: dict  # Additional attributes (icon, color, etc.)

    class Meta:
        ordering = ["order"]
```

### 5.3 Enum Registry

Shared enumerations can be registered and referenced across forms:

```python
class EnumRegistry:
    """Registry for shared enumeration definitions."""

    _enums: dict[str, list[dict]] = {}

    @classmethod
    def register(cls, enum_id: str, options: list[dict]) -> None:
        """Register a shared enumeration."""
        cls._enums[enum_id] = options

    @classmethod
    def get(cls, enum_id: str) -> list[dict]:
        """Get enumeration options by ID."""
        return cls._enums.get(enum_id, [])

    @classmethod
    def resolve_schema(cls, schema: dict) -> dict:
        """Resolve enum references in schema."""
        if "x-synara-enum-id" in schema:
            enum_id = schema["x-synara-enum-id"]
            options = cls.get(enum_id)
            schema["enum"] = [opt["value"] for opt in options]
            schema["x-synara-options"] = options
        return schema


# Registration example
EnumRegistry.register("document_status", [
    {"value": "draft", "label": "Draft"},
    {"value": "review", "label": "In Review"},
    {"value": "approved", "label": "Approved"},
    {"value": "archived", "label": "Archived"},
])
```

### 5.4 Choice Validation

#### 5.4.1 Single Selection Validation

```python
def validate_single_choice(value: str, options: list[dict]) -> tuple[bool, str]:
    """Validate single selection against allowed options."""
    valid_values = {opt["value"] for opt in options}

    if value not in valid_values:
        return False, f"Invalid choice: {value}. Must be one of: {valid_values}"

    return True, ""
```

#### 5.4.2 Multi-Selection Validation

```python
def validate_multi_choice(
    values: list[str],
    options: list[dict],
    min_selections: int = None,
    max_selections: int = None,
) -> tuple[bool, list[str]]:
    """Validate multiple selections with count constraints."""
    errors = []
    valid_values = {opt["value"] for opt in options}

    # Check all values are valid
    invalid = set(values) - valid_values
    if invalid:
        errors.append(f"Invalid choices: {invalid}")

    # Check count constraints
    if min_selections and len(values) < min_selections:
        errors.append(f"Select at least {min_selections} options")

    if max_selections and len(values) > max_selections:
        errors.append(f"Select at most {max_selections} options")

    return len(errors) == 0, errors
```

### 5.5 Dynamic Option Loading

For large or context-dependent option lists:

```python
class DynamicOptionLoader:
    """Load options dynamically based on context."""

    @staticmethod
    def load_from_model(
        model_path: str,  # e.g., "org.OrgDomain"
        display_field: str = "name",
        value_field: str = "id",
        filters: dict = None,
    ) -> list[dict]:
        """Load options from Django model."""
        from django.apps import apps

        app_label, model_name = model_path.split(".")
        model = apps.get_model(app_label, model_name)

        queryset = model.objects.all()
        if filters:
            queryset = queryset.filter(**filters)

        return [
            {"value": str(getattr(obj, value_field)), "label": getattr(obj, display_field)}
            for obj in queryset
        ]

    @staticmethod
    def load_cascading(
        parent_value: str,
        child_model: str,
        parent_field: str,
    ) -> list[dict]:
        """Load child options based on parent selection."""
        return DynamicOptionLoader.load_from_model(
            model_path=child_model,
            filters={parent_field: parent_value},
        )
```

### 5.6 Choice Display Customization

```python
class ChoiceDisplayConfig:
    """Configuration for choice display formatting."""

    show_icons: bool = True
    show_colors: bool = True
    show_descriptions: bool = False
    layout: str = "vertical"  # vertical, horizontal, grid
    columns: int = 2  # For grid layout
    searchable: bool = False  # Enable search for large lists
    grouped: bool = False  # Group options by category


# Example with rich options
options = [
    {
        "value": "bug",
        "label": "Bug Report",
        "icon": "bug",
        "color": "#dc2626",
        "description": "Report a software defect",
        "group": "Issues",
    },
    {
        "value": "feature",
        "label": "Feature Request",
        "icon": "lightbulb",
        "color": "#2563eb",
        "description": "Suggest a new feature",
        "group": "Issues",
    },
    {
        "value": "question",
        "label": "Question",
        "icon": "question",
        "color": "#7c3aed",
        "description": "Ask a question",
        "group": "Support",
    },
]
```

---

## 6. Validation Framework

### 6.1 Validation Architecture

The Forms Generator implements a multi-layer validation system:

```
┌─────────────────────────────────────────────────────────────────┐
│                    VALIDATION ARCHITECTURE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │              LAYER 1: JSON SCHEMA VALIDATION             │   │
│  │  • Type checking (string, number, boolean, etc.)         │   │
│  │  • Format validation (email, url, date, etc.)            │   │
│  │  • Range constraints (min, max, minLength, maxLength)    │   │
│  │  • Pattern matching (regex)                              │   │
│  │  • Required fields                                        │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              ▼                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │           LAYER 2: CONDITIONAL LOGIC ENGINE              │   │
│  │  • Field visibility rules                                │   │
│  │  • Conditional required fields                           │   │
│  │  • Dynamic validation rules                              │   │
│  │  • Cross-field dependencies                              │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              ▼                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │            LAYER 3: CUSTOM VALIDATOR PLUGINS             │   │
│  │  • Business rule validation                              │   │
│  │  • External service validation                           │   │
│  │  • Domain-specific validators                            │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 6.2 JSON Schema Validation

Standard JSON Schema validation rules:

```python
def validate_data(self, data: dict) -> tuple[bool, list[str]]:
    """Validate submitted data against schema."""
    from jsonschema import ValidationError, validate

    errors = []

    try:
        validate(instance=data, schema=self.schema)
        return (True, [])
    except ValidationError as e:
        errors.append(f"Schema validation error: {e.message}")
        return (False, errors)
```

#### 6.2.1 Validation Rule Types

| Rule Type     | JSON Schema Key | Example                          |
|---------------|-----------------|----------------------------------|
| Required      | required        | `"required": ["name", "email"]`  |
| Type          | type            | `"type": "string"`               |
| Minimum       | minimum         | `"minimum": 0`                   |
| Maximum       | maximum         | `"maximum": 100`                 |
| Min Length    | minLength       | `"minLength": 3`                 |
| Max Length    | maxLength       | `"maxLength": 255`               |
| Pattern       | pattern         | `"pattern": "^[A-Z]{2}\\d{4}$"`  |
| Format        | format          | `"format": "email"`              |
| Enum          | enum            | `"enum": ["a", "b", "c"]`        |
| Min Items     | minItems        | `"minItems": 1`                  |
| Max Items     | maxItems        | `"maxItems": 10`                 |
| Unique Items  | uniqueItems     | `"uniqueItems": true`            |

### 6.3 Conditional Logic Engine

The `ConditionalLogicEngine` evaluates dynamic rules based on form data:

```python
class ConditionalLogicEngine:
    """Engine for evaluating conditional logic rules."""

    OPERATORS = {
        "eq": operator.eq,           # Equals
        "ne": operator.ne,           # Not equals
        "gt": operator.gt,           # Greater than
        "lt": operator.lt,           # Less than
        "gte": operator.ge,          # Greater or equal
        "lte": operator.le,          # Less or equal
        "contains": lambda a, b: b in a,
        "not_contains": lambda a, b: b not in a,
        "in": lambda a, b: a in b,
        "not_in": lambda a, b: a not in b,
        "is_empty": lambda a, _: a in (None, "", [], {}),
        "not_empty": lambda a, _: a not in (None, "", [], {}),
        "regex_match": lambda a, b: bool(re.match(b, str(a))),
        "starts_with": lambda a, b: str(a).startswith(str(b)),
        "ends_with": lambda a, b: str(a).endswith(str(b)),
    }

    def evaluate(self, data: dict) -> dict[str, dict]:
        """
        Evaluate all rules against provided data.

        Returns:
            Dict mapping field_id -> {
                'visible': bool,
                'required': bool,
                'enabled': bool,
                'validation_rules': list
            }
        """
```

#### 6.3.1 Rule Builder Pattern

```python
# Fluent API for building conditional rules
rule = (
    RuleBuilder.field("email_address")
    .visible_when("wants_newsletter", "eq", True)
    .required_when("contact_preference", "eq", "email")
    .enabled_when("account_type", "ne", "guest")
    .validate_when("domain", "eq", "enterprise", "email_domain_required")
    .build()
)

# Result:
{
    "field_id": "email_address",
    "visibility": {
        "condition": "AND",
        "rules": [{"field": "wants_newsletter", "operator": "eq", "value": True}]
    },
    "required": {
        "condition": "AND",
        "rules": [{"field": "contact_preference", "operator": "eq", "value": "email"}]
    }
}
```

### 6.4 Conditional Rule Types

#### 6.4.1 Visibility Rules

Control when fields are shown or hidden:

```json
{
  "field_id": "spouse_name",
  "visibility": {
    "condition": "AND",
    "rules": [
      {"field": "marital_status", "operator": "in", "value": ["married", "civil_union"]}
    ]
  }
}
```

#### 6.4.2 Conditional Required

Make fields required based on other values:

```json
{
  "field_id": "company_name",
  "required": {
    "condition": "OR",
    "rules": [
      {"field": "account_type", "operator": "eq", "value": "business"},
      {"field": "role", "operator": "eq", "value": "administrator"}
    ]
  }
}
```

#### 6.4.3 Cross-Field Validation

Validate relationships between fields:

```python
{
    "field_id": "end_date",
    "conditional_validation": [
        {
            "condition": {
                "condition": "AND",
                "rules": [{"field": "start_date", "operator": "not_empty", "value": None}]
            },
            "rule": "end_date_after_start",
        }
    ]
}
```

### 6.5 Custom Validators

Implement custom validation logic via plugins:

```python
class ValidatorPlugin(ABC):
    """Base class for validator plugins."""

    @abstractmethod
    def validate(
        self,
        form_instance,
        context: Optional[dict] = None,
    ) -> tuple[bool, list[str]]:
        """Validate form instance. Returns (is_valid, errors)."""
        pass


class EmailDomainValidator(ValidatorPlugin):
    """Validate email belongs to allowed domains."""

    ALLOWED_DOMAINS = ["company.com", "partner.org"]

    def validate(self, form_instance, context=None) -> tuple[bool, list[str]]:
        email = form_instance.data.get("email", "")
        domain = email.split("@")[-1] if "@" in email else ""

        if domain not in self.ALLOWED_DOMAINS:
            return False, [f"Email domain '{domain}' not allowed"]

        return True, []
```

---

## 7. Appearance Formatting

### 7.1 Layout System

Forms support flexible layouts for field organization:

#### 7.1.1 Layout Modes

| Mode       | Description                           | Use Case                    |
|------------|---------------------------------------|-----------------------------|
| vertical   | Stack fields vertically (default)     | Simple forms, mobile        |
| horizontal | Side-by-side field/label layout       | Compact desktop forms       |
| grid       | CSS Grid with configurable columns    | Complex multi-column forms  |
| wizard     | Multi-step wizard navigation          | Long forms, guided input    |
| tabs       | Tabbed sections                       | Categorized form fields     |

#### 7.1.2 Grid Layout Configuration

```python
layout_config = {
    "type": "grid",
    "columns": 2,
    "gap": "16px",
    "responsive": {
        "mobile": {"columns": 1},
        "tablet": {"columns": 2},
        "desktop": {"columns": 3},
    },
    "areas": [
        ["name", "email"],
        ["address", "address"],
        ["city", "state", "zip"],
    ],
}
```

### 7.2 Field Styling

#### 7.2.1 Size Options

```python
class FieldSize:
    XS = "xs"   # Extra small (2-3 chars)
    SM = "sm"   # Small (short text)
    MD = "md"   # Medium (default)
    LG = "lg"   # Large (long text)
    XL = "xl"   # Extra large (textarea)
    FULL = "full"  # Full width


field = {
    "type": "text",
    "label": "Full Name",
    "x-synara-size": "lg",
    "x-synara-width": "50%",  # Explicit width
}
```

#### 7.2.2 Visual Customization

```python
field_style = {
    "x-synara-style": {
        "labelPosition": "top",      # top, left, floating
        "labelWidth": "120px",       # For left labels
        "borderStyle": "rounded",    # rounded, square, underline
        "variant": "outlined",       # outlined, filled, standard
        "color": "primary",          # primary, secondary, custom
        "backgroundColor": "#f5f5f5",
        "textAlign": "left",
        "fontSize": "14px",
    }
}
```

### 7.3 Field Grouping

#### 7.3.1 Section Dividers

```python
schema = {
    "type": "object",
    "x-synara-sections": [
        {
            "id": "personal",
            "title": "Personal Information",
            "description": "Enter your basic details",
            "icon": "user",
            "collapsed": False,
            "fields": ["first_name", "last_name", "email", "phone"],
        },
        {
            "id": "address",
            "title": "Address",
            "description": "Your mailing address",
            "icon": "map-pin",
            "collapsed": True,
            "fields": ["street", "city", "state", "zip"],
        },
    ],
}
```

#### 7.3.2 Fieldsets

```python
fieldset = {
    "type": "group",
    "label": "Contact Preferences",
    "collapsible": True,
    "defaultCollapsed": False,
    "icon": "settings",
    "style": {
        "border": "1px solid #e2e8f0",
        "borderRadius": "8px",
        "padding": "16px",
    },
    "fields": [
        {"id": "contact_email", "type": "boolean", "label": "Email"},
        {"id": "contact_phone", "type": "boolean", "label": "Phone"},
        {"id": "contact_sms", "type": "boolean", "label": "SMS"},
    ],
}
```

### 7.4 Responsive Design

```python
responsive_config = {
    "breakpoints": {
        "mobile": "max-width: 480px",
        "tablet": "max-width: 768px",
        "desktop": "min-width: 769px",
    },
    "mobile": {
        "layout": "vertical",
        "labelPosition": "top",
        "fieldWidth": "100%",
    },
    "tablet": {
        "layout": "grid",
        "columns": 2,
    },
    "desktop": {
        "layout": "grid",
        "columns": 3,
        "labelPosition": "left",
    },
}
```

### 7.5 Theming

#### 7.5.1 Theme Configuration

```python
form_theme = {
    "colors": {
        "primary": "#3b82f6",
        "secondary": "#6b7280",
        "success": "#10b981",
        "warning": "#f59e0b",
        "error": "#ef4444",
        "background": "#ffffff",
        "surface": "#f9fafb",
        "text": "#1f2937",
        "textSecondary": "#6b7280",
    },
    "typography": {
        "fontFamily": "'Inter', sans-serif",
        "fontSize": {
            "xs": "12px",
            "sm": "14px",
            "base": "16px",
            "lg": "18px",
            "xl": "20px",
        },
    },
    "spacing": {
        "fieldGap": "16px",
        "sectionGap": "24px",
        "labelGap": "8px",
    },
    "borders": {
        "radius": "6px",
        "width": "1px",
        "color": "#e5e7eb",
        "focusColor": "#3b82f6",
    },
}
```

### 7.6 Help Text and Tooltips

```python
field = {
    "type": "text",
    "label": "SSN",
    "x-synara-help": {
        "text": "Enter your 9-digit Social Security Number",
        "position": "below",  # below, tooltip, inline
        "icon": "info",
    },
    "x-synara-tooltip": {
        "content": "Your SSN is encrypted and stored securely",
        "position": "right",
    },
    "x-synara-placeholder": "XXX-XX-XXXX",
    "x-synara-prefix": "SSN:",
    "x-synara-suffix": None,
}
```

### 7.7 Rendering Plugins

```python
class RendererPlugin(ABC):
    """Base class for renderer plugins."""

    @abstractmethod
    def render(self, form_schema, context: Optional[dict] = None) -> str:
        """Render form schema to HTML/template."""
        pass


class HTMLRendererPlugin(RendererPlugin):
    """HTML form renderer."""

    def render(self, form_schema, context=None) -> str:
        html = f'''
        <div class="form-container">
            <h2>{form_schema.name}</h2>
            <form id="form-{form_schema.slug}" method="post">
        '''

        for field_name, field_schema in form_schema.schema.get("properties", {}).items():
            html += self._render_field(field_name, field_schema)

        html += '''
                <button type="submit">Submit</button>
            </form>
        </div>
        '''
        return html
```

---

## 8. Form Lifecycle

### 8.1 Lifecycle States

```
┌─────────────────────────────────────────────────────────────────┐
│                      FORM LIFECYCLE                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│    ┌──────────┐     ┌───────────┐     ┌───────────┐            │
│    │  DRAFT   │────▶│ SUBMITTED │────▶│ APPROVED  │            │
│    └──────────┘     └───────────┘     └───────────┘            │
│         │                 │                 │                    │
│         │                 │                 ▼                    │
│         │                 │           ┌───────────┐             │
│         │                 │           │  BINDER   │             │
│         │                 │           │ DOCUMENT  │             │
│         │                 │           └───────────┘             │
│         │                 │                                      │
│         │                 ▼                                      │
│         │           ┌───────────┐                               │
│         │           │ REJECTED  │                               │
│         │           └───────────┘                               │
│         │                 │                                      │
│         └─────────────────┘  (revise and resubmit)              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 8.2 Status Definitions

| Status    | Description                              | Allowed Transitions       |
|-----------|------------------------------------------|---------------------------|
| draft     | Form saved but not submitted             | submitted                 |
| submitted | Form submitted for review                | approved, rejected        |
| approved  | Form approved by reviewer                | (terminal)                |
| rejected  | Form rejected with feedback              | draft (for revision)      |

### 8.3 Draft Management

The `FormDraft` model supports auto-save and work-in-progress:

```python
class FormDraft(models.Model):
    """Draft version of form instance (autosave)."""

    schema: ForeignKey  # FormSchemaVersion
    data: dict  # Partial form data
    created_by: ForeignKey  # User
    draft_key: str  # Unique identifier

    class Meta:
        unique_together = [["schema", "created_by", "draft_key"]]

    def convert_to_instance(self, status="submitted") -> FormInstance:
        """Convert draft to form instance."""
        instance = FormInstance.objects.create(
            schema=self.schema,
            data=self.data,
            submitted_by=self.created_by,
            status=status,
        )
        self.delete()  # Remove draft after conversion
        return instance
```

### 8.4 Approval Workflow

When a form is approved, it integrates with the Binder document system:

```python
def handle_approval(form_instance):
    """Process form approval (BIND-001 integration)."""
    # Generate PDF content
    pdf_content = form_instance.export_as_pdf()

    # Create Binder document
    doc_id = f"FORM-{form_instance.schema.slug}-{form_instance.id}"
    binder_doc = BinderDocument.objects.create(
        document_id=doc_id,
        title=f"{form_instance.schema.name} - Instance #{form_instance.id}",
        document_type="record",
        content=f"Form Submission: {form_instance.schema.name}",
        content_hash=hashlib.sha256(pdf_content).hexdigest(),
        status="approved",
    )

    # Create signature
    if form_instance.submitted_by:
        BinderSignature.objects.create(
            document=binder_doc,
            signer_username=form_instance.submitted_by.username,
            signature_meaning="approved",
        )

    # Link to form instance
    form_instance.binder_document = binder_doc
    form_instance.save()
```

---

## 9. Form Types (Polymorphic Taxonomy)

### 9.1 Overview

Form types define the purpose and behavior of forms within the system. Following the Polymorphic Taxonomy Principle (SYS-100 §8.7), form types are stored in tenant-scoped registries rather than hardcoded enumerations, allowing organizations to customize their form categorization.

### 9.2 FormTypeRegistry

```python
class FormTypeRegistry(TenantScopedModel):
    """
    User-defined form types per SYS-100 §8.7.

    Allows tenants to define custom form categories such as:
    - Audits (internal, external, supplier)
    - Inspections (safety, quality, environmental)
    - Checklists (daily, weekly, maintenance)
    - Assessments (risk, compliance, performance)
    - Surveys (customer, employee, vendor)
    """

    code: str  # Unique code within tenant (e.g., "audit_internal")
    label: str  # Display name (e.g., "Internal Audit")
    description: str  # Detailed description
    display_order: int  # Sort order in UI
    is_active: bool  # Soft delete flag

    # Behavior Configuration
    requires_assignment: bool  # Must be assigned to user
    requires_scheduling: bool  # Supports recurring schedules
    requires_approval: bool  # Needs approval workflow
    default_due_days: int  # Default days until due (0 = no due date)

    # Integration
    icon: str  # UI icon identifier
    color: str  # UI color code
    metadata: dict  # Additional type-specific configuration

    class Meta:
        unique_together = [["tenant_id", "code"]]
```

### 9.3 Seed Values

Default form types provided for new tenants:

| Code | Label | Requires Assignment | Requires Scheduling | Default Due Days |
|------|-------|---------------------|---------------------|------------------|
| `audit` | Audit | Yes | Yes | 30 |
| `inspection` | Inspection | Yes | Yes | 7 |
| `checklist` | Checklist | No | Yes | 1 |
| `assessment` | Assessment | Yes | No | 14 |
| `survey` | Survey | No | No | 0 |
| `form` | General Form | No | No | 0 |

### 9.4 Type-Specific Behavior

Form types influence system behavior:

```python
def get_form_behavior(form_type: FormTypeRegistry) -> dict:
    """Determine form behavior based on type configuration."""
    return {
        "show_assignment_ui": form_type.requires_assignment,
        "show_scheduling_ui": form_type.requires_scheduling,
        "enable_approval_workflow": form_type.requires_approval,
        "calculate_due_date": form_type.default_due_days > 0,
        "auto_create_from_schedule": form_type.requires_scheduling,
    }
```

---

## 10. Form Templates

### 10.1 Template Architecture

Form templates provide reusable, versioned form definitions that can be instantiated for specific purposes. Templates separate form structure from form instances.

```
┌─────────────────────────────────────────────────────────────────┐
│                   FORM TEMPLATE ARCHITECTURE                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────┐     ┌─────────────────┐                    │
│  │  FormTemplate   │────▶│ FormSchemaVersion│                   │
│  │  (Logical)      │     │ (Physical Schema)│                   │
│  └─────────────────┘     └─────────────────┘                    │
│          │                        │                              │
│          │                        ▼                              │
│          │               ┌─────────────────┐                    │
│          │               │  FormInstance   │                    │
│          │               │  (Submission)   │                    │
│          │               └─────────────────┘                    │
│          │                                                       │
│          ▼                                                       │
│  ┌─────────────────┐     ┌─────────────────┐                    │
│  │ FormTypeRegistry│     │  FormSchedule   │                    │
│  │ (Type Config)   │     │ (Recurring)     │                    │
│  └─────────────────┘     └─────────────────┘                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 10.2 FormTemplate Model

```python
class FormTemplate(SecureBaseModel):
    """
    Logical form template linking type, schema, and configuration.

    Templates provide a stable reference for form assignments and
    schedules while allowing schema versions to evolve independently.
    """

    # Identification
    name: str  # Template name (e.g., "Monthly Safety Audit")
    code: str  # Unique code per tenant (e.g., "monthly_safety_audit")
    description: str  # Template purpose and usage

    # Type Association
    form_type: ForeignKey  # FormTypeRegistry reference

    # Schema Reference
    current_schema: ForeignKey  # Active FormSchemaVersion

    # Status
    is_active: bool  # Available for use
    is_published: bool  # Visible to users

    # Configuration
    default_assignee_role: str  # Default role for assignments
    notification_config: dict  # Notification preferences
    metadata: dict  # Additional template-specific config

    # Audit
    created_by: ForeignKey  # Creator
    published_at: datetime  # Publication timestamp

    class Meta:
        unique_together = [["tenant_id", "code"]]
```

### 10.3 Template Versioning

Templates reference schema versions, enabling controlled evolution:

```python
def upgrade_template_schema(
    template: FormTemplate,
    new_schema: FormSchemaVersion,
    migration_strategy: str = "preserve",  # preserve, migrate, reject
) -> bool:
    """
    Upgrade template to new schema version.

    Args:
        template: Template to upgrade
        new_schema: New schema version
        migration_strategy:
            - preserve: Keep existing instances on old schema
            - migrate: Update compatible instances to new schema
            - reject: Block if incompatible instances exist

    Returns:
        Success status
    """
    # Validate schema compatibility
    is_compatible = validate_schema_compatibility(
        template.current_schema,
        new_schema,
    )

    if not is_compatible and migration_strategy == "reject":
        raise SchemaIncompatibleError(
            f"Schema {new_schema.version} incompatible with existing instances"
        )

    # Update template
    old_schema = template.current_schema
    template.current_schema = new_schema
    template.save()

    # Emit event
    Cortex.publish("forms.template.schema_upgraded", {
        "template_id": template.id,
        "old_schema_version": old_schema.version,
        "new_schema_version": new_schema.version,
        "migration_strategy": migration_strategy,
    })

    return True
```

### 10.4 Template Usage Patterns

#### 10.4.1 Creating from Template

```python
def create_form_from_template(
    template: FormTemplate,
    assigned_to: User = None,
    due_date: datetime = None,
    context: dict = None,
) -> FormInstance:
    """Create new form instance from template."""

    # Apply type defaults
    if template.form_type.requires_assignment and not assigned_to:
        raise ValueError("Template type requires assignment")

    if due_date is None and template.form_type.default_due_days > 0:
        due_date = timezone.now() + timedelta(
            days=template.form_type.default_due_days
        )

    # Create instance
    instance = FormInstance.objects.create(
        schema=template.current_schema,
        template=template,
        assigned_to=assigned_to,
        due_date=due_date,
        status="assigned" if assigned_to else "draft",
        context=context or {},
    )

    return instance
```

---

## 11. Form Assignments

### 11.1 Assignment Model

Form assignments enable tracking of form completion responsibilities:

```python
class FormAssignment(SecureBaseModel):
    """
    Assignment of a form to a user for completion.

    Supports both ad-hoc assignments and scheduled recurring assignments.
    """

    # Assignment Target
    template: ForeignKey  # FormTemplate reference
    form_instance: ForeignKey  # Created FormInstance (nullable until accepted)

    # Assignee
    assigned_to: ForeignKey  # User responsible for completion
    assigned_by: ForeignKey  # User who made the assignment
    assigned_at: datetime  # Assignment timestamp

    # Scheduling
    due_date: datetime  # When form is due
    schedule: ForeignKey  # FormSchedule reference (nullable for ad-hoc)

    # Status
    status: str  # assigned, accepted, in_progress, completed, overdue, cancelled

    # Completion
    started_at: datetime  # When user began form
    completed_at: datetime  # When form was completed
    completion_notes: str  # Notes from assignee

    # Context
    context: dict  # Assignment-specific context/metadata
    priority: str  # low, normal, high, urgent

    class Meta:
        indexes = [
            ["tenant_id", "assigned_to", "status"],
            ["tenant_id", "due_date", "status"],
        ]
```

### 11.2 Assignment Status Lifecycle

```
┌─────────────────────────────────────────────────────────────────┐
│                  ASSIGNMENT STATUS LIFECYCLE                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│    ┌──────────┐     ┌───────────┐     ┌─────────────┐          │
│    │ ASSIGNED │────▶│ ACCEPTED  │────▶│ IN_PROGRESS │          │
│    └──────────┘     └───────────┘     └─────────────┘          │
│         │                                     │                  │
│         │                                     ▼                  │
│         │                             ┌─────────────┐           │
│         │                             │  COMPLETED  │           │
│         │                             └─────────────┘           │
│         │                                     │                  │
│         ▼                                     ▼                  │
│    ┌──────────┐                       ┌─────────────┐           │
│    │ OVERDUE  │──────────────────────▶│  ESCALATED  │           │
│    └──────────┘                       └─────────────┘           │
│         │                                                        │
│         ▼                                                        │
│    ┌──────────┐                                                  │
│    │CANCELLED │                                                  │
│    └──────────┘                                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 11.3 Assignment Status Definitions

| Status | Description | Allowed Transitions |
|--------|-------------|---------------------|
| assigned | Form assigned, awaiting acceptance | accepted, overdue, cancelled |
| accepted | User accepted assignment | in_progress, overdue, cancelled |
| in_progress | User actively working on form | completed, overdue |
| completed | Form completed and submitted | (terminal) |
| overdue | Past due date without completion | completed, escalated, cancelled |
| escalated | Escalated to manager/supervisor | completed, cancelled |
| cancelled | Assignment cancelled | (terminal) |

### 11.4 Assignment Primitives

```python
def create_assignment(*, params: dict, context: dict) -> dict:
    """
    Create form assignment for user.

    Args:
        params: {
            template_id: int - FormTemplate ID
            assigned_to_id: int - User ID
            due_date: datetime (optional)
            priority: str (optional) - low, normal, high, urgent
            context: dict (optional) - Assignment context
        }
        context: Event context

    Returns:
        {assignment_id, status, due_date, form_instance_id}
    """
    template = FormTemplate.objects.get(id=params["template_id"])
    assigned_to = User.objects.get(id=params["assigned_to_id"])

    # Calculate due date
    due_date = params.get("due_date")
    if not due_date and template.form_type.default_due_days > 0:
        due_date = timezone.now() + timedelta(
            days=template.form_type.default_due_days
        )

    # Create form instance
    form_instance = FormInstance.objects.create(
        schema=template.current_schema,
        template=template,
        status="draft",
    )

    # Create assignment
    assignment = FormAssignment.objects.create(
        template=template,
        form_instance=form_instance,
        assigned_to=assigned_to,
        assigned_by=context.get("user"),
        due_date=due_date,
        status="assigned",
        priority=params.get("priority", "normal"),
        context=params.get("context", {}),
    )

    # Emit event
    Cortex.publish("forms.assignment.created", {
        "assignment_id": assignment.id,
        "template_id": template.id,
        "assigned_to_id": assigned_to.id,
        "due_date": due_date.isoformat() if due_date else None,
    })

    return {
        "assignment_id": assignment.id,
        "status": "assigned",
        "due_date": due_date,
        "form_instance_id": form_instance.id,
    }


def complete_assignment(*, params: dict, context: dict) -> dict:
    """
    Mark assignment as completed.

    Args:
        params: {
            assignment_id: int
            completion_notes: str (optional)
        }
        context: Event context

    Returns:
        {assignment_id, status, completed_at}
    """
    assignment = FormAssignment.objects.get(id=params["assignment_id"])

    # Validate form is submitted
    if assignment.form_instance.status not in ["submitted", "approved"]:
        raise ValueError("Form must be submitted before completing assignment")

    # Update assignment
    assignment.status = "completed"
    assignment.completed_at = timezone.now()
    assignment.completion_notes = params.get("completion_notes", "")
    assignment.save()

    # Emit event
    Cortex.publish("forms.assignment.completed", {
        "assignment_id": assignment.id,
        "completed_at": assignment.completed_at.isoformat(),
        "was_overdue": assignment.due_date and assignment.completed_at > assignment.due_date,
    })

    return {
        "assignment_id": assignment.id,
        "status": "completed",
        "completed_at": assignment.completed_at,
    }
```

---

## 12. Form Scheduling

### 12.1 Schedule Model

Form schedules enable recurring form generation and assignment:

```python
class FormSchedule(SecureBaseModel):
    """
    Recurring schedule for automatic form generation and assignment.

    Integrates with Meridian scheduler for temporal execution.
    """

    # Schedule Identity
    name: str  # Schedule name (e.g., "Weekly Safety Inspection")
    code: str  # Unique code per tenant
    description: str  # Schedule purpose

    # Template Reference
    template: ForeignKey  # FormTemplate to instantiate

    # Timing Configuration
    schedule_type: str  # daily, weekly, monthly, quarterly, annual, cron
    cron_expression: str  # Cron expression for custom schedules
    timezone: str  # Schedule timezone (e.g., "America/New_York")

    # Assignment Configuration
    assignee_type: str  # user, role, rotation, dynamic
    assignee_config: dict  # Type-specific configuration

    # Schedule Window
    start_date: date  # When schedule begins
    end_date: date  # When schedule ends (nullable for indefinite)

    # Status
    is_active: bool  # Schedule enabled
    last_run_at: datetime  # Last execution timestamp
    next_run_at: datetime  # Next scheduled execution

    # Behavior
    create_days_before: int  # Days before due to create assignment
    notification_config: dict  # Reminder configuration

    class Meta:
        unique_together = [["tenant_id", "code"]]
```

### 12.2 Schedule Types

| Type | Description | Configuration |
|------|-------------|---------------|
| daily | Every day at specified time | `{"time": "09:00"}` |
| weekly | Specific days of week | `{"days": ["monday", "friday"], "time": "09:00"}` |
| monthly | Specific day of month | `{"day": 1, "time": "09:00"}` |
| quarterly | First day of quarter | `{"time": "09:00"}` |
| annual | Specific date each year | `{"month": 1, "day": 15, "time": "09:00"}` |
| cron | Custom cron expression | `{"expression": "0 9 * * 1-5"}` |

### 12.3 Assignee Configuration

#### 12.3.1 Fixed User

```python
assignee_config = {
    "type": "user",
    "user_id": 123,
}
```

#### 12.3.2 Role-Based

```python
assignee_config = {
    "type": "role",
    "role": "safety_inspector",
    "selection": "all",  # all, random, least_assigned
}
```

#### 12.3.3 Rotation

```python
assignee_config = {
    "type": "rotation",
    "users": [101, 102, 103],
    "strategy": "round_robin",  # round_robin, weighted
}
```

#### 12.3.4 Dynamic (Rule-Based)

```python
assignee_config = {
    "type": "dynamic",
    "rule": "domain.manager",  # Evaluate at runtime
    "fallback_user_id": 100,
}
```

### 12.4 Schedule Execution

```python
class FormScheduleExecutor:
    """
    Executes form schedules via Meridian temporal reflex.

    Runs as anticipation reflex to create assignments before due date.
    """

    def execute(self, schedule: FormSchedule) -> list[FormAssignment]:
        """
        Execute schedule and create assignments.

        Returns list of created assignments.
        """
        if not schedule.is_active:
            return []

        # Determine assignees
        assignees = self._resolve_assignees(schedule)

        # Calculate due date
        due_date = self._calculate_due_date(schedule)

        # Create assignments
        assignments = []
        for assignee in assignees:
            assignment = create_assignment(
                params={
                    "template_id": schedule.template_id,
                    "assigned_to_id": assignee.id,
                    "due_date": due_date,
                    "context": {
                        "schedule_id": schedule.id,
                        "schedule_code": schedule.code,
                    },
                },
                context={"user": None, "source": "scheduler"},
            )
            assignments.append(assignment)

        # Update schedule
        schedule.last_run_at = timezone.now()
        schedule.next_run_at = self._calculate_next_run(schedule)
        schedule.save()

        # Emit event
        Cortex.publish("forms.schedule.executed", {
            "schedule_id": schedule.id,
            "assignment_count": len(assignments),
            "next_run_at": schedule.next_run_at.isoformat(),
        })

        return assignments

    def _resolve_assignees(self, schedule: FormSchedule) -> list[User]:
        """Resolve assignees based on configuration."""
        config = schedule.assignee_config

        if config["type"] == "user":
            return [User.objects.get(id=config["user_id"])]

        elif config["type"] == "role":
            users = User.objects.filter(roles__name=config["role"])
            if config.get("selection") == "random":
                return [random.choice(list(users))]
            elif config.get("selection") == "least_assigned":
                return [self._get_least_assigned(users, schedule)]
            return list(users)

        elif config["type"] == "rotation":
            return [self._get_next_in_rotation(schedule)]

        elif config["type"] == "dynamic":
            return self._evaluate_dynamic_rule(config["rule"], config.get("fallback_user_id"))

        return []
```

### 12.5 Schedule Reflexes

Form scheduling integrates with the Meridian temporal scheduler:

```python
# RCONF-001 Integration
class FormScheduleReflex(TemporalReflex):
    """
    Anticipation reflex for form schedule execution.

    Runs daily to check and execute due schedules.
    """

    schedule = "0 6 * * *"  # Daily at 6 AM
    behavior = "anticipation"
    priority = "ELEVATED"

    def execute(self, context: dict) -> dict:
        """Execute all due schedules."""
        executor = FormScheduleExecutor()

        # Find schedules due for execution
        due_schedules = FormSchedule.objects.filter(
            is_active=True,
            next_run_at__lte=timezone.now(),
        )

        results = []
        for schedule in due_schedules:
            try:
                assignments = executor.execute(schedule)
                results.append({
                    "schedule_id": schedule.id,
                    "assignments_created": len(assignments),
                    "success": True,
                })
            except Exception as e:
                results.append({
                    "schedule_id": schedule.id,
                    "error": str(e),
                    "success": False,
                })

        return {"executions": results}


class FormOverdueReflex(TemporalReflex):
    """
    Decay reflex for checking overdue assignments.

    Runs hourly to mark overdue assignments and send notifications.
    """

    schedule = "0 * * * *"  # Every hour
    behavior = "decay"
    priority = "HIGH"

    def execute(self, context: dict) -> dict:
        """Check and process overdue assignments."""
        now = timezone.now()

        # Find newly overdue assignments
        overdue = FormAssignment.objects.filter(
            status__in=["assigned", "accepted", "in_progress"],
            due_date__lt=now,
        )

        count = 0
        for assignment in overdue:
            assignment.status = "overdue"
            assignment.save()

            # Emit event
            Cortex.publish("forms.assignment.overdue", {
                "assignment_id": assignment.id,
                "assigned_to_id": assignment.assigned_to_id,
                "due_date": assignment.due_date.isoformat(),
                "days_overdue": (now - assignment.due_date).days,
            })

            count += 1

        return {"overdue_count": count}
```

---

## 13. Event-Driven Architecture

### 13.1 Form Events

The Forms Generator emits Cortex events throughout the form lifecycle:

#### 13.1.1 Template Events

| Event Name                          | Trigger                           | Payload                    |
|-------------------------------------|-----------------------------------|----------------------------|
| `forms.template.created`            | New form template created         | template_id, name, type    |
| `forms.template.updated`            | Template configuration modified   | template_id, changes       |
| `forms.template.published`          | Template published for use        | template_id, published_by  |
| `forms.template.schema_upgraded`    | Schema version changed            | template_id, old_ver, new_ver |
| `forms.template.deprecated`         | Template marked deprecated        | template_id, reason        |

#### 13.1.2 Assignment Events

| Event Name                          | Trigger                           | Payload                    |
|-------------------------------------|-----------------------------------|----------------------------|
| `forms.assignment.created`          | Form assigned to user             | assignment_id, user_id, due_date |
| `forms.assignment.accepted`         | User accepted assignment          | assignment_id, accepted_at |
| `forms.assignment.started`          | User started working on form      | assignment_id, started_at  |
| `forms.assignment.completed`        | User completed assignment         | assignment_id, completed_at |
| `forms.assignment.overdue`          | Assignment past due date          | assignment_id, days_overdue |
| `forms.assignment.escalated`        | Overdue assignment escalated      | assignment_id, escalated_to |
| `forms.assignment.cancelled`        | Assignment cancelled              | assignment_id, reason      |
| `forms.assignment.reminder`         | Due date reminder sent            | assignment_id, days_until_due |

#### 13.1.3 Schedule Events

| Event Name                          | Trigger                           | Payload                    |
|-------------------------------------|-----------------------------------|----------------------------|
| `forms.schedule.created`            | New schedule created              | schedule_id, template_id   |
| `forms.schedule.updated`            | Schedule configuration changed    | schedule_id, changes       |
| `forms.schedule.executed`           | Schedule triggered assignments    | schedule_id, assignment_count |
| `forms.schedule.paused`             | Schedule paused                   | schedule_id, paused_by     |
| `forms.schedule.resumed`            | Schedule resumed                  | schedule_id, resumed_by    |
| `forms.schedule.completed`          | Schedule reached end date         | schedule_id, total_runs    |

#### 13.1.4 Schema Events

| Event Name                        | Trigger                           | Payload                    |
|-----------------------------------|-----------------------------------|----------------------------|
| `form.created`                    | New form template created         | form_id, title, author     |
| `form.updated`                    | Form template modified            | form_id, changes           |
| `form.approved`                   | Form template approved            | form_id, approved_by       |
| `forms.instance.created`          | New form instance created         | instance_id, schema, data  |
| `forms.instance.updated`          | Form instance modified            | instance_id, changes       |
| `forms.instance.submitted`        | Form submitted                    | instance_id, submitted_by  |
| `forms.instance.approved`         | Form instance approved            | instance_id, approver      |
| `forms.instance.rejected`         | Form instance rejected            | instance_id, reason        |
| `forms.instance.validation_failed`| Validation errors occurred        | instance_id, errors        |

### 9.2 Event Handlers

```python
@receiver(post_save, sender=FormInstance)
def forminstance_post_save_handler(sender, instance, created, **kwargs):
    """Handle FormInstance post-save events (SBL-001 compliance)."""
    try:
        from syn.engine import Cortex

        # Build event payload
        payload = {
            "instance_id": str(instance.id),
            "schema_id": str(instance.schema.id),
            "schema_slug": instance.schema.slug,
            "schema_name": instance.schema.name,
            "status": instance.status,
            "is_valid": instance.is_valid,
            "submitted_by": instance.submitted_by.username if instance.submitted_by else None,
            "data": instance.data,
        }

        # Emit created/updated event
        event_name = "forms.instance.created" if created else "forms.instance.updated"
        Cortex.publish(event_name, payload)

        # Emit status-specific events
        if instance.status == "approved":
            Cortex.publish("forms.instance.approved", payload)
        elif instance.status == "rejected":
            Cortex.publish("forms.instance.rejected", payload)

    except Exception as e:
        logger.error(f"Error emitting form instance events: {e}")
```

### 9.3 Reflex Integration

Forms can trigger ReflexLLM automation on submission:

```python
class FormSchemaVersion(models.Model):
    # Reflex Integration
    trigger_reflex: bool  # Enable LLM automation
    reflex_llm_schema: ForeignKey  # ReflexLLMSchema reference

    def trigger_reflex_on_submit(self, form_instance):
        """Trigger ReflexLLM processing on form submission."""
        if not self.trigger_reflex or not self.reflex_llm_schema:
            return

        Cortex.publish(
            name=f"reflex.forms.{self.slug}.trigger",
            context={
                "form_instance_id": form_instance.id,
                "reflex_llm_schema_id": self.reflex_llm_schema.id,
                "form_data": form_instance.data,
            },
        )
```

---

## 14. Security Integration

### 14.1 Access Control

Form access is controlled through the SEC-001/SEC-002 security framework:

#### 14.1.1 Permission Model

| Permission                 | Description                          | Scope              |
|----------------------------|--------------------------------------|--------------------|
| `forms.schema.create`      | Create new form schemas              | Domain/Global      |
| `forms.schema.edit`        | Modify form schemas                  | Domain/Schema      |
| `forms.schema.delete`      | Delete form schemas                  | Domain/Schema      |
| `forms.schema.publish`     | Publish/unpublish schemas            | Domain/Schema      |
| `forms.instance.submit`    | Submit form instances                | Domain/Schema      |
| `forms.instance.view`      | View form submissions                | Domain/Schema/Own  |
| `forms.instance.approve`   | Approve/reject submissions           | Domain/Schema      |
| `forms.instance.export`    | Export form data                     | Domain/Schema      |

#### 14.1.2 Permission Checks

```python
class FormSecurityMixin:
    """Security mixin for form operations."""

    def check_permission(self, user, permission: str, obj=None) -> bool:
        """Check if user has permission for form operation."""
        from syn.forms.security import FormPermissionChecker

        checker = FormPermissionChecker(user)

        if permission == "forms.schema.create":
            return checker.can_create_schema(self.domain)
        elif permission == "forms.schema.edit":
            return checker.can_edit_schema(obj)
        elif permission == "forms.instance.submit":
            return checker.can_submit_form(obj)
        elif permission == "forms.instance.approve":
            return checker.can_approve_form(obj)

        return False
```

### 14.2 Data Protection

#### 14.2.1 Field-Level Encryption

Sensitive fields can be encrypted at rest:

```python
schema = {
    "properties": {
        "ssn": {
            "type": "string",
            "title": "Social Security Number",
            "x-synara-encrypted": True,
            "x-synara-mask": "XXX-XX-{last4}",
        },
        "credit_card": {
            "type": "string",
            "x-synara-encrypted": True,
            "x-synara-pci-dss": True,
        },
    }
}
```

#### 14.2.2 Data Masking

```python
class DataMasker:
    """Mask sensitive data for display."""

    MASK_PATTERNS = {
        "ssn": lambda v: f"XXX-XX-{v[-4:]}" if len(v) >= 4 else "***",
        "credit_card": lambda v: f"****-****-****-{v[-4:]}" if len(v) >= 4 else "****",
        "phone": lambda v: f"(***) ***-{v[-4:]}" if len(v) >= 4 else "***",
        "email": lambda v: f"{v[0]}***@{v.split('@')[-1]}" if "@" in v else "***",
    }

    @classmethod
    def mask(cls, value: str, mask_type: str) -> str:
        """Apply mask to sensitive value."""
        masker = cls.MASK_PATTERNS.get(mask_type)
        return masker(value) if masker else "***"
```

### 14.3 Audit Logging

All form operations are logged for compliance:

```python
class FormAuditLog:
    """Audit log for form operations."""

    @staticmethod
    def log_action(
        action: str,
        user,
        form_schema=None,
        form_instance=None,
        details: dict = None,
    ):
        """Log form-related action."""
        from syn.synara.models import ChangeControlLog

        ChangeControlLog.objects.create(
            change_type=f"forms.{action}",
            entity_type="FormInstance" if form_instance else "FormSchemaVersion",
            entity_id=str(form_instance.id if form_instance else form_schema.id),
            change_description=f"Form {action}",
            requestor=user.username if user else "system",
            metadata={
                "action": action,
                "schema_slug": form_schema.slug if form_schema else None,
                "instance_id": form_instance.id if form_instance else None,
                **(details or {}),
            },
        )
```

### 14.4 Multi-Tenancy

Forms support multi-tenant isolation:

```python
class FormInstance(models.Model):
    # Multi-tenancy support
    tenant: ForeignKey  # Tenant isolation
    domain: ForeignKey  # OrgDomain for organization-level access

    class Meta:
        # Queries automatically filtered by tenant
        pass


class TenantAwareQuerySet(models.QuerySet):
    """QuerySet that filters by current tenant."""

    def for_tenant(self, tenant):
        return self.filter(tenant=tenant)

    def for_domain(self, domain):
        return self.filter(domain=domain)
```

---

## 15. Plugin Architecture

### 15.1 Plugin Types

The Forms Generator supports four plugin categories:

| Plugin Type  | Purpose                              | Interface              |
|--------------|--------------------------------------|------------------------|
| Validator    | Custom validation logic              | `ValidatorPlugin`      |
| Exporter     | Export form data to formats          | `ExporterPlugin`       |
| Notifier     | Send notifications on events         | `NotifierPlugin`       |
| Renderer     | Render forms to HTML/templates       | `RendererPlugin`       |

### 15.2 Plugin Registry

```python
class PluginRegistry:
    """Central registry for form plugins."""

    def __init__(self):
        self._validators = {}
        self._exporters = {}
        self._notifiers = {}
        self._renderers = {}

    def register_validator(self, name: str, plugin: Type[ValidatorPlugin]):
        self._validators[name] = plugin

    def register_exporter(self, name: str, plugin: Type[ExporterPlugin]):
        self._exporters[name] = plugin

    def register_notifier(self, name: str, plugin: Type[NotifierPlugin]):
        self._notifiers[name] = plugin

    def register_renderer(self, name: str, plugin: Type[RendererPlugin]):
        self._renderers[name] = plugin

    def list_plugins(self) -> dict[str, list[str]]:
        return {
            "validators": list(self._validators.keys()),
            "exporters": list(self._exporters.keys()),
            "notifiers": list(self._notifiers.keys()),
            "renderers": list(self._renderers.keys()),
        }
```

### 15.3 Built-in Plugins

| Plugin               | Type      | Description                          |
|----------------------|-----------|--------------------------------------|
| EmailNotifierPlugin  | Notifier  | Send email notifications             |
| SlackNotifierPlugin  | Notifier  | Send Slack notifications             |
| ExcelExporterPlugin  | Exporter  | Export to Excel (.xlsx)              |
| JSONExporterPlugin   | Exporter  | Export to JSON                       |
| HTMLRendererPlugin   | Renderer  | Render form to HTML                  |

### 15.4 Plugin Discovery

```python
def autodiscover_plugins():
    """Auto-discover plugins from installed apps."""
    from django.apps import apps

    for app_config in apps.get_app_configs():
        try:
            plugin_module = import_module(f"{app_config.name}.forms.plugins")

            for attr_name in dir(plugin_module):
                attr = getattr(plugin_module, attr_name)
                if isinstance(attr, type):
                    if issubclass(attr, ValidatorPlugin):
                        registry.register_validator(attr.__name__, attr)
                    elif issubclass(attr, ExporterPlugin):
                        registry.register_exporter(attr.__name__, attr)
                    # ... etc.
        except ImportError:
            continue
```

---

## 16. Forms API

### 16.1 API Endpoints

| Endpoint                                    | Method | Description                  |
|---------------------------------------------|--------|------------------------------|
| `/api/forms/schemas/`                       | GET    | List form schemas            |
| `/api/forms/schemas/`                       | POST   | Create form schema           |
| `/api/forms/schemas/{slug}/`                | GET    | Get schema details           |
| `/api/forms/schemas/{slug}/versions/`       | GET    | List schema versions         |
| `/api/forms/schemas/{slug}/submit/`         | POST   | Submit form instance         |
| `/api/forms/instances/`                     | GET    | List form instances          |
| `/api/forms/instances/{id}/`                | GET    | Get instance details         |
| `/api/forms/instances/{id}/approve/`        | POST   | Approve instance             |
| `/api/forms/instances/{id}/reject/`         | POST   | Reject instance              |
| `/api/forms/instances/{id}/export/{format}/`| GET    | Export instance              |
| `/api/forms/drafts/`                        | GET    | List user's drafts           |
| `/api/forms/drafts/{key}/`                  | PUT    | Save/update draft            |

### 16.2 API Serializers

```python
class FormSchemaSerializer(BaseModel):
    """Schema for form schema response."""

    id: int
    name: str
    slug: str
    version: int
    description: Optional[str]
    schema: dict
    is_published: bool
    created_at: datetime


class FormInstanceSerializer(BaseModel):
    """Schema for form instance response."""

    id: int
    schema_id: int
    schema_name: str
    data: dict
    status: str
    is_valid: bool
    validation_errors: list[str]
    submitted_by: Optional[str]
    submitted_at: datetime


class FormSubmitRequest(BaseModel):
    """Schema for form submission request."""

    data: dict
    draft_key: Optional[str] = None
```

---

## 17. Anti-Patterns

### 17.1 Schema Design Anti-Patterns

| Anti-Pattern                      | Problem                                | Solution                           |
|-----------------------------------|----------------------------------------|------------------------------------|
| Deeply nested objects             | Complex validation, hard to index      | Flatten structure, use repeaters   |
| Hardcoded enums in code           | Schema/code coupling                   | Use enum registry or database      |
| Missing field types               | Client-side rendering issues           | Always specify `type` property     |
| Validation in UI only             | Data integrity risks                   | Server-side validation required    |
| Storing PII unencrypted           | Security/compliance violation          | Use `x-synara-encrypted: true`     |

### 17.2 Implementation Anti-Patterns

| Anti-Pattern                      | Problem                                | Solution                           |
|-----------------------------------|----------------------------------------|------------------------------------|
| Business logic in save()          | SBL-001 violation                      | Use primitives/event handlers      |
| Direct model queries              | Bypasses tenant isolation              | Use manager methods                |
| Synchronous external calls        | Slow form submission                   | Use async/event-driven patterns    |
| Missing audit logging             | Compliance gap                         | Log all CRUD operations            |
| Skipping validation               | Data integrity issues                  | Always validate before save        |

### 17.3 Performance Anti-Patterns

| Anti-Pattern                      | Problem                                | Solution                           |
|-----------------------------------|----------------------------------------|------------------------------------|
| Large schemas in memory           | Memory bloat                           | Lazy loading, pagination           |
| Unbounded option lists            | Slow rendering                         | Async loading, virtualization      |
| N+1 queries on instances          | Database performance                   | Use select_related/prefetch        |
| No field indexing                 | Slow searches                          | Index frequently queried fields    |

---

## 18. Acceptance Criteria

### 18.1 Schema Management

| ID       | Criterion                                              | Test Method         |
|----------|--------------------------------------------------------|---------------------|
| FORM-AC1 | Form schemas can be created with valid JSON Schema     | Unit test           |
| FORM-AC2 | Schema versions increment correctly                     | Integration test    |
| FORM-AC3 | Published schemas are visible to authorized users      | E2E test            |
| FORM-AC4 | Schema deletion is blocked when instances exist        | Unit test           |

### 18.2 Field Types

| ID       | Criterion                                              | Test Method         |
|----------|--------------------------------------------------------|---------------------|
| FORM-AC5 | All 18 field types render correctly                    | Component test      |
| FORM-AC6 | User-defined enums display custom options              | Integration test    |
| FORM-AC7 | Composite fields (address, repeater) work correctly    | E2E test            |
| FORM-AC8 | File uploads validate type and size                    | Unit test           |

### 18.3 Validation

| ID        | Criterion                                              | Test Method         |
|-----------|--------------------------------------------------------|---------------------|
| FORM-AC9  | JSON Schema validation catches type errors             | Unit test           |
| FORM-AC10 | Conditional logic hides/shows fields correctly         | Component test      |
| FORM-AC11 | Cross-field validation rules are enforced              | Integration test    |
| FORM-AC12 | Custom validators are invoked on submission            | Unit test           |

### 18.4 Lifecycle

| ID        | Criterion                                              | Test Method         |
|-----------|--------------------------------------------------------|---------------------|
| FORM-AC13 | Drafts are saved and restored correctly                | E2E test            |
| FORM-AC14 | Submitted forms trigger validation                     | Integration test    |
| FORM-AC15 | Approved forms create Binder documents                 | Integration test    |
| FORM-AC16 | Rejected forms can be revised and resubmitted          | E2E test            |

### 18.5 Events

| ID        | Criterion                                              | Test Method         |
|-----------|--------------------------------------------------------|---------------------|
| FORM-AC17 | Form events are emitted to Cortex                      | Integration test    |
| FORM-AC18 | Event payloads contain required fields                 | Unit test           |
| FORM-AC19 | Reflex triggers fire on form submission                | Integration test    |

### 18.6 Security

| ID        | Criterion                                              | Test Method         |
|-----------|--------------------------------------------------------|---------------------|
| FORM-AC20 | Permission checks block unauthorized access            | Unit test           |
| FORM-AC21 | Encrypted fields are stored encrypted                  | Integration test    |
| FORM-AC22 | Audit logs capture all form operations                 | Integration test    |
| FORM-AC23 | Multi-tenant isolation prevents cross-tenant access    | Security test       |

---

## 19. Compliance Mapping

### 19.1 ISO 27001 Mapping

| Control      | Requirement                              | FORM-001 Implementation            |
|--------------|------------------------------------------|------------------------------------|
| A.6.1.2      | Segregation of duties                    | Role-based form permissions        |
| A.9.2.3      | Management of privileged access          | Schema publish permissions         |
| A.12.4.1     | Event logging                            | Cortex event emission              |
| A.12.4.3     | Administrator and operator logs          | ChangeControlLog integration       |

### 19.2 SOC 2 Mapping

| Criterion    | Requirement                              | FORM-001 Implementation            |
|--------------|------------------------------------------|------------------------------------|
| CC6.1        | Logical access security                  | Permission model (S10.1)           |
| CC6.7        | Information and asset management         | Schema versioning (S3.4)           |
| CC7.2        | System monitoring                        | Event-driven architecture (S9)     |
| CC8.1        | Change management                        | Version control, audit logging     |

### 19.3 21 CFR Part 11 Mapping

| Requirement  | Description                              | FORM-001 Implementation            |
|--------------|------------------------------------------|------------------------------------|
| §11.10(a)    | Validation                               | JSON Schema validation (S6.2)      |
| §11.10(e)    | Audit trails                             | ChangeControlLog, events           |
| §11.50       | Signature manifestations                 | Digital signature field (S4.2.5)   |
| §11.70       | Signature/record linking                 | Binder integration (S8.4)          |

---

## 20. Revision History

| Version | Date       | Author                      | Changes                        |
|---------|------------|-----------------------------|--------------------------------|
| 1.0.0   | 2025-11-28 | Synara Standards Committee  | Initial release                |
| 2.0.0   | 2025-11-29 | Claude (Systems Architect)  | Add form types, templates, assignments, scheduling |

