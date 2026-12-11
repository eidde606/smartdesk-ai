from backend.app.schemas.ticket_schema import TicketData
from backend.app.repositories.ticket_repository import TicketRepository
from backend.app.models.ticket import Ticket
from backend.app.services.ticket_service import TicketStatus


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


def test_get_ticket(db_session):
    # Arrange
    repository = TicketRepository(db_session)

    ticket = TicketData(
        customer_id=1,
        description="Printer not working",
        status="OPEN"
    )

    created = repository.create(ticket)

    # Act
    result = repository.get_ticket(created.id)

    # Assert
    assert result is not None
    assert result.id == created.id
    assert result.customer_id == ticket.customer_id
    assert result.description == ticket.description
    assert result.status == ticket.status


def test_get_all_tickets(db_session):
    # Arrange
    repository = TicketRepository(db_session)

    ticket1 = TicketData(
        customer_id=1,
        description="Printer not working",
        status="OPEN"
    )
    ticket2 = TicketData(
        customer_id=2,
        description="Payment will not process",
        status="OPEN"
    )

    created1 = repository.create(ticket1)
    created2 = repository.create(ticket2)

    # Act
    result = repository.get_all_tickets()

    # Assert
    assert len(result) == 2

    ticket_ids = []
    for ticket in result:
        ticket_ids.append(ticket.id)

    assert created1.id in ticket_ids
    assert created2.id in ticket_ids


def test_get_all_tickets_empty(db_session):
    # Arrange
    repository = TicketRepository(db_session)

    result = repository.get_all_tickets()

    assert result == []


def test_get_ticket_not_found(db_session):
    # Arrange
    repository = TicketRepository(db_session)

    # Act
    result = repository.get_ticket(9999)

    assert result is None


def test_update_ticket_status(db_session):
    repository = TicketRepository(db_session)

    ticket = repository.create(
        TicketData(
            customer_id=10,
            description="Computer not working",
            status="OPEN"
        )
    )

    result = repository.update_ticket_status(
        ticket.id, TicketStatus.IN_PROGRESS
    )

    assert result is not None
    assert result.status == "IN_PROGRESS"

    db_session.expire_all()

    saved_ticket = repository.get_ticket(ticket.id)

    assert saved_ticket is not None
    assert saved_ticket.status == "IN_PROGRESS"


def test_update_ticket_status_not_found(db_session):
    repository = TicketRepository(db_session)

    result = repository.update_ticket_status(
        999999, TicketStatus.IN_PROGRESS
    )

    assert result is None



def test_get_all_tickets_with_filters(db_session):
    # Arrange
    repository = TicketRepository(db_session)

    first = repository.create(
        TicketData(
            customer_id=1,
            description="First",
            status="OPEN"
        )
    )

    repository.create(
        TicketData(
            customer_id=1,
            description="Second",
            status="CLOSED"
        )
    )

    repository.create(
        TicketData(
            customer_id=2,
            description="Third",
            status="OPEN"
        )
    )

    # Act
    result = repository.get_all_tickets(
        status=TicketStatus.OPEN,
        customer_id=1
    )

    # Assert
    assert len(result) == 1
    assert result[0].id == first.id


def test_get_all_tickets_pagination(db_session):
    # Arrange
    repository = TicketRepository(db_session)

    created = []

    for i in range(5):
        ticket = repository.create(
            TicketData(
                customer_id=1,
                description=f"Ticket {i}",
                status="OPEN"
            )
        )
        created.append(ticket)

    # Act
    first_page = repository.get_all_tickets(
        limit=2, offset=0
    )

    second_page = repository.get_all_tickets(
        limit=2, offset=2
    )

    # Assert
    assert len(first_page) == 2
    assert len(second_page) == 2

    assert [t.id for t in first_page] == [
        t.id for t in created[:2]
    ]

    assert [t.id for t in second_page] == [
        t.id for t in created[2:4]
    ]