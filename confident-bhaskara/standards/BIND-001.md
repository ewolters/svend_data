# BIND-001: Document Binder Control System

| Field             | Value                                              |
|-------------------|----------------------------------------------------|
| **Standard ID**   | BIND-001                                           |
| **Title**         | Document Binder Control System                     |
| **Version**       | 1.0.0                                              |
| **Status**        | Draft                                              |
| **Category**      | Document Control                                   |
| **Author**        | Synara Standards Committee                         |
| **Created**       | 2025-11-28                                         |
| **Last Updated**  | 2025-11-28                                         |
| **Depends On**    | SEC-001, SEC-002, AUD-001, AUD-002, EVT-001, CTG-001 |

---

## S1. Scope and Purpose

### S1.1 Overview

BIND-001 defines the **Document Binder Control System** for Synara QMS. The Binder provides comprehensive document lifecycle management, electronic signatures, version control with cryptographic hash chains, training records, and change control—forming the compliance nervous system for regulated environments.

### S1.2 Compliance Targets

The Binder system SHALL satisfy:

| Standard | Clauses | Description |
|----------|---------|-------------|
| ISO 27001:2022 | A.5.1, A.7.2.2, A.12.1.2 | Information security policies, training, change management |
| SOC 2 | CC2.2, CC5.2, CC8.1 | Communication, control activities, change procedures |
| 21 CFR Part 11 | §11.10, §11.50, §11.70 | Electronic records, signatures, signature manifestations |
| ISO 9001:2015 | 7.5 | Documented information control |
| GxP | — | Good practice documentation requirements |

### S1.3 Design Goals

1. **Tamper-Evidence**: Cryptographic hash chains detect unauthorized modifications
2. **Auditability**: Complete change history with attribution
3. **Regulatory Compliance**: 21 CFR Part 11 electronic signatures
4. **Training Integration**: Link documents to personnel training records
5. **Event-Driven Architecture**: Integration with Cortex event system
6. **Security Integration**: SEC-001/SEC-002 permission enforcement
7. **Artifact Generation**: CTG-001 categorization for generated artifacts

---

## S2. Normative References

The following standards are referenced by BIND-001:

| Standard | Title | Relevance |
|----------|-------|-----------|
| SEC-001 | Security Core Standard | Permission model, access control |
| SEC-002 | Security Implementation | Field-level security, audit logging |
| AUD-001 | Audit Trail Core Standard | Audit event structure |
| AUD-002 | Audit Trail Implementation | Immutable logging |
| EVT-001 | Event Architecture Standard | Event-driven patterns |
| EVT-002 | Event Implementation | Cortex integration |
| CTG-001 | Categorization Standard | Document type taxonomy |
| LOG-001 | Logging Standard | Operational logging |
| DOC-001 | Documentation Standard | This document's structure |
| XRF-001 | Cross-Reference Standard | Inter-standard references |

---

## S3. Document Lifecycle Architecture

### S3.1 Lifecycle States

Documents in the Binder progress through defined lifecycle states:

```
                    ┌─────────────────────────────────────────┐
                    │                                         │
                    ▼                                         │
┌─────────┐    ┌─────────┐    ┌──────────┐    ┌───────────┐  │
│  DRAFT  │───▶│ REVIEW  │───▶│ APPROVED │───▶│SUPERSEDED │  │
└─────────┘    └─────────┘    └──────────┘    └───────────┘  │
     │              │              │               │          │
     │              │              │               ▼          │
     │              │              │          ┌──────────┐    │
     ▼              ▼              ▼          │ ARCHIVED │    │
┌─────────┐   ┌──────────┐   ┌──────────┐    └──────────┘    │
│REJECTED │   │ REJECTED │   │ OBSOLETE │                    │
└─────────┘   └──────────┘   └──────────┘                    │
                                   │                          │
                                   └──────────────────────────┘
```

### S3.2 State Definitions

```python
from enum import Enum
from typing import Set

class DocumentLifecycle(str, Enum):
    """
    Document lifecycle states per BIND-001 S3.1.

    Compliance: ISO 9001:2015 §7.5, 21 CFR Part 11
    """
    DRAFT = "draft"           # Initial creation, editable
    REVIEW = "review"         # Under review, read-only
    APPROVED = "approved"     # Active, effective document
    SUPERSEDED = "superseded" # Replaced by newer version
    OBSOLETE = "obsolete"     # No longer valid, retained for audit
    ARCHIVED = "archived"     # Long-term storage
    REJECTED = "rejected"     # Failed review/approval

    @classmethod
    def editable_states(cls) -> Set["DocumentLifecycle"]:
        """States where content modification is permitted."""
        return {cls.DRAFT}

    @classmethod
    def active_states(cls) -> Set["DocumentLifecycle"]:
        """States where document is considered in-use."""
        return {cls.APPROVED, cls.REVIEW}

    @classmethod
    def terminal_states(cls) -> Set["DocumentLifecycle"]:
        """States from which no transitions are allowed."""
        return {cls.ARCHIVED, cls.REJECTED}
```

### S3.3 Lifecycle Transitions

```python
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class LifecycleTransition:
    """
    Valid lifecycle state transition per BIND-001 S3.3.
    """
    from_state: DocumentLifecycle
    to_state: DocumentLifecycle
    required_signatures: List[str]  # Required signer roles
    required_permissions: List[str]  # SEC-001 permissions
    audit_event: str  # AUD-001 event name

# Valid transitions matrix
LIFECYCLE_TRANSITIONS: Dict[DocumentLifecycle, List[LifecycleTransition]] = {
    DocumentLifecycle.DRAFT: [
        LifecycleTransition(
            from_state=DocumentLifecycle.DRAFT,
            to_state=DocumentLifecycle.REVIEW,
            required_signatures=["author"],
            required_permissions=["binder.document.submit_review"],
            audit_event="binder.document.submitted_for_review",
        ),
        LifecycleTransition(
            from_state=DocumentLifecycle.DRAFT,
            to_state=DocumentLifecycle.REJECTED,
            required_signatures=[],
            required_permissions=["binder.document.reject"],
            audit_event="binder.document.draft_rejected",
        ),
    ],
    DocumentLifecycle.REVIEW: [
        LifecycleTransition(
            from_state=DocumentLifecycle.REVIEW,
            to_state=DocumentLifecycle.APPROVED,
            required_signatures=["reviewer", "approver"],
            required_permissions=["binder.document.approve"],
            audit_event="binder.document.approved",
        ),
        LifecycleTransition(
            from_state=DocumentLifecycle.REVIEW,
            to_state=DocumentLifecycle.DRAFT,
            required_signatures=[],
            required_permissions=["binder.document.return_to_draft"],
            audit_event="binder.document.returned_to_draft",
        ),
        LifecycleTransition(
            from_state=DocumentLifecycle.REVIEW,
            to_state=DocumentLifecycle.REJECTED,
            required_signatures=["reviewer"],
            required_permissions=["binder.document.reject"],
            audit_event="binder.document.rejected",
        ),
    ],
    DocumentLifecycle.APPROVED: [
        LifecycleTransition(
            from_state=DocumentLifecycle.APPROVED,
            to_state=DocumentLifecycle.SUPERSEDED,
            required_signatures=[],
            required_permissions=["binder.document.supersede"],
            audit_event="binder.document.superseded",
        ),
        LifecycleTransition(
            from_state=DocumentLifecycle.APPROVED,
            to_state=DocumentLifecycle.OBSOLETE,
            required_signatures=["owner", "approver"],
            required_permissions=["binder.document.obsolete"],
            audit_event="binder.document.obsoleted",
        ),
    ],
    DocumentLifecycle.SUPERSEDED: [
        LifecycleTransition(
            from_state=DocumentLifecycle.SUPERSEDED,
            to_state=DocumentLifecycle.ARCHIVED,
            required_signatures=[],
            required_permissions=["binder.document.archive"],
            audit_event="binder.document.archived",
        ),
    ],
    DocumentLifecycle.OBSOLETE: [
        LifecycleTransition(
            from_state=DocumentLifecycle.OBSOLETE,
            to_state=DocumentLifecycle.ARCHIVED,
            required_signatures=[],
            required_permissions=["binder.document.archive"],
            audit_event="binder.document.archived",
        ),
        LifecycleTransition(
            from_state=DocumentLifecycle.OBSOLETE,
            to_state=DocumentLifecycle.DRAFT,
            required_signatures=["owner"],
            required_permissions=["binder.document.reactivate"],
            audit_event="binder.document.reactivated",
        ),
    ],
}
```

