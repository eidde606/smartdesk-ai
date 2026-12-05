from backend.app.schemas.ticket_schema import TicketCreate, TicketData, TicketResponse
from backend.app.services.ticket_service import TicketService


def test_create_ticket_assigns_open_status():
    # Arrange
    ticket = TicketCreate(
        customer_id=1,
        description="Test ticket description",
    )

    repository = FakeTicketRepository()
    service = TicketService(repository)

    # Act
    result = service.create_ticket(ticket)

    # Assert
    assert result.status == "OPEN"


def test_create_ticket_preserves_customer_data():
    ticket = TicketCreate(
        customer_id=25,
        description="Printer not working",
    )
    repository = FakeTicketRepository()
    service = TicketService(repository)

    result = service.create_ticket(ticket)

    assert result.customer_id == 25
    assert result.description == "Printer not working"


class FakeTicketRepository:
    def __init__(self):
        self.saved_ticket = None

    def create(self, ticket: TicketData) -> TicketResponse:
        self.saved_ticket = ticket
        return TicketResponse(
            id=1,
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=ticket.status,
        )


def test_create_ticket_calls_repository():
    # Arrange
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket = TicketCreate(
        customer_id=10,
        description="Internet connection lost",
    )

    # Act
    service.create_ticket(ticket)

    # Assert
    assert repository.saved_ticket is not None
    assert repository.saved_ticket.customer_id == 10
    assert repository.saved_ticket.status == "OPEN"
