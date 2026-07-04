from dataclasses import dataclass, field
from typing import Any


@dataclass
class WorkflowState:
    user_input: str = ""
    transaction_type: str = ""
    extracted_info: dict[str, Any] = field(default_factory=dict)
    form_data: dict[str, Any] = field(default_factory=dict)
    document_path: str = ""
    approval_status: str = "pending"
    current_user: dict[str, Any] = field(default_factory=dict)