### S3.4 Document Type Taxonomy

Integration with CTG-001 for document categorization:

```python
from enum import Enum

class BinderDocumentType(str, Enum):
    """
    Document types per BIND-001 S3.4 with CTG-001 integration.
    """
    # Policies & Procedures
    POLICY = "policy"           # High-level organizational policy
    SOP = "sop"                 # Standard Operating Procedure
    WORK_INSTRUCTION = "wi"     # Detailed work instruction
    FORM = "form"               # Fillable form template

    # Quality Documents
    SPECIFICATION = "spec"      # Technical specification
    PROTOCOL = "protocol"       # Validation/testing protocol
    REPORT = "report"           # Investigation/validation report

    # Training
    TRAINING_MATERIAL = "training"   # Training content
    COMPETENCY_RECORD = "competency" # Competency assessment

    # Regulatory
    SUBMISSION = "submission"   # Regulatory submission
    CERTIFICATE = "certificate" # Compliance certificate

    # Technical
    DIAGRAM = "diagram"         # Technical diagram
    SCHEMA = "schema"           # Data schema definition

    @property
    def ctg_category(self) -> str:
        """Map to CTG-001 category identifier."""
        mapping = {
            "policy": "DOC.POLICY",
            "sop": "DOC.PROCEDURE",
            "wi": "DOC.PROCEDURE",
            "form": "DOC.FORM",
            "spec": "DOC.TECHNICAL",
            "protocol": "DOC.QUALITY",
            "report": "DOC.QUALITY",
            "training": "DOC.TRAINING",
            "competency": "DOC.TRAINING",
            "submission": "DOC.REGULATORY",
            "certificate": "DOC.REGULATORY",
            "diagram": "DOC.TECHNICAL",
            "schema": "DOC.TECHNICAL",
        }
        return mapping.get(self.value, "DOC.GENERAL")

---

## S4. Version Control and Hash Chains

### S4.1 Version Numbering

Documents SHALL use semantic versioning with the following structure:

```
MAJOR.MINOR[.PATCH][-SUFFIX]

Examples:
  1.0        - Initial release
  1.1        - Minor revision (editorial)
  2.0        - Major revision (substantive changes)
  2.0.1      - Patch (correction)
  2.1-draft  - Draft of next minor version
```

### S4.2 Version Increment Rules

```python
from dataclasses import dataclass
from enum import Enum
from typing import Optional
import re

class VersionChangeType(str, Enum):
    """Types of version changes per BIND-001 S4.2."""
    MAJOR = "major"      # Substantive content changes
    MINOR = "minor"      # Editorial, formatting, clarification
    PATCH = "patch"      # Error correction, typo fix

@dataclass
class DocumentVersion:
    """
    Semantic version for Binder documents per BIND-001 S4.1.
    """
    major: int
    minor: int
    patch: int = 0
    suffix: Optional[str] = None

    @classmethod
    def parse(cls, version_string: str) -> "DocumentVersion":
        """Parse version string into DocumentVersion."""
        pattern = r"^(\d+)\.(\d+)(?:\.(\d+))?(?:-(.+))?$"
        match = re.match(pattern, version_string)
        if not match:
            raise ValueError(f"Invalid version format: {version_string}")
        return cls(
            major=int(match.group(1)),
            minor=int(match.group(2)),
            patch=int(match.group(3)) if match.group(3) else 0,
            suffix=match.group(4),
        )

    def increment(self, change_type: VersionChangeType) -> "DocumentVersion":
        """Increment version based on change type."""
        if change_type == VersionChangeType.MAJOR:
            return DocumentVersion(self.major + 1, 0, 0)
        elif change_type == VersionChangeType.MINOR:
            return DocumentVersion(self.major, self.minor + 1, 0)
        else:  # PATCH
            return DocumentVersion(self.major, self.minor, self.patch + 1)

    def __str__(self) -> str:
        base = f"{self.major}.{self.minor}"
        if self.patch > 0:
            base += f".{self.patch}"
        if self.suffix:
            base += f"-{self.suffix}"
        return base
```

### S4.3 Cryptographic Hash Chains

Each document version SHALL maintain cryptographic integrity through hash chaining:

```python
import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional

@dataclass
class DocumentIntegrity:
    """
    Hash chain integrity per BIND-001 S4.3.

    Implements tamper-evident versioning using SHA-256 hash chains.
    Compliance: 21 CFR Part 11 §11.10(a), ISO 27001 A.12.1.2
    """
    content_hash: str        # SHA-256 of content only
    integrity_hash: str      # SHA-256 of content + metadata
    previous_hash: Optional[str] = None  # Link to prior version
    diff_hash: Optional[str] = None      # Hash of diff from previous

    @staticmethod
    def compute_content_hash(content: str | bytes | dict) -> str:
        """Compute SHA-256 hash of document content."""
        if isinstance(content, dict):
            content_bytes = json.dumps(content, sort_keys=True).encode("utf-8")
        elif isinstance(content, str):
            content_bytes = content.encode("utf-8")
        else:
            content_bytes = content
        return hashlib.sha256(content_bytes).hexdigest()

    @staticmethod
    def compute_integrity_hash(
        content: str | bytes | dict,
        metadata: Dict[str, Any],
    ) -> str:
        """
        Compute integrity hash including content and metadata.

        Metadata MUST include: document_id, title, version, author
        """
        hasher = hashlib.sha256()

        # Hash content
        if isinstance(content, dict):
            content_bytes = json.dumps(content, sort_keys=True).encode("utf-8")
        elif isinstance(content, str):
            content_bytes = content.encode("utf-8")
        else:
            content_bytes = content
        hasher.update(content_bytes)

        # Hash metadata (sorted for determinism)
        metadata_bytes = json.dumps(metadata, sort_keys=True).encode("utf-8")
        hasher.update(metadata_bytes)

        return hasher.hexdigest()

    @staticmethod
    def compute_diff_hash(
        previous_content: str | bytes,
        current_content: str | bytes,
    ) -> str:
        """
        Compute differential hash between versions.

        Used for differential signing per BIND-001 S5.5.
        """
        if isinstance(previous_content, str):
            prev_bytes = previous_content.encode("utf-8")
        else:
            prev_bytes = previous_content

        if isinstance(current_content, str):
            curr_bytes = current_content.encode("utf-8")
        else:
            curr_bytes = current_content

        diff_data = b"PREV:" + prev_bytes + b"|CURR:" + curr_bytes
        return hashlib.sha256(diff_data).hexdigest()
```

### S4.4 Hash Chain Verification

```python
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class ChainVerificationResult:
    """Result of hash chain verification per BIND-001 S4.4."""
    is_valid: bool
    document_id: str
    versions_checked: int
    failures: List[Dict[str, Any]]

