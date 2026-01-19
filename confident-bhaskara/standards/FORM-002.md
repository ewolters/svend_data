# FORM-002: Forms Generator Implementation Standard

| Metadata          | Value                                          |
|-------------------|------------------------------------------------|
| Standard ID       | FORM-002                                       |
| Title             | Forms Generator Implementation Standard        |
| Version           | 1.0.0                                          |
| Status            | Active                                         |
| Classification    | Code-Generating                                |
| Author            | Synara Standards Committee                     |
| Effective Date    | 2025-11-28                                     |
| Review Cycle      | Annual                                         |

---

## Table of Contents

1. [Scope](#1-scope)
2. [Normative References](#2-normative-references)
3. [Django Models](#3-django-models)
4. [Event Handlers](#4-event-handlers)
5. [Primitives](#5-primitives)
6. [Temporal Reflexes](#6-temporal-reflexes)
7. [Pydantic Serializers](#7-pydantic-serializers)
8. [API Views](#8-api-views)
9. [URL Configuration](#9-url-configuration)
10. [Database Migrations](#10-database-migrations)
11. [Acceptance Criteria](#11-acceptance-criteria)
12. [Compliance Mapping](#12-compliance-mapping)
13. [Revision History](#13-revision-history)

---

## 1. Scope

### 1.1 Purpose

This standard provides implementation patterns for the Forms Generator system defined in FORM-001. It specifies:

- Django model implementations for form schemas, instances, and fields
- Event handlers for form lifecycle events (EVT-002 compliant)
- Primitives for form validation, submission, and approval workflows
- Temporal reflexes for automated form processing
- Pydantic serializers for API input/output (SER-001 compliant)
- REST API views and URL routing (API-002 compliant)
- Database migration patterns (MIG-001 compliant)

### 1.2 Relationship to FORM-001

| FORM-001 Section       | FORM-002 Implementation                    |
|------------------------|--------------------------------------------|
| S3 Form Architecture   | S3 Django Models                           |
| S6 Validation Framework| S5 Validation Primitives                   |
| S8 Form Lifecycle      | S4 Event Handlers, S6 Reflexes             |
| S9 Event Architecture  | S4 Event Handlers                          |
| S11 Plugin Architecture| S5 Plugin Primitives                       |
| S12 Forms API          | S7-S9 Serializers, Views, URLs             |

---

## 2. Normative References

### 2.1 Internal Standards

| Standard   | Title                                    | Relevance                      |
|------------|------------------------------------------|--------------------------------|
| FORM-001   | User-Defined Forms Generator Standard    | Conceptual framework           |
| MCONF-001  | Model Configuration Standard             | Centralized model definitions  |
| ECONF-001  | Event Configuration Standard             | Centralized event definitions  |
| PCONF-001  | Primitives Configuration Standard        | Centralized primitive definitions |
| RCONF-001  | Reflexes Configuration Standard          | Centralized reflex definitions |
| SCONF-001  | Schema Configuration Standard            | Starter schema definitions     |
| MOD-001    | Django Model Standard                    | Model implementation           |
| DAT-001    | Field Naming and Typing Standard         | Field conventions              |
| DAT-002    | Timestamped Model Standard               | created_at, updated_at         |
| EVT-002    | Event Implementation Standard            | Event handler patterns         |
| PRM-001    | Primitives Standard                      | Primitive function patterns    |
| REF-002    | Reflex Implementation Standard           | Temporal reflex patterns       |
| SER-001    | Pydantic Serializer Standard             | API serialization              |
| API-002    | API Implementation Standard              | REST endpoint patterns         |
| VAL-001    | Validation Standard                      | Input validation               |
| MIG-001    | Migration Standard                       | Database migrations            |

---

## Section 3: Django Models

> **Note:** Model definitions are now consolidated in **MCONF-001: Model Configuration Standard**.
> This section provides implementation guidance for using the centralized model definitions.

### 3.1 Model Reference

Forms module models are defined in MCONF-001 Section 6:

| Model | MCONF-001 Reference | Table | Purpose |
|-------|---------------------|-------|---------|
| FormSchemaVersion | MCONF-001 §6.1 | forms_formschemaversion | Versioned form schema definitions |
| FormInstance | MCONF-001 §6.2 | forms_forminstance | Submitted form instances |
| FormDraft | MCONF-001 §6.3 | forms_formdraft | Autosaved draft data |
| FormChoice | MCONF-001 §6.4 | forms_formchoice | User-defined enumerations |
| FormField | MCONF-001 §6.5 | forms_formfield | Reusable field library |

### 3.2 SCG Model Generation

SCG compiles forms models from `standards/models/forms/`:

```yaml
# SCG compilation source
standards/models/forms/
├── schema_version.yaml    # FormSchemaVersion spec
├── instance.yaml          # FormInstance spec
├── draft.yaml             # FormDraft spec
├── choice.yaml            # FormChoice spec
└── field.yaml             # FormField spec
```

**Generate models:**
```bash
python manage.py scg compile --module forms --output syn/forms/models/
```

### 3.3 Field Types Enumeration

```python
# syn/forms/schema_forms.py

class FieldTypes(models.TextChoices):
    """Field types for schema-driven forms (FORM-001 S4)."""

    TEXT = "text", "Text Input"
    TEXTAREA = "textarea", "Multi-line Text"
    NUMBER = "number", "Number"
    EMAIL = "email", "Email"
    PHONE = "phone", "Phone Number"
    DATE = "date", "Date"
    DATETIME = "datetime", "Date & Time"
    SELECT = "select", "Single Select"
    MULTISELECT = "multiselect", "Multi-Select"
    CHECKBOX = "checkbox", "Checkbox"
    RADIO = "radio", "Radio Group"
    FILE = "file", "File Upload"
    SIGNATURE = "signature", "Digital Signature"
    RATING = "rating", "Rating"
    SCORE = "score", "Score"
    RELATION = "relation", "Model Relation"
    RICH_TEXT = "rich_text", "Rich Text"
```

### 3.4 Model Usage Patterns

**Creating a form schema:**
```python
from syn.forms.models import FormSchemaVersion

schema = FormSchemaVersion.objects.create(
    name="Corrective Action Form",
    slug="capa-form",
    schema={
        "type": "object",
        "properties": {
            "issue_description": {"type": "string", "minLength": 10},
            "severity": {"type": "string", "enum": ["low", "medium", "high"]},
        },
        "required": ["issue_description", "severity"],
    },
    is_published=True,
)
```

**Submitting a form instance:**
```python
from syn.forms.models import FormInstance

instance = FormInstance.objects.create(
    schema=schema,
    data={"issue_description": "...", "severity": "high"},
    submitted_by=request.user,
    status="submitted",
)
```

---

## Section 4: Event Handlers

> **Note:** Event definitions are now consolidated in **ECONF-001: Event Configuration Standard**.
> This section provides implementation guidance for using the centralized event definitions.

### 4.1 Event Reference

Forms module events are defined in ECONF-001 Section 6:

| Event | ECONF-001 Reference | Priority | Audit |
|-------|---------------------|----------|-------|
| forms.schema.created | ECONF-001 §6.1 | NORMAL | Yes |
| forms.schema.updated | ECONF-001 §6.1 | NORMAL | Yes |
| forms.schema.published | ECONF-001 §6.1 | HIGH | Yes |
| forms.schema.unpublished | ECONF-001 §6.1 | HIGH | Yes |
| forms.schema.deleted | ECONF-001 §6.1 | HIGH | Yes |
| forms.instance.created | ECONF-001 §6.2 | NORMAL | Yes |
| forms.instance.updated | ECONF-001 §6.2 | NORMAL | Yes |
| forms.instance.submitted | ECONF-001 §6.2 | HIGH | Yes |
| forms.instance.approved | ECONF-001 §6.2 | HIGH | Yes |
| forms.instance.rejected | ECONF-001 §6.2 | HIGH | Yes |
| forms.instance.validation_failed | ECONF-001 §6.2 | NORMAL | Yes |
| forms.draft.saved | ECONF-001 §6.3 | LOW | No |
| forms.draft.converted | ECONF-001 §6.3 | NORMAL | Yes |
| forms.draft.deleted | ECONF-001 §6.3 | LOW | No |
| forms.reflex.triggered | ECONF-001 §6.4 | NORMAL | Yes |
| forms.reflex.completed | ECONF-001 §6.4 | NORMAL | Yes |

### 4.2 Form Event Names

```python
# syn/forms/events.py

from enum import Enum


class FormEventName(str, Enum):
    """Form event names (ECONF-001 §6)."""

    # Schema Events
    SCHEMA_CREATED = "forms.schema.created"
    SCHEMA_UPDATED = "forms.schema.updated"
    SCHEMA_PUBLISHED = "forms.schema.published"
    SCHEMA_UNPUBLISHED = "forms.schema.unpublished"
    SCHEMA_DELETED = "forms.schema.deleted"

    # Instance Events
    INSTANCE_CREATED = "forms.instance.created"
    INSTANCE_UPDATED = "forms.instance.updated"
    INSTANCE_SUBMITTED = "forms.instance.submitted"
    INSTANCE_APPROVED = "forms.instance.approved"
    INSTANCE_REJECTED = "forms.instance.rejected"
    INSTANCE_VALIDATION_FAILED = "forms.instance.validation_failed"

    # Draft Events
    DRAFT_SAVED = "forms.draft.saved"
    DRAFT_CONVERTED = "forms.draft.converted"
    DRAFT_DELETED = "forms.draft.deleted"

    # Reflex Events
    REFLEX_TRIGGERED = "forms.reflex.triggered"
    REFLEX_COMPLETED = "forms.reflex.completed"
```

### 4.3 Event Payloads

> **Note:** Event payload definitions are consolidated in **ECONF-001: Event Configuration Standard**. See ECONF-001 §8 for Forms event payload specifications.

Forms event payloads are generated by SCG from ECONF-001:

```bash
# Generate Forms event payloads from ECONF-001
scg compile --module forms --source ECONF-001 --section 8 --output payloads

# Output: syn/forms/events/payloads.py
```

**Generated Payload Classes:**

| Payload Class | ECONF-001 Reference | Key Fields |
|---------------|---------------------|------------|
| FormSchemaEventPayload | ECONF-001 §8.1 | schema_id, schema_slug, version, changes |
| FormInstanceEventPayload | ECONF-001 §8.2 | instance_id, schema_id, status, is_valid, data |
| FormDraftEventPayload | ECONF-001 §8.3 | draft_id, schema_id, draft_key |

> **Implementation Note:** Full payload field definitions including optional fields, default values, and type annotations are maintained in ECONF-001 §8. Do not duplicate definitions here to prevent drift.

### 4.4 Event Publisher

```python
import logging
from typing import Union

logger = logging.getLogger(__name__)

PayloadType = Union[FormSchemaEventPayload, FormInstanceEventPayload, FormDraftEventPayload]


class FormEventPublisher:
    """
    Publisher for form events via Cortex bus.

    Implements EVT-002 event publishing patterns.
    """

    def publish(self, payload: PayloadType) -> str:
        """
        Publish form event to Cortex.

        Args:
            payload: Event payload dataclass

        Returns:
            Event trace ID
        """
        from syn.synara.models import EventTrace

        trace = EventTrace.objects.create(
            name=payload.event_name.value,
            event_type="forms",
            payload=self._payload_to_dict(payload),
            correlation_id=payload.correlation_id,
        )

        logger.info(
            f"[FORMS EVENT] Published {payload.event_name.value}: "
            f"trace_id={trace.id}"
        )

        return str(trace.id)

    def _payload_to_dict(self, payload: PayloadType) -> dict:
        """Convert dataclass to dict for storage."""
        from dataclasses import asdict

        data = asdict(payload)
        data["event_name"] = payload.event_name.value
        data["timestamp"] = payload.timestamp.isoformat()
        return data


# Singleton instance
form_event_publisher = FormEventPublisher()
```

### 4.4 Signal Handlers

```python
# syn/forms/signals.py

import logging
from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver

from .events import (
    FormEventName,
    FormInstanceEventPayload,
    FormSchemaEventPayload,
    form_event_publisher,
)
from .schema_forms import FormInstance, FormSchemaVersion

logger = logging.getLogger(__name__)


@receiver(post_save, sender=FormSchemaVersion)
def handle_schema_save(sender, instance, created, **kwargs):
    """Emit events for schema create/update."""
    event_name = (
        FormEventName.SCHEMA_CREATED if created
        else FormEventName.SCHEMA_UPDATED
    )

    payload = FormSchemaEventPayload(
        event_name=event_name,
        schema_id=instance.id,
        schema_slug=instance.slug,
        schema_name=instance.name,
        version=instance.version,
        actor_id=instance.created_by_id,
        actor_username=instance.created_by.username if instance.created_by else None,
        domain_id=instance.domain_id,
    )

    form_event_publisher.publish(payload)


@receiver(post_save, sender=FormInstance)
def handle_instance_save(sender, instance, created, **kwargs):
    """Emit events for instance create/update/status changes."""
    # Determine event type
    if created:
        event_name = FormEventName.INSTANCE_CREATED
    elif instance.status == "submitted":
        event_name = FormEventName.INSTANCE_SUBMITTED
    elif instance.status == "approved":
        event_name = FormEventName.INSTANCE_APPROVED
    elif instance.status == "rejected":
        event_name = FormEventName.INSTANCE_REJECTED
    else:
        event_name = FormEventName.INSTANCE_UPDATED

    payload = FormInstanceEventPayload(
        event_name=event_name,
        instance_id=instance.id,
        schema_id=instance.schema_id,
        schema_slug=instance.schema.slug,
        schema_name=instance.schema.name,
        status=instance.status,
        is_valid=instance.is_valid,
        data=instance.data,
        submitted_by_id=instance.submitted_by_id,
        submitted_by_username=(
            instance.submitted_by.username if instance.submitted_by else None
        ),
        domain_id=instance.domain_id,
        tenant_id=instance.tenant_id,
        validation_errors=instance.validation_errors,
    )

    form_event_publisher.publish(payload)

    # Emit validation failed event if applicable
    if not instance.is_valid and instance.validation_errors:
        validation_payload = FormInstanceEventPayload(
            event_name=FormEventName.INSTANCE_VALIDATION_FAILED,
            instance_id=instance.id,
            schema_id=instance.schema_id,
            schema_slug=instance.schema.slug,
            schema_name=instance.schema.name,
            status=instance.status,
            is_valid=False,
            data=instance.data,
            validation_errors=instance.validation_errors,
        )
        form_event_publisher.publish(validation_payload)
```

---

## 5. Primitives

### 5.1 Validation Primitives

```python
# syn/forms/primitives/validation.py

from typing import Any, Dict
from django.core.exceptions import ValidationError


def validate_form_data(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Validate form data against schema (PRM-001 Layer 7).

    Implements FORM-001 S6 Validation Framework.

    Args:
        params: {
            schema_id: int - FormSchemaVersion ID
            data: dict - Form data to validate
        }
        context: Event context with correlation_id

    Returns:
        {
            is_valid: bool,
            errors: list[str],
            schema_id: str,
            schema_slug: str,
            schema_version: int,
            field_states: dict - Conditional logic evaluation
        }
    """
    from syn.forms.schema_forms import FormSchemaVersion

    schema_id = params.get("schema_id")
    data = params.get("data", {})

    if not schema_id:
        raise ValidationError("schema_id parameter is required")

    try:
        schema = FormSchemaVersion.objects.get(id=schema_id)
    except FormSchemaVersion.DoesNotExist:
        raise ValidationError(f"FormSchemaVersion {schema_id} not found")

    # JSON Schema validation
    is_valid, errors = schema.validate_data(data)

    # Conditional logic evaluation
    field_states = schema.evaluate_conditional_rules(data)

    return {
        "is_valid": is_valid,
        "errors": errors,
        "schema_id": str(schema.id),
        "schema_slug": schema.slug,
        "schema_version": schema.version,
        "field_states": field_states,
        "correlation_id": context.get("correlation_id"),
    }


def validate_choice_selection(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Validate user selection against allowed choices.

    Implements FORM-001 S5.4 Choice Validation.

    Args:
        params: {
            value: str | list - Selected value(s)
            options: list[dict] - Allowed options
            min_selections: int (optional)
            max_selections: int (optional)
            multiple: bool - Multi-select mode
        }
        context: Event context

    Returns:
        {is_valid: bool, errors: list[str]}
    """
    value = params.get("value")
    options = params.get("options", [])
    multiple = params.get("multiple", False)
    min_selections = params.get("min_selections")
    max_selections = params.get("max_selections")

    valid_values = {opt["value"] for opt in options}
    errors = []

    if multiple:
        values = value if isinstance(value, list) else [value]
        invalid = set(values) - valid_values
        if invalid:
            errors.append(f"Invalid choices: {invalid}")
        if min_selections and len(values) < min_selections:
            errors.append(f"Select at least {min_selections} options")
        if max_selections and len(values) > max_selections:
            errors.append(f"Select at most {max_selections} options")
    else:
        if value not in valid_values:
            errors.append(f"Invalid choice: {value}")

    return {"is_valid": len(errors) == 0, "errors": errors}
```

### 5.2 Submission Primitives

```python
# syn/forms/primitives/submission.py

from typing import Any, Dict
from django.db import transaction


def submit_form_instance(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Submit a form instance with validation.

    Implements FORM-001 S8 Form Lifecycle.

    Args:
        params: {
            schema_id: int - FormSchemaVersion ID
            data: dict - Form data
            user_id: int (optional) - Submitting user
            draft_key: str (optional) - Convert from draft
        }
        context: Event context

    Returns:
        {
            instance_id: int,
            status: str,
            is_valid: bool,
            validation_errors: list[str],
            binder_document_id: str (if approved)
        }
    """
    from syn.forms.schema_forms import FormDraft, FormInstance, FormSchemaVersion
    from django.contrib.auth import get_user_model

    User = get_user_model()

    schema_id = params.get("schema_id")
    data = params.get("data", {})
    user_id = params.get("user_id")
    draft_key = params.get("draft_key")

    # Get schema
    schema = FormSchemaVersion.objects.get(id=schema_id)

    # Get user if provided
    user = User.objects.get(id=user_id) if user_id else None

    # Validate data
    is_valid, errors = schema.validate_data(data)

    with transaction.atomic():
        # Create instance
        instance = FormInstance.objects.create(
            schema=schema,
            data=data,
            status="submitted",
            is_valid=is_valid,
            validation_errors=errors,
            submitted_by=user,
            domain=schema.domain,
        )

        # Delete draft if converting
        if draft_key and user:
            FormDraft.objects.filter(
                schema=schema,
                created_by=user,
                draft_key=draft_key,
            ).delete()

    return {
        "instance_id": instance.id,
        "status": instance.status,
        "is_valid": is_valid,
        "validation_errors": errors,
        "correlation_id": context.get("correlation_id"),
    }


def save_form_draft(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Save form draft for autosave.

    Implements FORM-001 S8.3 Draft Management.

    Args:
        params: {
            schema_id: int
            data: dict
            user_id: int
            draft_key: str
        }
        context: Event context

    Returns:
        {draft_id: int, updated: bool}
    """
    from syn.forms.schema_forms import FormDraft, FormSchemaVersion
    from django.contrib.auth import get_user_model

    User = get_user_model()

    schema = FormSchemaVersion.objects.get(id=params["schema_id"])
    user = User.objects.get(id=params["user_id"])

    draft, created = FormDraft.objects.update_or_create(
        schema=schema,
        created_by=user,
        draft_key=params["draft_key"],
        defaults={"data": params.get("data", {})},
    )

    return {
        "draft_id": draft.id,
        "updated": not created,
        "correlation_id": context.get("correlation_id"),
    }
```

### 5.3 Approval Primitives

```python
# syn/forms/primitives/approval.py

import hashlib
from typing import Any, Dict
from django.db import transaction


def approve_form_instance(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Approve form instance and create Binder document.

    Implements FORM-001 S8.4 Approval Workflow.

    Args:
        params: {
            instance_id: int
            approver_id: int (optional)
            comments: str (optional)
        }
        context: Event context

    Returns:
        {
            instance_id: int,
            status: str,
            binder_document_id: str,
            signature_id: int
        }
    """
    from syn.forms.schema_forms import FormInstance
    from syn.synara.models import BinderDocument, BinderSignature
    from django.contrib.auth import get_user_model

    User = get_user_model()

    instance = FormInstance.objects.select_related("schema").get(
        id=params["instance_id"]
    )

    if not instance.is_valid:
        raise ValueError("Cannot approve invalid form instance")

    approver = None
    if params.get("approver_id"):
        approver = User.objects.get(id=params["approver_id"])

    with transaction.atomic():
        # Generate PDF content
        pdf_content = instance.export_as_pdf()

        # Create Binder document
        doc_id = f"FORM-{instance.schema.slug}-{instance.id}"
        binder_doc = BinderDocument.objects.create(
            document_id=doc_id,
            title=f"{instance.schema.name} - Instance #{instance.id}",
            document_type="record",
            version="1.0",
            content=f"Form Submission: {instance.schema.name}",
            content_hash=hashlib.sha256(pdf_content).hexdigest(),
            status="approved",
            author=instance.submitted_by.username if instance.submitted_by else "system",
            owner=approver.username if approver else "system",
            change_reason=params.get("comments", "Form approved"),
            tags=[instance.schema.slug, "form-submission", "approved"],
            metadata={
                "form_instance_id": instance.id,
                "form_schema_id": instance.schema.id,
            },
        )

        # Create signature
        signature = None
        signer = approver or instance.submitted_by
        if signer:
            signature = BinderSignature.objects.create(
                document=binder_doc,
                signer_username=signer.username,
                signature_meaning="approved",
                signature_data=hashlib.sha256(
                    f"{signer.username}{doc_id}".encode()
                ).hexdigest(),
            )

        # Update instance
        instance.status = "approved"
        instance.binder_document = binder_doc
        instance.save()

    return {
        "instance_id": instance.id,
        "status": "approved",
        "binder_document_id": doc_id,
        "signature_id": signature.id if signature else None,
        "correlation_id": context.get("correlation_id"),
    }


def reject_form_instance(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Reject form instance with reason.

    Args:
        params: {
            instance_id: int
            reviewer_id: int (optional)
            reason: str
        }
        context: Event context

    Returns:
        {instance_id: int, status: str, reason: str}
    """
    from syn.forms.schema_forms import FormInstance
    from syn.synara.models import ChangeControlLog

    instance = FormInstance.objects.get(id=params["instance_id"])
    reason = params.get("reason", "Form rejected")

    with transaction.atomic():
        instance.status = "rejected"
        instance.save()

        # Log rejection
        ChangeControlLog.objects.create(
            change_type="form_rejected",
            entity_type="FormInstance",
            entity_id=str(instance.id),
            entity_name=f"{instance.schema.name} #{instance.id}",
            change_description=f"Form rejected: {reason}",
            change_reason=reason,
            requestor=str(params.get("reviewer_id", "system")),
            metadata={"rejection_reason": reason},
        )

    return {
        "instance_id": instance.id,
        "status": "rejected",
        "reason": reason,
        "correlation_id": context.get("correlation_id"),
    }
```

### 5.4 Export Primitives

```python
# syn/forms/primitives/export.py

from typing import Any, Dict


def export_form_instance(*, params: dict, context: dict) -> Dict[str, Any]:
    """
    Export form instance to specified format.

    Implements FORM-001 S11 Plugin Architecture (exporters).

    Args:
        params: {
            instance_id: int
            format: str - "pdf", "json", "excel"
            options: dict (optional)
        }
        context: Event context

    Returns:
        {
            content: bytes,
            content_type: str,
            filename: str
        }
    """
    from syn.forms.schema_forms import FormInstance
    from syn.forms.plugins import get_plugin_registry

    instance = FormInstance.objects.select_related("schema").get(
        id=params["instance_id"]
    )
    export_format = params.get("format", "pdf")
    options = params.get("options", {})

    registry = get_plugin_registry()

    if export_format == "pdf":
        content = instance.export_as_pdf()
        content_type = "application/pdf"
        extension = "pdf"
    elif export_format == "json":
        exporter = registry.get_exporter("json")()
        content = exporter.export(instance, options)
        content_type = exporter.get_content_type()
        extension = exporter.get_file_extension()
    elif export_format == "excel":
        exporter = registry.get_exporter("excel")()
        content = exporter.export(instance, options)
        content_type = exporter.get_content_type()
        extension = exporter.get_file_extension()
    else:
        raise ValueError(f"Unsupported export format: {export_format}")

    filename = f"{instance.schema.slug}_{instance.id}.{extension}"

    return {
        "content": content,
        "content_type": content_type,
        "filename": filename,
        "correlation_id": context.get("correlation_id"),
    }
```

---

## 6. Temporal Reflexes

> **Note:** Reflex definitions are now consolidated in **RCONF-001: Reflexes Configuration Standard**. See RCONF-001 §8 for Forms reflex specifications.

### 6.1 Reflex Reference

Forms module reflexes are defined in RCONF-001 Section 8:

| Reflex | RCONF-001 Reference | Type | Purpose |
|--------|---------------------|------|---------|
| DraftCleanupReflex | RCONF-001 §8.2.1 | Temporal (decay) | Clean up abandoned form drafts |
| SchemaReviewReflex | RCONF-001 §8.2.2 | Temporal (delay) | Annual schema review reminders |
| ApprovalReminderReflex | RCONF-001 §8.2.3 | Temporal (anticipation) | Approval deadline reminders |

### 6.2 SCG Compilation

Forms reflexes are generated by SCG from RCONF-001 specifications:

```bash
# Generate Forms reflexes from RCONF-001
scg compile --module forms --source RCONF-001 --section 8

# Output: syn/forms/reflexes/
```

**Generated Files:**

| Output | Source | Contents |
|--------|--------|----------|
| `draft_cleanup.py` | RCONF-001 §8.2.1 | DraftCleanupReflex with schedule/execute methods |
| `schema_review.py` | RCONF-001 §8.2.2 | SchemaReviewReflex with periodic review scheduling |
| `approval_reminder.py` | RCONF-001 §8.2.3 | ApprovalReminderReflex for pending approval notifications |

**Reflex Configuration:**

| Reflex | Trigger Event | Default Period | Purpose |
|--------|---------------|----------------|---------|
| DraftCleanupReflex | `forms.draft.cleanup` | 30 days stale | Clean up abandoned drafts |
| SchemaReviewReflex | `forms.schema.review_due` | 365 days | Annual schema review |
| ApprovalReminderReflex | `forms.instance.approval_reminder` | 3 days | Approval deadline reminder |

> **Implementation Note:** Full reflex definitions including schedule/execute methods, timing configurations, and event triggers are maintained in RCONF-001 §8. This section documents only the compilation process. Do not duplicate implementations here to prevent drift.

---

## 7. Pydantic Serializers

### 7.1 Schema Serializers

```python
# syn/forms/serializers/schemas.py

from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel, Field


class FormSchemaCreateRequest(BaseModel):
    """Request schema for creating form schemas (SER-001)."""

    name: str = Field(..., min_length=1, max_length=200)
    slug: str = Field(..., min_length=1, max_length=200, pattern=r"^[a-z0-9-]+$")
    description: Optional[str] = None
    schema: dict = Field(..., description="JSON Schema definition")
    conditional_rules: list[dict] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    storage_backend: str = Field(default="local")
    storage_config: dict = Field(default_factory=dict)
    trigger_reflex: bool = False
    reflex_llm_schema_id: Optional[int] = None

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Customer Feedback",
                "slug": "customer-feedback",
                "schema": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "rating": {"type": "integer", "minimum": 1, "maximum": 5},
                    },
                    "required": ["name", "rating"],
                },
            }
        }


class FormSchemaResponse(BaseModel):
    """Response schema for form schemas."""

    id: int
    name: str
    slug: str
    version: int
    description: Optional[str]
    schema: dict
    conditional_rules: list
    is_active: bool
    is_published: bool
    tags: list[str]
    storage_backend: str
    trigger_reflex: bool
    created_at: datetime
    updated_at: datetime
    created_by_id: Optional[int]
    domain_id: Optional[int]


class FormSchemaListResponse(BaseModel):
    """Paginated list of form schemas."""

    items: list[FormSchemaResponse]
    total: int
    page: int
    page_size: int
    has_next: bool
```

### 7.2 Instance Serializers

```python
class FormInstanceCreateRequest(BaseModel):
    """Request schema for submitting form instances."""

    schema_id: int
    data: dict = Field(..., description="Form submission data")
    draft_key: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "schema_id": 1,
                "data": {"name": "John Doe", "rating": 5},
            }
        }


class FormInstanceResponse(BaseModel):
    """Response schema for form instances."""

    id: int
    schema_id: int
    schema_name: str
    schema_slug: str
    schema_version: int
    data: dict
    status: str
    is_valid: bool
    validation_errors: list[str]
    submitted_at: datetime
    updated_at: datetime
    submitted_by_id: Optional[int]
    submitted_by_username: Optional[str]
    binder_document_id: Optional[str]


class FormInstanceApproveRequest(BaseModel):
    """Request schema for approving form instance."""

    comments: Optional[str] = None


class FormInstanceRejectRequest(BaseModel):
    """Request schema for rejecting form instance."""

    reason: str = Field(..., min_length=1)


class FormInstanceListResponse(BaseModel):
    """Paginated list of form instances."""

    items: list[FormInstanceResponse]
    total: int
    page: int
    page_size: int
    has_next: bool
```

### 7.3 Draft Serializers

```python
class FormDraftRequest(BaseModel):
    """Request schema for saving form draft."""

    schema_id: int
    data: dict = Field(default_factory=dict)
    draft_key: str = Field(..., min_length=1, max_length=200)


class FormDraftResponse(BaseModel):
    """Response schema for form draft."""

    id: int
    schema_id: int
    schema_name: str
    schema_slug: str
    data: dict
    draft_key: str
    created_at: datetime
    updated_at: datetime
```

### 7.4 Choice Serializers

```python
class FormChoiceRequest(BaseModel):
    """Request schema for creating form choice."""

    value: str = Field(..., min_length=1, max_length=255)
    display_text: str = Field(..., min_length=1, max_length=255)
    order: int = Field(default=0)
    icon: Optional[str] = None
    color: Optional[str] = None
    description: Optional[str] = None
    group: Optional[str] = None
    metadata: dict = Field(default_factory=dict)


class FormChoiceResponse(BaseModel):
    """Response schema for form choice."""

    id: int
    value: str
    display_text: str
    order: int
    icon: str
    color: str
    description: str
    group: str
    metadata: dict
```

### 7.5 Export Serializers

```python
class FormExportRequest(BaseModel):
    """Request schema for exporting form instance."""

    format: str = Field(default="pdf", pattern=r"^(pdf|json|excel)$")
    options: dict = Field(default_factory=dict)


class ValidationResultResponse(BaseModel):
    """Response schema for validation result."""

    is_valid: bool
    errors: list[str]
    field_states: dict = Field(default_factory=dict)
    schema_id: int
    schema_slug: str
    schema_version: int
```

---

## 8. API Views

### 8.1 Schema API Views

```python
# syn/forms/api/views.py

from typing import Optional
from django.http import HttpRequest
from ninja import Query, Router

from syn.forms.schema_forms import FormSchemaVersion, FormInstance, FormDraft
from syn.forms.serializers.schemas import (
    FormSchemaCreateRequest,
    FormSchemaResponse,
    FormSchemaListResponse,
    FormInstanceCreateRequest,
    FormInstanceResponse,
    FormInstanceListResponse,
    FormInstanceApproveRequest,
    FormInstanceRejectRequest,
    FormDraftRequest,
    FormDraftResponse,
    FormExportRequest,
)
from syn.forms.primitives.submission import submit_form_instance, save_form_draft
from syn.forms.primitives.approval import approve_form_instance, reject_form_instance
from syn.forms.primitives.export import export_form_instance

router = Router(tags=["Forms"])


@router.get("/schemas/", response=FormSchemaListResponse)
def list_schemas(
    request: HttpRequest,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    is_published: Optional[bool] = None,
    tag: Optional[str] = None,
):
    """List form schemas with pagination (API-002)."""
    queryset = FormSchemaVersion.objects.filter(is_active=True)

    if is_published is not None:
        queryset = queryset.filter(is_published=is_published)
    if tag:
        queryset = queryset.filter(tags__contains=[tag])

    total = queryset.count()
    offset = (page - 1) * page_size
    items = queryset[offset : offset + page_size]

    return FormSchemaListResponse(
        items=[_schema_to_response(s) for s in items],
        total=total,
        page=page,
        page_size=page_size,
        has_next=(offset + page_size) < total,
    )


@router.post("/schemas/", response=FormSchemaResponse)
def create_schema(request: HttpRequest, payload: FormSchemaCreateRequest):
    """Create new form schema."""
    schema = FormSchemaVersion.objects.create(
        name=payload.name,
        slug=payload.slug,
        description=payload.description,
        schema=payload.schema,
        conditional_rules=payload.conditional_rules,
        tags=payload.tags,
        storage_backend=payload.storage_backend,
        storage_config=payload.storage_config,
        trigger_reflex=payload.trigger_reflex,
        created_by=request.user if request.user.is_authenticated else None,
    )
    return _schema_to_response(schema)


@router.get("/schemas/{slug}/", response=FormSchemaResponse)
def get_schema(request: HttpRequest, slug: str, version: Optional[int] = None):
    """Get form schema by slug (optionally specific version)."""
    queryset = FormSchemaVersion.objects.filter(slug=slug)
    if version:
        schema = queryset.get(version=version)
    else:
        schema = queryset.order_by("-version").first()
    return _schema_to_response(schema)


@router.post("/schemas/{slug}/publish/", response=FormSchemaResponse)
def publish_schema(request: HttpRequest, slug: str, version: Optional[int] = None):
    """Publish form schema."""
    queryset = FormSchemaVersion.objects.filter(slug=slug)
    if version:
        schema = queryset.get(version=version)
    else:
        schema = queryset.order_by("-version").first()

    schema.is_published = True
    schema.save()
    return _schema_to_response(schema)


def _schema_to_response(schema: FormSchemaVersion) -> FormSchemaResponse:
    """Convert model to response schema."""
    return FormSchemaResponse(
        id=schema.id,
        name=schema.name,
        slug=schema.slug,
        version=schema.version,
        description=schema.description,
        schema=schema.schema,
        conditional_rules=schema.conditional_rules,
        is_active=schema.is_active,
        is_published=schema.is_published,
        tags=schema.tags,
        storage_backend=schema.storage_backend,
        trigger_reflex=schema.trigger_reflex,
        created_at=schema.created_at,
        updated_at=schema.updated_at,
        created_by_id=schema.created_by_id,
        domain_id=schema.domain_id,
    )
```

### 8.2 Instance API Views

```python
@router.post("/schemas/{slug}/submit/", response=FormInstanceResponse)
def submit_instance(
    request: HttpRequest,
    slug: str,
    payload: FormInstanceCreateRequest,
):
    """Submit form instance for schema."""
    schema = FormSchemaVersion.objects.filter(
        slug=slug, is_published=True
    ).order_by("-version").first()

    if not schema:
        raise ValueError(f"No published schema found for {slug}")

    result = submit_form_instance(
        params={
            "schema_id": schema.id,
            "data": payload.data,
            "user_id": request.user.id if request.user.is_authenticated else None,
            "draft_key": payload.draft_key,
        },
        context={"correlation_id": None},
    )

    instance = FormInstance.objects.get(id=result["instance_id"])
    return _instance_to_response(instance)


@router.get("/instances/", response=FormInstanceListResponse)
def list_instances(
    request: HttpRequest,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    schema_slug: Optional[str] = None,
    status: Optional[str] = None,
):
    """List form instances with filters."""
    queryset = FormInstance.objects.select_related("schema")

    if schema_slug:
        queryset = queryset.filter(schema__slug=schema_slug)
    if status:
        queryset = queryset.filter(status=status)

    # Filter by user's submissions if not staff
    if not request.user.is_staff:
        queryset = queryset.filter(submitted_by=request.user)

    total = queryset.count()
    offset = (page - 1) * page_size
    items = queryset[offset : offset + page_size]

    return FormInstanceListResponse(
        items=[_instance_to_response(i) for i in items],
        total=total,
        page=page,
        page_size=page_size,
        has_next=(offset + page_size) < total,
    )


@router.get("/instances/{instance_id}/", response=FormInstanceResponse)
def get_instance(request: HttpRequest, instance_id: int):
    """Get form instance by ID."""
    instance = FormInstance.objects.select_related("schema").get(id=instance_id)
    return _instance_to_response(instance)


@router.post("/instances/{instance_id}/approve/", response=FormInstanceResponse)
def approve_instance(
    request: HttpRequest,
    instance_id: int,
    payload: FormInstanceApproveRequest,
):
    """Approve form instance."""
    result = approve_form_instance(
        params={
            "instance_id": instance_id,
            "approver_id": request.user.id if request.user.is_authenticated else None,
            "comments": payload.comments,
        },
        context={"correlation_id": None},
    )
    instance = FormInstance.objects.get(id=result["instance_id"])
    return _instance_to_response(instance)


@router.post("/instances/{instance_id}/reject/", response=FormInstanceResponse)
def reject_instance(
    request: HttpRequest,
    instance_id: int,
    payload: FormInstanceRejectRequest,
):
    """Reject form instance."""
    result = reject_form_instance(
        params={
            "instance_id": instance_id,
            "reviewer_id": request.user.id if request.user.is_authenticated else None,
            "reason": payload.reason,
        },
        context={"correlation_id": None},
    )
    instance = FormInstance.objects.get(id=result["instance_id"])
    return _instance_to_response(instance)


@router.get("/instances/{instance_id}/export/{format}/")
def export_instance(request: HttpRequest, instance_id: int, format: str):
    """Export form instance to specified format."""
    from django.http import HttpResponse

    result = export_form_instance(
        params={"instance_id": instance_id, "format": format},
        context={"correlation_id": None},
    )

    response = HttpResponse(result["content"], content_type=result["content_type"])
    response["Content-Disposition"] = f'attachment; filename="{result["filename"]}"'
    return response


def _instance_to_response(instance: FormInstance) -> FormInstanceResponse:
    """Convert model to response schema."""
    return FormInstanceResponse(
        id=instance.id,
        schema_id=instance.schema_id,
        schema_name=instance.schema.name,
        schema_slug=instance.schema.slug,
        schema_version=instance.schema.version,
        data=instance.data,
        status=instance.status,
        is_valid=instance.is_valid,
        validation_errors=instance.validation_errors,
        submitted_at=instance.submitted_at,
        updated_at=instance.updated_at,
        submitted_by_id=instance.submitted_by_id,
        submitted_by_username=(
            instance.submitted_by.username if instance.submitted_by else None
        ),
        binder_document_id=(
            instance.binder_document.document_id if instance.binder_document else None
        ),
    )
```

### 8.3 Draft API Views

```python
@router.get("/drafts/", response=list[FormDraftResponse])
def list_drafts(request: HttpRequest):
    """List current user's form drafts."""
    drafts = FormDraft.objects.filter(created_by=request.user).select_related("schema")
    return [_draft_to_response(d) for d in drafts]


@router.put("/drafts/{draft_key}/", response=FormDraftResponse)
def save_draft(request: HttpRequest, draft_key: str, payload: FormDraftRequest):
    """Save or update form draft."""
    result = save_form_draft(
        params={
            "schema_id": payload.schema_id,
            "data": payload.data,
            "user_id": request.user.id,
            "draft_key": draft_key,
        },
        context={"correlation_id": None},
    )
    draft = FormDraft.objects.select_related("schema").get(id=result["draft_id"])
    return _draft_to_response(draft)


@router.delete("/drafts/{draft_key}/")
def delete_draft(request: HttpRequest, draft_key: str):
    """Delete form draft."""
    FormDraft.objects.filter(created_by=request.user, draft_key=draft_key).delete()
    return {"deleted": True}


def _draft_to_response(draft: FormDraft) -> FormDraftResponse:
    return FormDraftResponse(
        id=draft.id,
        schema_id=draft.schema_id,
        schema_name=draft.schema.name,
        schema_slug=draft.schema.slug,
        data=draft.data,
        draft_key=draft.draft_key,
        created_at=draft.created_at,
        updated_at=draft.updated_at,
    )
```

---

## 9. URL Configuration

### 9.1 Forms API URLs

```python
# syn/forms/api/urls.py

from ninja import NinjaAPI
from .views import router as forms_router

# Create Forms API
forms_api = NinjaAPI(
    title="Synara Forms API",
    version="1.0.0",
    description="API for form schema management and submissions",
    urls_namespace="forms-api",
)

# Register router
forms_api.add_router("/", forms_router)
```

### 9.2 Main URL Integration

```python
# syn/urls.py (excerpt)

from syn.forms.api.urls import forms_api

urlpatterns = [
    # ... other patterns
    path("api/forms/", forms_api.urls),
]
```

### 9.3 Endpoint Summary

| Endpoint                               | Method | Description              |
|----------------------------------------|--------|--------------------------|
| `/api/forms/schemas/`                  | GET    | List form schemas        |
| `/api/forms/schemas/`                  | POST   | Create form schema       |
| `/api/forms/schemas/{slug}/`           | GET    | Get schema details       |
| `/api/forms/schemas/{slug}/publish/`   | POST   | Publish schema           |
| `/api/forms/schemas/{slug}/submit/`    | POST   | Submit form instance     |
| `/api/forms/instances/`                | GET    | List form instances      |
| `/api/forms/instances/{id}/`           | GET    | Get instance details     |
| `/api/forms/instances/{id}/approve/`   | POST   | Approve instance         |
| `/api/forms/instances/{id}/reject/`    | POST   | Reject instance          |
| `/api/forms/instances/{id}/export/{f}/`| GET    | Export instance          |
| `/api/forms/drafts/`                   | GET    | List user's drafts       |
| `/api/forms/drafts/{key}/`             | PUT    | Save/update draft        |
| `/api/forms/drafts/{key}/`             | DELETE | Delete draft             |

---

## 10. Database Migrations

### 10.1 Migration Pattern (MIG-001)

```python
# syn/forms/migrations/0001_initial.py

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.contrib.postgres.fields


class Migration(migrations.Migration):
    """Initial migration for forms module."""

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("org", "0001_initial"),
        ("synara", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="FormSchemaVersion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True)),
                ("name", models.CharField(max_length=200)),
                ("slug", models.SlugField(max_length=200)),
                ("version", models.PositiveIntegerField(default=1)),
                ("description", models.TextField(blank=True, null=True)),
                ("schema", models.JSONField()),
                ("conditional_rules", models.JSONField(default=list, blank=True)),
                ("is_active", models.BooleanField(default=True)),
                ("is_published", models.BooleanField(default=False)),
                ("tags", django.contrib.postgres.fields.ArrayField(
                    base_field=models.CharField(max_length=100),
                    default=list,
                    blank=True,
                )),
                ("storage_backend", models.CharField(max_length=20, default="local")),
                ("storage_config", models.JSONField(default=dict, blank=True)),
                ("trigger_reflex", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("created_by", models.ForeignKey(
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    related_name="form_schemas_created",
                    to=settings.AUTH_USER_MODEL,
                )),
                ("domain", models.ForeignKey(
                    null=True,
                    blank=True,
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="form_schemas",
                    to="org.orgdomain",
                )),
            ],
            options={
                "ordering": ["-version", "-created_at"],
                "unique_together": {("slug", "version")},
            },
        ),
        migrations.CreateModel(
            name="FormInstance",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True)),
                ("data", models.JSONField()),
                ("status", models.CharField(max_length=20, default="draft")),
                ("is_valid", models.BooleanField(default=False)),
                ("validation_errors", models.JSONField(default=list, blank=True)),
                ("submitted_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("governance_judgment", models.CharField(max_length=20, blank=True)),
                ("schema", models.ForeignKey(
                    on_delete=django.db.models.deletion.PROTECT,
                    related_name="instances",
                    to="forms.formschemaversion",
                )),
                ("submitted_by", models.ForeignKey(
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    related_name="form_instances",
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                "ordering": ["-submitted_at"],
            },
        ),
        migrations.CreateModel(
            name="FormDraft",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True)),
                ("data", models.JSONField(default=dict, blank=True)),
                ("draft_key", models.CharField(max_length=200)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("schema", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="drafts",
                    to="forms.formschemaversion",
                )),
                ("created_by", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="form_drafts",
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                "ordering": ["-updated_at"],
                "unique_together": {("schema", "created_by", "draft_key")},
            },
        ),
    ]
```

### 10.2 Index Migration

```python
# syn/forms/migrations/0002_add_indexes.py

from django.db import migrations, models


class Migration(migrations.Migration):
    """Add database indexes for performance."""

    dependencies = [
        ("forms", "0001_initial"),
    ]

    operations = [
        migrations.AddIndex(
            model_name="formschemaversion",
            index=models.Index(fields=["slug", "version"], name="forms_schema_slug_ver_idx"),
        ),
        migrations.AddIndex(
            model_name="formschemaversion",
            index=models.Index(fields=["is_active", "is_published"], name="forms_schema_status_idx"),
        ),
        migrations.AddIndex(
            model_name="forminstance",
            index=models.Index(fields=["schema", "status"], name="forms_instance_schema_idx"),
        ),
        migrations.AddIndex(
            model_name="forminstance",
            index=models.Index(fields=["submitted_by", "submitted_at"], name="forms_instance_user_idx"),
        ),
    ]
```

---

## Section 5: Primitives

> **Note:** Primitive definitions are now consolidated in **PCONF-001: Primitives Configuration Standard**.
> This section provides implementation guidance for using the centralized primitive definitions.

### 5.1 Primitive Reference

Forms module primitives are defined in PCONF-001 Section 6:

| Primitive | PCONF-001 Reference | SLO | Purpose |
|-----------|---------------------|-----|---------|
| forms.validate_data | PCONF-001 §6.1 | ≤30ms | Validate form data against schema |
| forms.validate_choice | PCONF-001 §6.1 | ≤30ms | Validate choice field selections |
| forms.submit_instance | PCONF-001 §6.2 | ≤100ms | Submit form instance for processing |
| forms.save_draft | PCONF-001 §6.2 | ≤50ms | Save form draft |
| forms.approve_instance | PCONF-001 §6.3 | ≤100ms | Approve form instance |
| forms.reject_instance | PCONF-001 §6.3 | ≤100ms | Reject form instance with reason |
| forms.export_instance | PCONF-001 §6.4 | ≤200ms | Export form instance to format |

### 5.2 Implementation Example

```python
# syn/forms/primitives.py
"""
Forms primitives per PCONF-001 §6.

Implements PRM-001 patterns for Forms operations.
"""

from typing import Any, Dict

from syn.primitives.base import BasePrimitive


class ValidateDataPrimitive(BasePrimitive):
    """Validate form data against schema (PCONF-001 §6.1)."""

    def execute(
        self,
        input_data: Dict[str, Any],
        context: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Execute validation primitive."""
        schema_id = input_data["schema_id"]
        data = input_data["data"]
        strict = input_data.get("strict", True)

        # Implementation per FORM-001 §7
        errors = self._validate_against_schema(schema_id, data, strict)

        return {
            "valid": len(errors) == 0,
            "errors": errors if errors else None,
            "warnings": None,
        }
```

---

## Section 11: Acceptance Criteria

### 11.1 Model Implementation Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-MDL-001 | FormSchemaVersion stores JSON Schema with validation | Unit test schema.validate_data() |
| ACC-MDL-002 | FormInstance tracks status lifecycle transitions | Integration test state machine |
| ACC-MDL-003 | FormDraft maintains user-specific autosave | Unit test draft CRUD operations |
| ACC-MDL-004 | FormChoice supports user-defined enumerations | Unit test dynamic choice creation |
| ACC-MDL-005 | All models use tenant isolation | Query filter verification |
| ACC-MDL-006 | Slug+version uniqueness enforced | Constraint violation test |

### 11.2 Event System Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-EVT-001 | All 17 event types emit correctly | Event capture integration test |
| ACC-EVT-002 | Event payloads match Pydantic schemas | Schema validation test |
| ACC-EVT-003 | Cortex.publish called on form actions | Mock verification test |
| ACC-EVT-004 | Signal handlers emit events on save | Django signal test |
| ACC-EVT-005 | Event correlation_id propagates | End-to-end trace test |

### 11.3 Primitive Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-PRM-001 | validate_form_data returns is_valid + errors | Unit test with valid/invalid data |
| ACC-PRM-002 | submit_form_instance creates FormInstance | Integration test submission flow |
| ACC-PRM-003 | approve_form_instance transitions status | State machine test |
| ACC-PRM-004 | reject_form_instance records rejection | Audit trail verification |
| ACC-PRM-005 | export_form_instance produces valid output | Export format validation |

### 11.4 Reflex Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-RFX-001 | DraftCleanupReflex deletes stale drafts | Time-based cleanup test |
| ACC-RFX-002 | SchemaReviewReflex triggers at intervals | Scheduler execution test |
| ACC-RFX-003 | ApprovalReminderReflex sends notifications | Notification delivery test |
| ACC-RFX-004 | Reflexes register with Meridian | Registration verification |

### 11.5 API Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-API-001 | All 13 endpoints respond correctly | API integration test suite |
| ACC-API-002 | Authentication required on all endpoints | 401 response without auth |
| ACC-API-003 | Pagination works on list endpoints | Page navigation test |
| ACC-API-004 | Error responses use standard format | Error schema validation |
| ACC-API-005 | Export endpoint returns proper content-type | Header verification |

### 11.6 Integration Criteria

| ID | Criterion | Validation Method |
|----|-----------|-------------------|
| ACC-INT-001 | Forms integrate with Binder (BIND-001) | Document inclusion test |
| ACC-INT-002 | Governance rules evaluate form submissions | Rule engine integration test |
| ACC-INT-003 | Audit log captures all form events | Log query verification |
| ACC-INT-004 | Plugin system loads custom validators | Plugin registration test |

---

## Section 12: Compliance Mapping

### 12.1 SOC 2 Type II Mapping

| Control | Requirement | Implementation |
|---------|-------------|----------------|
| CC6.1 | Logical access controls | Domain/tenant filtering on all queries |
| CC6.2 | Access authentication | Django authentication on API views |
| CC6.6 | Security event logging | FormEventPublisher with audit context |
| CC7.2 | System monitoring | Cortex event stream for form lifecycle |
| CC8.1 | Change management | FormSchemaVersion with immutable versions |

### 12.2 ISO 27001:2022 Mapping

| Control | Requirement | Implementation |
|---------|-------------|----------------|
| A.5.1 | Information security policies | FORM-001 conceptual framework |
| A.5.15 | Access control | FormSchemaVersion.created_by ownership |
| A.6.1.2 | Segregation of duties | Approval workflow with different users |
| A.8.9 | Configuration management | Schema versioning with migrations |
| A.8.15 | Logging | Signal handlers emit audit events |

### 12.3 21 CFR Part 11 Mapping

| Requirement | Implementation |
|-------------|----------------|
| §11.10(a) | Validation - Schema validation on submission |
| §11.10(b) | Accurate copies - Export primitives with checksums |
| §11.10(c) | Record protection - PROTECT on_delete for schemas |
| §11.10(d) | Audit trails - Event system with timestamps |
| §11.10(e) | System access - Authentication required |
| §11.50 | Signature manifestations - Signature field type |
| §11.70 | Signature linking - FormInstance.submitted_by FK |

### 12.4 HIPAA Mapping (where applicable)

| Requirement | Implementation |
|-------------|----------------|
| §164.312(b) | Audit controls - FormEventPublisher audit trail |
| §164.312(c)(1) | Integrity controls - JSON Schema validation |
| §164.312(d) | Authentication - API authentication decorator |

### 12.5 Cross-Reference Matrix

| FORM-002 Section | FORM-001 Section | SBL-001 Layer |
|------------------|------------------|---------------|
| S3 (Models) | S3 (Architecture) | Layer 8 (Data) |
| S4 (Events) | S9 (Events) | Layer 1 (Events) |
| S5 (Primitives) | S8 (Lifecycle) | Layer 7 (Executor) |
| S6 (Reflexes) | S10 (Security) | Layer 4 (Temporal) |
| S7 (Serializers) | S4-S6 (Fields) | Layer 6 (Serialization) |
| S8 (API) | S12 (API) | Layer 5 (API) |

---

## Section 13: Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-01-15 | Synara Engineering | Initial implementation standard |

### 13.1 Document Metadata

```yaml
document:
  id: FORM-002
  title: "User-Defined Forms Generator Implementation Standard"
  version: "1.0.0"
  status: approved
  classification: internal

normative_references:
  - FORM-001  # Conceptual Framework
  - SBL-001   # System Blueprint
  - EVT-002   # Event System
  - REF-002   # Temporal Reflexes
  - SER-001   # Serialization
  - API-002   # REST API Patterns
  - BIND-001  # Document Binder

implementation_scope:
  models: 6
  events: 17
  primitives: 5
  reflexes: 3
  serializers: 8
  api_endpoints: 13
  migrations: 2

compliance_frameworks:
  - SOC 2 Type II
  - ISO 27001:2022
  - 21 CFR Part 11
  - HIPAA (where applicable)
```

### 13.2 Implementation Checklist

- [x] FormSchemaVersion model with JSON Schema validation
- [x] FormInstance model with status workflow
- [x] FormDraft model for autosave functionality
- [x] FormChoice model for user-defined enumerations
- [x] Event system with 17 event types
- [x] 5 Layer 7 primitives for form operations
- [x] 3 temporal reflexes for maintenance tasks
- [x] Pydantic serializers for all models
- [x] Django Ninja API views
- [x] URL configuration
- [x] Database migrations with indexes
- [x] Acceptance criteria defined
- [x] Compliance mapping complete

---

*End of FORM-002 Implementation Standard*

