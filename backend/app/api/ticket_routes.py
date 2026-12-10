from fastapi import APIRouter, Depends, HTTPException

from ..schemas.ticket_schema import TicketCreate, TicketResponse

from ..services.ticket_service import TicketService, TicketStatusUpdate

from backend.app.api.dependencies import get_ticket_service

from backend.app.exceptions.ticket_exceptions import InvalidStatusTransitionError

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


@router.patch("/tickets/{ticket_id}/status", response_model=TicketResponse)
def update_ticket_status(ticket_id: int, ticket: TicketStatusUpdate,
                         service: TicketService = Depends(get_ticket_service)):
    try:
        result = service.update_ticket_status(ticket_id, ticket.status)
    except InvalidStatusTransitionError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc

    if result is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return result