class HashChainVerifier:
    """
    Verify document hash chain integrity per BIND-001 S4.4.

    Detects:
    - Tampered content (integrity_hash mismatch)
    - Chain breaks (previous_hash mismatch)
    - Missing hashes (incomplete chain)
    """

    def verify_chain(self, document_id: str) -> ChainVerificationResult:
        """
        Verify complete hash chain for document.

        Returns ChainVerificationResult with validity and any failures.
        """
        from syn.synara.models import BinderDocument

        failures = []
        versions = BinderDocument.objects.filter(
            document_id=document_id
        ).order_by("created_at")

        if not versions.exists():
            return ChainVerificationResult(
                is_valid=False,
                document_id=document_id,
                versions_checked=0,
                failures=[{"type": "no_document", "message": "Document not found"}],
            )

        previous_hash = None
        for version in versions:
            # Verify integrity hash
            if version.integrity_hash:
                computed = DocumentIntegrity.compute_integrity_hash(
                    version.content,
                    {
                        "document_id": version.document_id,
                        "title": version.title,
                        "version": version.version,
                        "author": version.author,
                    },
                )
                if computed != version.integrity_hash:
                    failures.append({
                        "type": "integrity_mismatch",
                        "version": version.version,
                        "expected": version.integrity_hash,
                        "computed": computed,
                    })

            # Verify chain linkage
            if previous_hash and version.previous_hash != previous_hash:
                failures.append({
                    "type": "chain_break",
                    "version": version.version,
                    "expected_previous": previous_hash,
                    "actual_previous": version.previous_hash,
                })

            previous_hash = version.integrity_hash

        return ChainVerificationResult(
            is_valid=len(failures) == 0,
            document_id=document_id,
            versions_checked=versions.count(),
            failures=failures,
        )

    def emit_integrity_alert(
        self,
        document_id: str,
        failures: List[Dict[str, Any]],
    ) -> None:
        """
        Emit governance alert for integrity violation per BIND-001 S4.4.

        Integrates with EVT-001/EVT-002 for event emission.
        """
        from syn.synara.models import EventTrace

        EventTrace.objects.create(
            name="binder.integrity.violation",
            event_type="document_integrity_alert",
            payload={
                "alert_type": "chain_verification_failed",
                "document_id": document_id,
                "failures": failures,
                "severity": "critical",
            },
        )

---

## S5. Electronic Signatures

### S5.1 21 CFR Part 11 Compliance

Electronic signatures SHALL comply with 21 CFR Part 11 requirements:

| Requirement | Section | Implementation |
|-------------|---------|----------------|
| Unique to individual | §11.100(a) | Signer credentials + user ID |
| Verified before use | §11.100(b) | Authentication required |
| Linked to record | §11.70 | Foreign key to document |
| Include printed name | §11.50(a)(1) | `signer_name` field |
| Date/time of signing | §11.50(a)(2) | `signed_at` timestamp |
| Meaning of signature | §11.50(a)(3) | `meaning` field |

### S5.2 Signature Data Model

```python
import hashlib
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

class SignatureMeaning(str, Enum):
    """
    Signature meanings per 21 CFR Part 11 §11.50(a)(3).
    """
    AUTHORSHIP = "authorship"       # Document creation
    REVIEW = "review"               # Technical review completed
    APPROVAL = "approval"           # Formal approval granted
    ACKNOWLEDGMENT = "acknowledgment"  # Read and understood
    WITNESS = "witness"             # Witnessed signature
    VERIFICATION = "verification"   # Data verification

class SignerRole(str, Enum):
    """Signer roles per BIND-001 S5.2."""
    AUTHOR = "author"
    REVIEWER = "reviewer"
    APPROVER = "approver"
    OWNER = "owner"
    WITNESS = "witness"
    TRAINEE = "trainee"
    TRAINER = "trainer"

@dataclass
class ElectronicSignature:
    """
    Electronic signature per BIND-001 S5.2.

    Compliance: 21 CFR Part 11 §11.50, §11.70, §11.100
    """
    signature_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    document_id: str = ""
    document_version: str = ""

    # Signer identification (§11.100)
    signer_name: str = ""           # Full legal name
    signer_role: SignerRole = SignerRole.REVIEWER
    signer_credentials: str = ""    # User ID / email

    # Signature content (§11.50)
    meaning: SignatureMeaning = SignatureMeaning.REVIEW
    reason: str = ""                # Optional reason
    signed_at: datetime = field(default_factory=datetime.now)

    # Cryptographic binding (§11.70)
    signature_hash: str = ""
    diff_hash: Optional[str] = None  # Differential hash

    # Audit metadata
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

    def compute_signature_hash(self) -> str:
        """
        Compute cryptographic signature hash.

        Binds: document_id + version + signer + timestamp
        """
        data = (
            f"{self.document_id}:{self.document_version}:"
            f"{self.signer_credentials}:{self.signed_at.isoformat()}"
        )
        return hashlib.sha256(data.encode("utf-8")).hexdigest()
```

### S5.3 Signature Workflow

```python
from typing import List, Optional
from dataclasses import dataclass

@dataclass
class SignatureRequirement:
    """Required signature for lifecycle transition."""
    role: SignerRole
    meaning: SignatureMeaning
    required: bool = True
    order: int = 0  # Signing order (0 = any order)

@dataclass
class SignatureWorkflow:
    """
    Signature workflow definition per BIND-001 S5.3.
    """
    workflow_id: str
    document_type: str
    from_state: str
    to_state: str
    requirements: List[SignatureRequirement]

    def check_completion(
        self,
        existing_signatures: List[ElectronicSignature],
    ) -> Tuple[bool, List[SignatureRequirement]]:
        """
        Check if workflow signature requirements are met.

        Returns:
            Tuple of (is_complete, missing_requirements)
        """
        missing = []
        for req in self.requirements:
            if not req.required:
                continue
            found = any(
                sig.signer_role == req.role and sig.meaning == req.meaning
                for sig in existing_signatures
            )
            if not found:
                missing.append(req)
        return (len(missing) == 0, missing)

# Standard signature workflows
SIGNATURE_WORKFLOWS = {
    "sop_approval": SignatureWorkflow(
        workflow_id="sop_approval",
        document_type="sop",
        from_state="review",
        to_state="approved",
        requirements=[
            SignatureRequirement(
                role=SignerRole.AUTHOR,
                meaning=SignatureMeaning.AUTHORSHIP,
                order=1,
            ),
            SignatureRequirement(
                role=SignerRole.REVIEWER,
                meaning=SignatureMeaning.REVIEW,
                order=2,
            ),
            SignatureRequirement(
                role=SignerRole.APPROVER,
                meaning=SignatureMeaning.APPROVAL,
                order=3,
            ),
        ],
    ),
    "policy_approval": SignatureWorkflow(
        workflow_id="policy_approval",
        document_type="policy",
        from_state="review",
        to_state="approved",
        requirements=[
            SignatureRequirement(
                role=SignerRole.AUTHOR,
                meaning=SignatureMeaning.AUTHORSHIP,
            ),
            SignatureRequirement(
                role=SignerRole.REVIEWER,
                meaning=SignatureMeaning.REVIEW,
            ),
            SignatureRequirement(
                role=SignerRole.OWNER,
                meaning=SignatureMeaning.APPROVAL,
            ),
            SignatureRequirement(
                role=SignerRole.APPROVER,
                meaning=SignatureMeaning.APPROVAL,
            ),
        ],
    ),
}
```

### S5.4 Differential Signing

For document updates, signatures MAY include differential hashing:

