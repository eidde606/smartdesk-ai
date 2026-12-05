from ..schemas.ticket_schema import TicketData, TicketCreate, TicketResponse

from ..repositories.ticket_repository import TicketRepository


class TicketService:

    def __init__(self, repository: TicketRepository):
        self.repository = repository

    def create_ticket(self, ticket: TicketCreate, ) -> TicketResponse:
        response_data = TicketData(
            customer_id=ticket.customer_id,
            description=ticket.description,
            status="OPEN"
        )
        return self.repository.create(response_data)
