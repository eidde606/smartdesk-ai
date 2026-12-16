from pydantic import BaseModel
from enum import StrEnum

from .ai_schema import TicketCategory, TicketPriority


class TicketCreate(BaseModel):
    customer_id: int
    description: str


class TicketData(BaseModel):
    customer_id: int
    description: str
    status: str
    category: TicketCategory | None = None
    priority: TicketPriority | None = None
    summary: str | None = None
    requires_human_review: bool = True


class TicketResponse(BaseModel):
    id: int
    customer_id: int
    description: str
    status: str
    category: TicketCategory | None = None
    priority: TicketPriority | None = None
    summary: str | None = None
    requires_human_review: bool = True


class TicketStatus(StrEnum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class TicketStatusUpdate(BaseModel):
    status: TicketStatus