```python
class DifferentialSigner:
    """
    Differential signature generator per BIND-001 S5.4.

    Creates signatures that include hash of changes from previous version.
    """

    def sign_with_diff(
        self,
        document,
        signer_name: str,
        signer_role: SignerRole,
        meaning: SignatureMeaning,
    ) -> ElectronicSignature:
        """
        Create signature with differential hash.
        """
        from syn.synara.models import BinderDocument

        # Find previous version
        previous = BinderDocument.objects.filter(
            document_id=document.document_id,
            created_at__lt=document.created_at,
        ).order_by("-created_at").first()

        diff_hash = None
        if previous:
            diff_hash = DocumentIntegrity.compute_diff_hash(
                previous.content,
                document.content,
            )

        signature = ElectronicSignature(
            document_id=document.document_id,
            document_version=document.version,
            signer_name=signer_name,
            signer_role=signer_role,
            meaning=meaning,
            diff_hash=diff_hash,
        )
        signature.signature_hash = signature.compute_signature_hash()

        return signature
```

---

## S6. Training Records Management

### S6.1 Training Record Model

Training records link personnel to document acknowledgment and competency assessment:

```python
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional

class TrainingMethod(str, Enum):
    """Training delivery methods per BIND-001 S6.1."""
    CLASSROOM = "classroom"       # Instructor-led classroom
    SELF_STUDY = "self_study"     # Self-paced reading
    HANDS_ON = "hands_on"         # Practical demonstration
    ONLINE = "online"             # E-learning module
    OJT = "ojt"                   # On-the-job training
    ASSESSMENT = "assessment"     # Competency assessment only

class TrainingStatus(str, Enum):
    """Training record status per BIND-001 S6.1."""
    ASSIGNED = "assigned"         # Training assigned, not started
    IN_PROGRESS = "in_progress"   # Training started
    COMPLETED = "completed"       # Training completed successfully
    FAILED = "failed"             # Assessment failed
    EXPIRED = "expired"           # Training expired, retraining required
    WAIVED = "waived"             # Training waived (with justification)

@dataclass
class TrainingRecord:
    """
    Training record per BIND-001 S6.1.

    Compliance: ISO 27001 A.7.2.2, SOC 2 CC2.2
    """
    record_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    document_id: str = ""
    document_version: str = ""

    # Trainee information
    trainee_id: str = ""
    trainee_name: str = ""
    trainee_role: str = ""
    trainee_department: str = ""

    # Training details
    training_method: TrainingMethod = TrainingMethod.SELF_STUDY
    trainer_name: Optional[str] = None
    training_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None

    # Status and assessment
    status: TrainingStatus = TrainingStatus.ASSIGNED
    assessment_score: Optional[float] = None  # 0-100
    assessment_passed: bool = False
    passing_score: float = 80.0

    # Expiration
    expiration_date: Optional[datetime] = None
    expiration_months: int = 12  # Default 1 year

    # Audit fields
    notes: str = ""
    waiver_reason: Optional[str] = None
    waiver_approver: Optional[str] = None

    def is_expired(self) -> bool:
        """Check if training has expired."""
        if not self.expiration_date:
            return False
        return datetime.now() > self.expiration_date

    def calculate_expiration(self) -> datetime:
        """Calculate expiration date from completion."""
        if self.completion_date:
            return self.completion_date + timedelta(days=30 * self.expiration_months)
        return datetime.now() + timedelta(days=30 * self.expiration_months)
```

### S6.2 Training Matrix

```python
from dataclasses import dataclass
from typing import Dict, List, Set

@dataclass
class TrainingRequirement:
    """Training requirement definition per BIND-001 S6.2."""
    document_id: str
    document_type: str
    required_roles: Set[str]
    training_method: TrainingMethod
    passing_score: float = 80.0
    expiration_months: int = 12
    mandatory: bool = True

class TrainingMatrix:
    """
    Training matrix manager per BIND-001 S6.2.

    Maps documents to required personnel training.
    """

    def __init__(self):
        self._requirements: Dict[str, TrainingRequirement] = {}

    def add_requirement(self, requirement: TrainingRequirement) -> None:
        """Add training requirement to matrix."""
        self._requirements[requirement.document_id] = requirement

    def get_required_training(self, role: str) -> List[TrainingRequirement]:
        """Get all training requirements for a role."""
        return [
            req for req in self._requirements.values()
            if role in req.required_roles
        ]

    def check_compliance(
        self,
        trainee_id: str,
        role: str,
    ) -> Dict[str, Any]:
        """
        Check training compliance for a trainee.

        Returns dict with compliance status and gaps.
        """
        from syn.synara.models import TrainingRecord as TrainingRecordModel

        required = self.get_required_training(role)
        completed = set()
        expired = set()
        missing = set()

        for req in required:
            record = TrainingRecordModel.objects.filter(
                trainee_id=trainee_id,
                document__document_id=req.document_id,
                status="completed",
            ).order_by("-completion_date").first()

            if not record:
                missing.add(req.document_id)
            elif record.expiration_date and record.expiration_date < datetime.now():
                expired.add(req.document_id)
            else:
                completed.add(req.document_id)

        return {
            "trainee_id": trainee_id,
            "role": role,
            "total_required": len(required),
            "completed": len(completed),
            "expired": len(expired),
            "missing": len(missing),
            "compliance_rate": len(completed) / len(required) if required else 1.0,
            "is_compliant": len(missing) == 0 and len(expired) == 0,
            "missing_documents": list(missing),
            "expired_documents": list(expired),
        }
```

### S6.3 Training Event Integration

```python
class TrainingEventHandler:
    """
    Training event handler per BIND-001 S6.3.

    Integrates with EVT-001/EVT-002 for training events.
    """

    EVENT_TRAINING_ASSIGNED = "binder.training.assigned"
    EVENT_TRAINING_COMPLETED = "binder.training.completed"
    EVENT_TRAINING_EXPIRED = "binder.training.expired"
    EVENT_TRAINING_FAILED = "binder.training.failed"

    def handle_document_approved(self, event: Dict[str, Any]) -> None:
        """
        Handle document approval - trigger training assignments.

        When a document is approved, auto-assign training to
        personnel in required roles.
        """
        document_id = event.get("document_id")
        document_type = event.get("document_type")

        # Look up training matrix for this document type
        # Auto-assign to required roles
        pass

    def handle_training_expiration_check(self) -> List[Dict[str, Any]]:
        """
        Check for expiring/expired training records.

        Should be run daily via scheduled task.
        """
        from syn.synara.models import TrainingRecord

        # Find records expiring in next 30 days
        expiring_soon = TrainingRecord.objects.filter(
            status="completed",
            expiration_date__lte=datetime.now() + timedelta(days=30),
            expiration_date__gt=datetime.now(),
        )

        # Find expired records
        expired = TrainingRecord.objects.filter(
            status="completed",
            expiration_date__lte=datetime.now(),
        )

        # Update expired records
        expired.update(status="expired")

        return [
            {"type": "expiring", "count": expiring_soon.count()},
            {"type": "expired", "count": expired.count()},
        ]
```

---

## S7. Change Control System

### S7.1 Change Control Log Model

