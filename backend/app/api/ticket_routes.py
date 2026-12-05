from fastapi import APIRouter, Depends

from ..schemas.ticket_schema import TicketCreate

from ..services.ticket_service import TicketService

from backend.app.api.dependencies import get_ticket_service

router = APIRouter()


@router.post("/tickets", status_code=201)
def create_ticket(ticket: TicketCreate, service: TicketService = Depends(get_ticket_service)):
    return service.create_ticket(ticket)

