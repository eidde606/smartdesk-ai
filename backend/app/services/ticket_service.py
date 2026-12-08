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

    def get_all_tickets(self) -> list[TicketResponse]:
        return self.repository.get_all_tickets()

    def get_ticket_by_id(self, ticket_id: int) -> TicketResponse | None:
        return self.repository.get_ticket(ticket_id)