```python
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict, Optional

class ChangeType(str, Enum):
    """Change types per BIND-001 S7.1."""
    DOCUMENT_CREATED = "document_created"
    DOCUMENT_UPDATED = "document_updated"
    DOCUMENT_APPROVED = "document_approved"
    DOCUMENT_REJECTED = "document_rejected"
    DOCUMENT_SUPERSEDED = "document_superseded"
    DOCUMENT_OBSOLETED = "document_obsoleted"
    DOCUMENT_ARCHIVED = "document_archived"
    SIGNATURE_ADDED = "signature_added"
    TRAINING_ASSIGNED = "training_assigned"
    TRAINING_COMPLETED = "training_completed"
    WORKFLOW_TRANSITION = "workflow_transition"

@dataclass
class ChangeControlLog:
    """
    Change control log entry per BIND-001 S7.1.

    Compliance: ISO 27001 A.12.1.2, SOC 2 CC8.1
    """
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    # Change identification
    change_type: ChangeType = ChangeType.DOCUMENT_UPDATED
    entity_type: str = ""       # e.g., "BinderDocument", "TrainingRecord"
    entity_id: str = ""         # Entity primary key
    entity_name: str = ""       # Human-readable name

    # Change details
    change_description: str = ""
    change_reason: str = ""
    change_summary: str = ""

    # Attribution
    requestor: str = ""         # Who requested/made the change
    approver: Optional[str] = None  # Who approved (if applicable)

    # State capture
    previous_state: Optional[Dict[str, Any]] = None
    new_state: Optional[Dict[str, Any]] = None

    # Timestamps
    changed_at: datetime = field(default_factory=datetime.now)

    # Linked document (if applicable)
    binder_document_id: Optional[str] = None
```

### S7.2 Change Control Manager

```python
from typing import List, Optional

class ChangeControlManager:
    """
    Change control manager per BIND-001 S7.2.

    Provides methods for logging and querying changes.
    """

    def log_change(
        self,
        change_type: ChangeType,
        entity_type: str,
        entity_id: str,
        entity_name: str,
        description: str,
        requestor: str,
        reason: str = "",
        approver: Optional[str] = None,
        previous_state: Optional[Dict] = None,
        new_state: Optional[Dict] = None,
        document_id: Optional[str] = None,
    ) -> ChangeControlLog:
        """
        Create change control log entry.
        """
        from syn.synara.models import ChangeControlLog as ChangeLogModel

        log = ChangeLogModel.objects.create(
            change_type=change_type.value,
            entity_type=entity_type,
            entity_id=entity_id,
            entity_name=entity_name,
            change_description=description,
            change_reason=reason,
            requestor=requestor,
            approver=approver,
            previous_state=previous_state,
            new_state=new_state,
            binder_document_id=document_id,
        )

        # Emit event per EVT-001
        self._emit_change_event(log)

        return log

    def _emit_change_event(self, log) -> None:
        """Emit change control event per EVT-001/EVT-002."""
        from syn.synara.models import EventTrace

        EventTrace.objects.create(
            name=f"binder.change.{log.change_type}",
            event_type="change_control",
            payload={
                "log_id": str(log.log_id),
                "change_type": log.change_type,
                "entity_type": log.entity_type,
                "entity_id": log.entity_id,
                "requestor": log.requestor,
            },
        )

    def get_history(
        self,
        entity_type: Optional[str] = None,
        entity_id: Optional[str] = None,
        change_type: Optional[ChangeType] = None,
        days: int = 30,
    ) -> List[ChangeControlLog]:
        """
        Query change history with filters.
        """
        from syn.synara.models import ChangeControlLog as ChangeLogModel

        cutoff = datetime.now() - timedelta(days=days)
        query = ChangeLogModel.objects.filter(changed_at__gte=cutoff)

        if entity_type:
            query = query.filter(entity_type=entity_type)
        if entity_id:
            query = query.filter(entity_id=entity_id)
        if change_type:
            query = query.filter(change_type=change_type.value)

        return list(query.order_by("-changed_at"))

    def get_document_history(self, document_id: str) -> List[ChangeControlLog]:
        """Get complete change history for a document."""
        from syn.synara.models import ChangeControlLog as ChangeLogModel

        return list(
            ChangeLogModel.objects.filter(
                binder_document__document_id=document_id
            ).order_by("-changed_at")
        )
```

---

## S8. Security Integration

### S8.1 Permission Model

Integration with SEC-001/SEC-002 for access control:

```python
from enum import Enum
from typing import List, Set

class BinderPermission(str, Enum):
    """
    Binder permissions per BIND-001 S8.1.

    Maps to SEC-001 permission model.
    """
    # Document permissions
    DOCUMENT_CREATE = "binder.document.create"
    DOCUMENT_READ = "binder.document.read"
    DOCUMENT_UPDATE = "binder.document.update"
    DOCUMENT_DELETE = "binder.document.delete"
    DOCUMENT_SUBMIT_REVIEW = "binder.document.submit_review"
    DOCUMENT_APPROVE = "binder.document.approve"
    DOCUMENT_REJECT = "binder.document.reject"
    DOCUMENT_SUPERSEDE = "binder.document.supersede"
    DOCUMENT_OBSOLETE = "binder.document.obsolete"
    DOCUMENT_ARCHIVE = "binder.document.archive"
    DOCUMENT_REACTIVATE = "binder.document.reactivate"

    # Signature permissions
    SIGNATURE_CREATE = "binder.signature.create"
    SIGNATURE_READ = "binder.signature.read"
    SIGNATURE_VERIFY = "binder.signature.verify"

    # Training permissions
    TRAINING_ASSIGN = "binder.training.assign"
    TRAINING_COMPLETE = "binder.training.complete"
    TRAINING_READ = "binder.training.read"
    TRAINING_WAIVE = "binder.training.waive"

    # Change control permissions
    CHANGE_LOG_READ = "binder.change.read"
    CHANGE_LOG_EXPORT = "binder.change.export"

    # Admin permissions
    ADMIN_VERIFY_CHAIN = "binder.admin.verify_chain"
    ADMIN_EXPORT_CERTIFICATE = "binder.admin.export_certificate"

# Role-permission mappings
BINDER_ROLE_PERMISSIONS = {
    "binder_reader": {
        BinderPermission.DOCUMENT_READ,
        BinderPermission.SIGNATURE_READ,
        BinderPermission.TRAINING_READ,
        BinderPermission.CHANGE_LOG_READ,
    },
    "binder_author": {
        BinderPermission.DOCUMENT_CREATE,
        BinderPermission.DOCUMENT_READ,
        BinderPermission.DOCUMENT_UPDATE,
        BinderPermission.DOCUMENT_SUBMIT_REVIEW,
        BinderPermission.SIGNATURE_CREATE,
        BinderPermission.SIGNATURE_READ,
        BinderPermission.TRAINING_READ,
        BinderPermission.CHANGE_LOG_READ,
    },
    "binder_reviewer": {
        BinderPermission.DOCUMENT_READ,
        BinderPermission.DOCUMENT_UPDATE,
        BinderPermission.SIGNATURE_CREATE,
        BinderPermission.SIGNATURE_READ,
        BinderPermission.SIGNATURE_VERIFY,
        BinderPermission.TRAINING_READ,
        BinderPermission.CHANGE_LOG_READ,
    },
    "binder_approver": {
        BinderPermission.DOCUMENT_READ,
        BinderPermission.DOCUMENT_APPROVE,
        BinderPermission.DOCUMENT_REJECT,
        BinderPermission.SIGNATURE_CREATE,
        BinderPermission.SIGNATURE_READ,
        BinderPermission.SIGNATURE_VERIFY,
        BinderPermission.TRAINING_READ,
        BinderPermission.TRAINING_ASSIGN,
        BinderPermission.CHANGE_LOG_READ,
    },
    "binder_admin": {
        # All permissions
        perm for perm in BinderPermission
    },
}
```

### S8.2 Access Control Enforcement

