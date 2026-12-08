from fastapi import APIRouter, Depends, HTTPException

from ..schemas.ticket_schema import TicketCreate, TicketResponse

from ..services.ticket_service import TicketService

from backend.app.api.dependencies import get_ticket_service

router = APIRouter()


@router.post("/tickets", status_code=201, response_model=TicketResponse)
def create_ticket(ticket: TicketCreate, service: TicketService = Depends(get_ticket_service)):
    return service.create_ticket(ticket)


@router.get("/tickets", response_model=list[TicketResponse])
def get_tickets(service: TicketService = Depends(get_ticket_service)):
    return service.get_all_tickets()


@router.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, service: TicketService = Depends(get_ticket_service)):
    ticket = service.get_ticket_by_id(ticket_id)

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket
