from backend.app.schemas.ticket_schema import TicketData
from backend.app.repositories.ticket_repository import TicketRepository
from backend.app.models.ticket import Ticket


def test_create_ticket(db_session):
    repository = TicketRepository(db_session)

    ticket = TicketData(
        customer_id=1,
        description="Printer not working",
        status="OPEN",
    )

    result = repository.create(ticket)
    assert result.id is not None
    assert result.customer_id == 1
    assert result.description == "Printer not working"
    assert result.status == "OPEN"

    db_session.expire_all()
    saved_ticket = db_session.get(Ticket, result.id)

    assert saved_ticket is not None