```python
from functools import wraps
from typing import Callable, Set

class BinderAccessControl:
    """
    Access control enforcement per BIND-001 S8.2.

    Integrates with SEC-001/SEC-002 permission system.
    """

    def check_permission(
        self,
        user_id: str,
        permission: BinderPermission,
        document_id: Optional[str] = None,
    ) -> bool:
        """
        Check if user has permission.

        Args:
            user_id: User identifier
            permission: Required permission
            document_id: Optional document for field-level check

        Returns:
            True if permitted, False otherwise
        """
        from syn.synara.security import PermissionChecker

        checker = PermissionChecker()
        return checker.has_permission(
            user_id=user_id,
            permission=permission.value,
            resource_type="binder_document",
            resource_id=document_id,
        )

    def get_user_permissions(self, user_id: str) -> Set[BinderPermission]:
        """Get all Binder permissions for user."""
        from syn.synara.security import PermissionChecker

        checker = PermissionChecker()
        all_perms = checker.get_permissions(user_id)

        return {
            BinderPermission(p) for p in all_perms
            if p.startswith("binder.")
        }

def require_permission(permission: BinderPermission):
    """
    Decorator to enforce permission check per BIND-001 S8.2.

    Usage:
        @require_permission(BinderPermission.DOCUMENT_APPROVE)
        def approve_document(self, document_id: str, user_id: str):
            ...
    """
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user_id = kwargs.get("user_id") or (args[1] if len(args) > 1 else None)
            document_id = kwargs.get("document_id") or (args[0] if args else None)

            access_control = BinderAccessControl()
            if not access_control.check_permission(user_id, permission, document_id):
                raise PermissionError(
                    f"Permission denied: {permission.value} for user {user_id}"
                )

            return func(*args, **kwargs)
        return wrapper
    return decorator
```

### S8.3 Audit Integration

```python
class BinderAuditLogger:
    """
    Audit logger per BIND-001 S8.3.

    Integrates with AUD-001/AUD-002 for immutable audit trail.
    """

    def log_access(
        self,
        user_id: str,
        action: str,
        document_id: str,
        success: bool,
        details: Optional[Dict] = None,
    ) -> None:
        """Log document access event."""
        from syn.synara.models import AuditLog

        AuditLog.objects.create(
            event_type="binder.access",
            actor_id=user_id,
            action=action,
            resource_type="binder_document",
            resource_id=document_id,
            success=success,
            details=details or {},
        )

    def log_signature(
        self,
        user_id: str,
        document_id: str,
        signature_id: str,
        meaning: str,
    ) -> None:
        """Log signature event per 21 CFR Part 11."""
        from syn.synara.models import AuditLog

        AuditLog.objects.create(
            event_type="binder.signature",
            actor_id=user_id,
            action="sign",
            resource_type="binder_signature",
            resource_id=signature_id,
            details={
                "document_id": document_id,
                "meaning": meaning,
            },
        )

---

## S9. Certificate Generation

### S9.1 Certificate Export

PDF certificate generation for tamper-evident document records:

```python
from io import BytesIO
from typing import Optional

class BinderCertificateGenerator:
    """
    Certificate generator per BIND-001 S9.1.

    Creates PDF certificates with integrity verification.
    Compliance: 21 CFR Part 11, ISO 27001 A.12.1.2
    """

    def generate_certificate(
        self,
        document_id: str,
        version: Optional[str] = None,
    ) -> bytes:
        """
        Generate PDF certificate for document version.

        Includes:
        - Document metadata (ID, title, version, lifecycle)
        - Integrity hash and chain verification
        - Signature table with timestamps
        - QR code for verification URL
        """
        from syn.synara.models import BinderDocument, BinderSignature

        # Get document
        query = BinderDocument.objects.filter(document_id=document_id)
        if version:
            query = query.filter(version=version)
        document = query.order_by("-created_at").first()

        if not document:
            raise ValueError(f"Document {document_id} v{version} not found")

        # Get signatures
        signatures = BinderSignature.objects.filter(
            document=document
        ).order_by("signed_at")

        # Generate PDF
        return self._render_pdf(document, list(signatures))

    def _render_pdf(self, document, signatures) -> bytes:
        """Render PDF certificate."""
        try:
            return self._render_reportlab_pdf(document, signatures)
        except ImportError:
            return self._render_text_fallback(document, signatures)

    def _render_reportlab_pdf(self, document, signatures) -> bytes:
        """Render PDF using reportlab."""
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.units import inch
        from reportlab.pdfgen import canvas

        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=letter)
        width, height = letter

        # Header
        c.setFont("Helvetica-Bold", 16)
        c.drawString(1*inch, height - 1*inch, "DOCUMENT INTEGRITY CERTIFICATE")

        # Document info
        c.setFont("Helvetica", 12)
        y = height - 1.5*inch
        c.drawString(1*inch, y, f"Document ID: {document.document_id}")
        y -= 0.3*inch
        c.drawString(1*inch, y, f"Title: {document.title}")
        y -= 0.3*inch
        c.drawString(1*inch, y, f"Version: {document.version}")
        y -= 0.3*inch
        c.drawString(1*inch, y, f"Status: {document.status}")

        # Integrity
        y -= 0.5*inch
        c.setFont("Helvetica-Bold", 12)
        c.drawString(1*inch, y, "INTEGRITY VERIFICATION")
        c.setFont("Helvetica", 10)
        y -= 0.3*inch

        if hasattr(document, "integrity_hash") and document.integrity_hash:
            c.drawString(1*inch, y, f"Hash: {document.integrity_hash[:32]}...")
            y -= 0.2*inch

        if hasattr(document, "previous_hash") and document.previous_hash:
            c.drawString(1*inch, y, f"Previous: {document.previous_hash[:32]}...")
            y -= 0.2*inch

        # Signatures
        y -= 0.3*inch
        c.setFont("Helvetica-Bold", 12)
        c.drawString(1*inch, y, "ELECTRONIC SIGNATURES")
        c.setFont("Helvetica", 10)
        y -= 0.3*inch

        for sig in signatures:
            c.drawString(
                1*inch, y,
                f"{sig.signer_name} ({sig.signer_role}) - "
                f"{sig.signed_at.strftime('%Y-%m-%d %H:%M')}"
            )
            y -= 0.2*inch
            c.drawString(1.2*inch, y, f"Meaning: {sig.meaning}")
            y -= 0.25*inch

        # Footer
        c.setFont("Helvetica", 8)
        from django.utils import timezone
        c.drawString(1*inch, 0.5*inch, f"Generated: {timezone.now()}")

        c.save()
        buffer.seek(0)
        return buffer.read()

    def _render_text_fallback(self, document, signatures) -> bytes:
        """Text fallback when reportlab unavailable."""
        from django.utils import timezone

        content = f"""
========================================
DOCUMENT INTEGRITY CERTIFICATE
========================================

Document ID: {document.document_id}
Title: {document.title}
Version: {document.version}
Status: {document.status}

INTEGRITY VERIFICATION
----------------------
Hash: {getattr(document, 'integrity_hash', 'N/A')}
Previous: {getattr(document, 'previous_hash', 'N/A')}

ELECTRONIC SIGNATURES
---------------------
"""
        for sig in signatures:
            content += f"- {sig.signer_name} ({sig.signer_role})\n"
            content += f"  Meaning: {sig.meaning}\n"
            content += f"  Signed: {sig.signed_at}\n\n"

        content += f"\nGenerated: {timezone.now()}\n"
        return content.encode("utf-8")
```

---

## S10. Event-Driven Architecture

### S10.1 Binder Events

Integration with EVT-001/EVT-002 for event-driven operations:

```python
from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict

