from enum import Enum
from pydantic import BaseModel

class TicketCategory(str, Enum):
    TECHNICAL_SUPPORT = "TECHNICAL_SUPPORT"
    BILLING = "BILLING"
    ACCOUNT = "ACCOUNT"
    GENERAL_INQUIRY = "GENERAL_INQUIRY"
    OTHER = "OTHER"


class TicketPriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class TicketClassification(BaseModel):
    category: TicketCategory
    priority: TicketPriority
    summary: str
    requires_human_review: bool
