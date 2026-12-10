from pydantic import BaseModel
from enum import StrEnum


class TicketCreate(BaseModel):
    customer_id: int
    description: str


class TicketData(BaseModel):
    customer_id: int
    description: str
    status: str


class TicketResponse(BaseModel):
    id: int
    customer_id: int
    description: str
    status: str


class TicketStatus(StrEnum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class TicketStatusUpdate(BaseModel):
    status: TicketStatus