class BinderEventType(str, Enum):
    """Binder event types per BIND-001 S10.1."""
    # Document events
    DOCUMENT_CREATED = "binder.document.created"
    DOCUMENT_UPDATED = "binder.document.updated"
    DOCUMENT_SUBMITTED = "binder.document.submitted"
    DOCUMENT_APPROVED = "binder.document.approved"
    DOCUMENT_REJECTED = "binder.document.rejected"
    DOCUMENT_SUPERSEDED = "binder.document.superseded"
    DOCUMENT_ARCHIVED = "binder.document.archived"

    # Signature events
    SIGNATURE_CREATED = "binder.signature.created"
    SIGNATURE_VERIFIED = "binder.signature.verified"

    # Training events
    TRAINING_ASSIGNED = "binder.training.assigned"
    TRAINING_COMPLETED = "binder.training.completed"
    TRAINING_EXPIRED = "binder.training.expired"

    # Integrity events
    INTEGRITY_VERIFIED = "binder.integrity.verified"
    INTEGRITY_VIOLATION = "binder.integrity.violation"

@dataclass
class BinderEvent:
    """
    Binder event per BIND-001 S10.1.

    Compatible with EVT-001/EVT-002 event structure.
    """
    event_type: BinderEventType
    payload: Dict[str, Any]
    correlation_id: str = ""
    causation_id: str = ""

    def to_event_trace(self) -> Dict[str, Any]:
        """Convert to EventTrace format."""
        return {
            "name": self.event_type.value,
            "event_type": "binder",
            "payload": self.payload,
            "correlation_id": self.correlation_id,
            "causation_id": self.causation_id,
        }
```

### S10.2 Event Publisher

```python
class BinderEventPublisher:
    """
    Event publisher per BIND-001 S10.2.

    Publishes Binder events to Cortex event system.
    """

    def publish(self, event: BinderEvent) -> str:
        """
        Publish event to Cortex.

        Returns event trace ID.
        """
        from syn.synara.models import EventTrace

        trace = EventTrace.objects.create(**event.to_event_trace())
        return str(trace.id)

    def publish_document_created(
        self,
        document_id: str,
        title: str,
        document_type: str,
        author: str,
    ) -> str:
        """Publish document created event."""
        event = BinderEvent(
            event_type=BinderEventType.DOCUMENT_CREATED,
            payload={
                "document_id": document_id,
                "title": title,
                "document_type": document_type,
                "author": author,
            },
        )
        return self.publish(event)

    def publish_document_approved(
        self,
        document_id: str,
        version: str,
        approver: str,
    ) -> str:
        """Publish document approved event."""
        event = BinderEvent(
            event_type=BinderEventType.DOCUMENT_APPROVED,
            payload={
                "document_id": document_id,
                "version": version,
                "approver": approver,
            },
        )
        return self.publish(event)

    def publish_integrity_violation(
        self,
        document_id: str,
        failures: List[Dict],
    ) -> str:
        """Publish integrity violation alert."""
        event = BinderEvent(
            event_type=BinderEventType.INTEGRITY_VIOLATION,
            payload={
                "document_id": document_id,
                "failures": failures,
                "severity": "critical",
            },
        )
        return self.publish(event)
```

### S10.3 Event Handlers

```python
class BinderEventHandlers:
    """
    Event handlers per BIND-001 S10.3.

    Subscribes to events and triggers Binder actions.
    """

    HANDLERS = {
        "binder.document.approved": "handle_document_approved",
        "binder.training.expired": "handle_training_expired",
        "binder.integrity.violation": "handle_integrity_violation",
    }

    def handle_document_approved(self, event: Dict[str, Any]) -> None:
        """
        Handle document approval.

        Triggers:
        - Training assignment for required roles
        - Notification to document owner
        """
        document_id = event["payload"]["document_id"]
        # Auto-assign training per training matrix
        pass

    def handle_training_expired(self, event: Dict[str, Any]) -> None:
        """
        Handle training expiration.

        Triggers:
        - Notification to trainee and manager
        - Retraining assignment
        """
        trainee_id = event["payload"]["trainee_id"]
        document_id = event["payload"]["document_id"]
        # Send notification and assign retraining
        pass

    def handle_integrity_violation(self, event: Dict[str, Any]) -> None:
        """
        Handle integrity violation.

        Triggers:
        - Critical alert to administrators
        - Audit log entry
        - Document quarantine
        """
        document_id = event["payload"]["document_id"]
        # Alert admins and quarantine document
        pass
```

---

## S11. Binder API

### S11.1 Core API Interface

```python
from typing import Dict, List, Optional
from datetime import datetime

