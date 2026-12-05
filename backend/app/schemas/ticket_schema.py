from pydantic import BaseModel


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
