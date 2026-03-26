from typing import List, Dict, Any  # Used for type hints (better readability & tooling support)
from dataclasses import dataclass, field  # Used to create structured classes easily


@dataclass
class EmailState:
    """
    Represents the state of your email processing system.

    This is typically used in workflows (like LangGraph or pipelines)
    to keep track of emails, processing steps, and metadata.
    """

    # List of all emails to process
    # Each email is expected to be a dictionary (e.g., {"subject": "...", "body": "..."} )
    emails: List[Dict[str, Any]] = field(default_factory=list)

    # Keeps track of processing history (logs, steps, actions taken)
    # Example: [{"step": "classified", "result": "urgent"}]
    history: List[Dict[str, Any]] = field(default_factory=list)

    # Stores additional information (flexible structure)
    # Example: {"user": "Prakhar", "processed_count": 10}
    metadata: Dict[str, Any] = field(default_factory=dict)

    # Represents the email currently being processed
    # Example: {"subject": "...", "body": "..."}
    current_email: Dict[str, Any] = field(default_factory=dict)