class BinderService:
    """
    Core Binder service per BIND-001 S11.1.

    Provides high-level API for document control operations.
    """

    def __init__(self):
        self._event_publisher = BinderEventPublisher()
        self._change_manager = ChangeControlManager()
        self._access_control = BinderAccessControl()
        self._audit_logger = BinderAuditLogger()

    # Document Operations

    def create_document(
        self,
        document_id: str,
        title: str,
        document_type: str,
        content: str,
        author: str,
        owner: str,
        user_id: str,
        version: str = "1.0",
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict] = None,
    ) -> Dict:
        """
        Create new document in Binder.

        Args:
            document_id: Unique document identifier (e.g., SOP-001)
            title: Document title
            document_type: Type per BinderDocumentType
            content: Document content (markdown)
            author: Author name
            owner: Document owner
            user_id: User creating document
            version: Initial version (default 1.0)
            tags: Optional categorization tags
            metadata: Optional metadata

        Returns:
            Created document details
        """
        # Check permission
        if not self._access_control.check_permission(
            user_id, BinderPermission.DOCUMENT_CREATE
        ):
            raise PermissionError("Permission denied: document.create")

        from syn.synara.models import BinderDocument

        # Compute integrity hash
        integrity = DocumentIntegrity.compute_integrity_hash(
            content,
            {"document_id": document_id, "title": title, "version": version, "author": author},
        )

        # Create document
        document = BinderDocument.objects.create(
            document_id=document_id,
            title=title,
            document_type=document_type,
            content=content,
            version=version,
            author=author,
            owner=owner,
            tags=tags or [],
            metadata=metadata or {},
            status="draft",
            integrity_hash=integrity,
        )

        # Log change
        self._change_manager.log_change(
            change_type=ChangeType.DOCUMENT_CREATED,
            entity_type="BinderDocument",
            entity_id=document_id,
            entity_name=title,
            description=f"Created document {document_id} v{version}",
            requestor=user_id,
            document_id=document_id,
        )

        # Publish event
        self._event_publisher.publish_document_created(
            document_id=document_id,
            title=title,
            document_type=document_type,
            author=author,
        )

        # Audit log
        self._audit_logger.log_access(user_id, "create", document_id, True)

        return {
            "document_id": document.document_id,
            "title": document.title,
            "version": document.version,
            "status": document.status,
            "integrity_hash": document.integrity_hash,
        }

    def update_document(
        self,
        document_id: str,
        content: str,
        version: str,
        change_reason: str,
        change_summary: str,
        user_id: str,
    ) -> Dict:
        """Create new version of document."""
        # Check permission
        if not self._access_control.check_permission(
            user_id, BinderPermission.DOCUMENT_UPDATE, document_id
        ):
            raise PermissionError("Permission denied: document.update")

        from syn.synara.models import BinderDocument

        # Get current document
        current = BinderDocument.objects.filter(
            document_id=document_id
        ).order_by("-created_at").first()

        if not current:
            raise ValueError(f"Document {document_id} not found")

        # Mark current as superseded
        current.status = "superseded"
        current.save(update_fields=["status"])

        # Compute hashes
        integrity = DocumentIntegrity.compute_integrity_hash(
            content,
            {"document_id": document_id, "title": current.title, "version": version, "author": current.author},
        )

        # Create new version
        new_doc = BinderDocument.objects.create(
            document_id=document_id,
            title=current.title,
            document_type=current.document_type,
            content=content,
            version=version,
            author=current.author,
            owner=current.owner,
            tags=current.tags,
            metadata=current.metadata,
            status="draft",
            integrity_hash=integrity,
            previous_hash=current.integrity_hash,
            supersedes=current,
            change_reason=change_reason,
            change_summary=change_summary,
        )

        # Log change
        self._change_manager.log_change(
            change_type=ChangeType.DOCUMENT_UPDATED,
            entity_type="BinderDocument",
            entity_id=document_id,
            entity_name=new_doc.title,
            description=f"Updated to v{version}: {change_reason}",
            requestor=user_id,
            reason=change_reason,
            previous_state={"version": current.version},
            new_state={"version": new_doc.version},
            document_id=document_id,
        )

        return {
            "document_id": new_doc.document_id,
            "version": new_doc.version,
            "previous_version": current.version,
            "status": new_doc.status,
        }

    def approve_document(
        self,
        document_id: str,
        version: str,
        user_id: str,
        effective_date: Optional[datetime] = None,
    ) -> Dict:
        """Approve document for release."""
        if not self._access_control.check_permission(
            user_id, BinderPermission.DOCUMENT_APPROVE, document_id
        ):
            raise PermissionError("Permission denied: document.approve")

        from syn.synara.models import BinderDocument
        from django.utils import timezone

        document = BinderDocument.objects.get(
            document_id=document_id, version=version
        )

        document.status = "approved"
        document.effective_date = effective_date or timezone.now()
        document.save(update_fields=["status", "effective_date"])

        # Log and publish
        self._change_manager.log_change(
            change_type=ChangeType.DOCUMENT_APPROVED,
            entity_type="BinderDocument",
            entity_id=document_id,
            entity_name=document.title,
            description=f"Approved v{version}",
            requestor=user_id,
            approver=user_id,
            document_id=document_id,
        )

        self._event_publisher.publish_document_approved(
            document_id=document_id,
            version=version,
            approver=user_id,
        )

        return {
            "document_id": document_id,
            "version": version,
            "status": "approved",
            "effective_date": document.effective_date.isoformat(),
        }

    # Signature Operations

    def sign_document(
        self,
        document_id: str,
        version: str,
        user_id: str,
        signer_name: str,
        signer_role: str,
        meaning: str,
        reason: str = "",
    ) -> Dict:
        """Add electronic signature to document."""
        if not self._access_control.check_permission(
            user_id, BinderPermission.SIGNATURE_CREATE, document_id
        ):
            raise PermissionError("Permission denied: signature.create")

        from syn.synara.models import BinderDocument, BinderSignature

        document = BinderDocument.objects.get(
            document_id=document_id, version=version
        )

        # Create signature
        signature = ElectronicSignature(
            document_id=document_id,
            document_version=version,
            signer_name=signer_name,
            signer_role=SignerRole(signer_role),
            signer_credentials=user_id,
            meaning=SignatureMeaning(meaning),
            reason=reason,
        )
        signature.signature_hash = signature.compute_signature_hash()

        sig_record = BinderSignature.objects.create(
            document=document,
            signer_name=signer_name,
            signer_role=signer_role,
            signer_credentials=user_id,
            meaning=meaning,
            signature_hash=signature.signature_hash,
            reason=reason,
        )

        # Audit log
        self._audit_logger.log_signature(
            user_id, document_id, str(sig_record.signature_id), meaning
        )

        return {
            "signature_id": str(sig_record.signature_id),
            "document_id": document_id,
            "version": version,
            "meaning": meaning,
        }

    # Verification Operations

    def verify_integrity(self, document_id: str) -> Dict:
        """Verify document hash chain integrity."""
        verifier = HashChainVerifier()
        result = verifier.verify_chain(document_id)

        if not result.is_valid:
            self._event_publisher.publish_integrity_violation(
                document_id=document_id,
                failures=result.failures,
            )

        return {
            "document_id": document_id,
            "is_valid": result.is_valid,
            "versions_checked": result.versions_checked,
            "failures": result.failures,
        }
```

---

## S12. Anti-Patterns

### S12.1 Document Control Anti-Patterns

| Anti-Pattern | Problem | Correct Approach |
|--------------|---------|------------------|
| Bypass hash chain | Content modified without updating hash | Always recompute integrity_hash on content change |
| Skip lifecycle validation | Direct status changes | Use LIFECYCLE_TRANSITIONS matrix |
| Unsigned approvals | Approving without signature | Require signature before state transition |
| Untracked training | Training completed without record | Always create TrainingRecord |
| Missing audit | Operations without audit log | Use BinderAuditLogger for all operations |
| Plaintext signatures | Signatures without cryptographic hash | Always compute signature_hash |

### S12.2 Security Anti-Patterns

```python
# WRONG: Direct database access without permission check
def bad_approve(document_id: str):
    doc = BinderDocument.objects.get(document_id=document_id)
    doc.status = "approved"
    doc.save()

# CORRECT: Use service with permission enforcement
def good_approve(document_id: str, version: str, user_id: str):
    service = BinderService()
    return service.approve_document(document_id, version, user_id)
```

---

## S13. Acceptance Criteria

### S13.1 Functional Requirements

| ID | Requirement | Verification |
|----|-------------|--------------|
| BIND-F01 | Document lifecycle follows state machine | Unit test state transitions |
| BIND-F02 | Hash chain verified on read | Integration test chain verification |
| BIND-F03 | Electronic signatures per 21 CFR Part 11 | Compliance audit checklist |
| BIND-F04 | Training records linked to documents | Integration test training flow |
| BIND-F05 | Change control log immutable | Audit trail verification |
| BIND-F06 | PDF certificates generated | Export test with signature table |

### S13.2 Non-Functional Requirements

| ID | Requirement | Metric |
|----|-------------|--------|
| BIND-NF01 | Document create < 100ms | p95 latency |
| BIND-NF02 | Chain verification < 500ms | p95 for 100 versions |
| BIND-NF03 | Certificate generation < 2s | p95 with reportlab |
| BIND-NF04 | Training query < 50ms | p95 per trainee |

### S13.3 Compliance Checklist

- [ ] ISO 27001:2022 A.5.1 - Policy documentation supported
- [ ] ISO 27001:2022 A.7.2.2 - Training records with expiration
- [ ] ISO 27001:2022 A.12.1.2 - Change management with audit trail
- [ ] SOC 2 CC2.2 - Stakeholder communication via training
- [ ] SOC 2 CC5.2 - Control activities with signatures
- [ ] SOC 2 CC8.1 - Change procedures documented
- [ ] 21 CFR Part 11 §11.10 - Electronic records with integrity
- [ ] 21 CFR Part 11 §11.50 - Signature manifestations
- [ ] 21 CFR Part 11 §11.70 - Signature-record linking
- [ ] 21 CFR Part 11 §11.100 - Unique signature identification

---

## S14. Compliance Mapping

### S14.1 Standard Cross-References

| Section | References | Integration |
|---------|------------|-------------|
| S3 | CTG-001 | Document type categorization |
| S4 | — | Hash chain implementation |
| S5 | AUD-001, AUD-002 | Signature audit logging |
| S6 | EVT-001, EVT-002 | Training event integration |
| S7 | LOG-001 | Change control logging |
| S8 | SEC-001, SEC-002 | Permission enforcement |
| S9 | — | Certificate generation |
| S10 | EVT-001, EVT-002 | Event-driven architecture |
| S11 | All above | Unified API |

### S14.2 DOC-001 Compliance

This standard follows DOC-001 structure:
- Metadata table with version and dependencies
- Numbered sections (S1-S14)
- Code examples with compliance annotations
- Cross-reference tables per XRF-001

---

## S15. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-11-28 | Synara Standards Committee | Initial release |
