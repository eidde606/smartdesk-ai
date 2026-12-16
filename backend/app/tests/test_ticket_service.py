from backend.app.schemas.ticket_schema import TicketCreate, TicketData, TicketResponse
from backend.app.services.ticket_service import TicketService

import pytest

from backend.app.schemas.ticket_schema import TicketStatus
from backend.app.exceptions.ticket_exceptions import InvalidStatusTransitionError
from unittest.mock import MagicMock

from backend.app.schemas.ai_schema import (
    TicketClassification,
    TicketCategory,
    TicketPriority,
)
from backend.app.schemas.ticket_schema import TicketCreate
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
        self.tickets: list[TicketResponse] = []

    def create(self, ticket: TicketData) -> TicketResponse:
        response = TicketResponse(
            id=len(self.tickets) + 1,
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=ticket.status,
        )
        self.saved_ticket = ticket
        self.tickets.append(response)
        return response

    def get_all_tickets(
            self,
            status: TicketStatus | None = None,
            customer_id: int | None = None,
            limit: int = 20,
            offset: int = 0
    ) -> list[TicketResponse]:

        tickets = self.tickets.copy()

        if status is not None:
            tickets = [
                ticket for ticket in tickets
                if ticket.status == status.value
            ]

        if customer_id is not None:
            tickets = [
                ticket for ticket in tickets
                if ticket.customer_id == customer_id
            ]

        tickets.sort(key=lambda ticket: ticket.id)

        return tickets[offset:offset + limit]

    def get_ticket(self, ticket_id: int) -> TicketResponse | None:
        for ticket in self.tickets:
            if ticket.id == ticket_id:
                return ticket
        return None

    def update_ticket_status(self, ticket_id: int, status: TicketStatus) -> TicketResponse | None:

        for ticket in self.tickets:
            if ticket.id == ticket_id:
                ticket.status = status.value
                return ticket

        return None


def test_get_all_tickets():
    # Arrange
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket1 = TicketCreate(
        customer_id=1,
        description="Printer not working"
    )

    ticket2 = TicketCreate(
        customer_id=2,
        description="Internet connection lost"
    )

    created1 = service.create_ticket(ticket1)
    created2 = service.create_ticket(ticket2)

    # Act
    result = service.get_all_tickets()

    # Assert
    assert len(result) == 2

    ticket_ids = [ticket.id for ticket in result]

    assert created1.id in ticket_ids
    assert created2.id in ticket_ids


def test_get_ticket_by_id():
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket1 = TicketCreate(
        customer_id=1,
        description="Printer not working",
    )
    created1 = service.create_ticket(ticket1)

    ticket2 = TicketCreate(
        customer_id=2,
        description="Internet connection lost",

    )
    created2 = service.create_ticket(ticket2)

    result1 = service.get_ticket_by_id(created1.id)
    result2 = service.get_ticket_by_id(created2.id)

    assert result1 is not None
    assert result2 is not None
    assert created1.id == result1.id
    assert created2.id == result2.id
    assert created1.description == result1.description
    assert created2.description == result2.description
    assert created1.status == result1.status
    assert created2.status == result2.status
    assert created1.customer_id == result1.customer_id
    assert created2.customer_id == result2.customer_id


def test_get_ticket_not_found():
    repository = FakeTicketRepository()
    service = TicketService(repository)

    result = service.get_ticket_by_id(999)
    assert result is None


def test_create_ticket_calls_repository():
    # Arrange
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket = TicketCreate(
        customer_id=10,
        description="Internet connection lost"
    )

    # Act
    service.create_ticket(ticket)

    # Assert
    assert repository.saved_ticket is not None
    assert repository.saved_ticket.customer_id == 10
    assert repository.saved_ticket.description == ticket.description
    assert repository.saved_ticket.status == "OPEN"


def test_valid_ticket_status_transitions():
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket = service.create_ticket(
        TicketCreate(
            customer_id=10,
            description="Computer not working"
        )
    )

    for status in [
        TicketStatus.IN_PROGRESS,
        TicketStatus.RESOLVED,
        TicketStatus.CLOSED
    ]:
        result = service.update_ticket_status(
            ticket.id, status
        )

        assert result is not None
        assert result.status == status.value


def test_invalid_ticket_status_transition():
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket = service.create_ticket(
        TicketCreate(
            customer_id=10,
            description="Computer not working"
        )
    )

    with pytest.raises(InvalidStatusTransitionError):
        service.update_ticket_status(
            ticket.id, TicketStatus.CLOSED
        )

    assert repository.get_ticket(ticket.id).status == "OPEN"


def test_update_nonexistent_ticket():
    repository = FakeTicketRepository()
    service = TicketService(repository)

    result = service.update_ticket_status(
        999999, TicketStatus.IN_PROGRESS
    )

    assert result is None


def test_closed_ticket_cannot_reopen():
    repository = FakeTicketRepository()
    service = TicketService(repository)

    ticket = service.create_ticket(
        TicketCreate(
            customer_id=10,
            description="Computer not working"
        )
    )

    for status in [
        TicketStatus.IN_PROGRESS,
        TicketStatus.RESOLVED,
        TicketStatus.CLOSED
    ]:
        service.update_ticket_status(ticket.id, status)

    with pytest.raises(InvalidStatusTransitionError):
        service.update_ticket_status(
            ticket.id, TicketStatus.OPEN
        )


def test_get_all_tickets_with_filters():
    # Arrange
    repository = FakeTicketRepository()
    service = TicketService(repository)

    service.create_ticket(
        TicketCreate(customer_id=1, description="First")
    )
    service.create_ticket(
        TicketCreate(customer_id=2, description="Second")
    )
    service.create_ticket(
        TicketCreate(customer_id=1, description="Third")
    )

    # Act
    result = service.get_all_tickets(
        status=TicketStatus.OPEN,
        customer_id=1,
        limit=1,
        offset=1
    )

    # Assert
    assert len(result) == 1
    assert result[0].description == "Third"
    assert result[0].customer_id == 1
    assert result[0].status == "OPEN"


def test_create_ticket_with_successful_classification():
    # Arrange
    repository = MagicMock()
    classifier = MagicMock()

    classifier.return_value = TicketClassification(
        category=TicketCategory.TECHNICAL_SUPPORT,
        priority=TicketPriority.CRITICAL,
        summary="Company-wide network outage.",
        requires_human_review=True
    )

    service = TicketService(repository, classifier)

    ticket = TicketCreate(
        customer_id=10,
        description="Our entire company network is down."
    )

    # Act
    service.create_ticket(ticket)

    # Assert
    classifier.assert_called_once_with(ticket.description)
    repository.create.assert_called_once()

    saved_ticket = repository.create.call_args.args[0]

    assert saved_ticket.customer_id == 10
    assert saved_ticket.status == "OPEN"
    assert saved_ticket.category == TicketCategory.TECHNICAL_SUPPORT
    assert saved_ticket.priority == TicketPriority.CRITICAL
    assert saved_ticket.summary == "Company-wide network outage."
    assert saved_ticket.requires_human_review is True


def test_create_ticket_when_classification_fails():
    # Arrange
    repository = MagicMock()
    classifier = MagicMock()
    classifier.side_effect = ValueError("Unable to classify ticket")

    service = TicketService(repository, classifier)

    ticket = TicketCreate(
        customer_id=10,
        description="My printer is broken."
    )

    # Act
    service.create_ticket(ticket)

    # Assert
    classifier.assert_called_once_with(ticket.description)
    repository.create.assert_called_once()

    saved_ticket = repository.create.call_args.args[0]

    assert saved_ticket.customer_id == 10
    assert saved_ticket.status == "OPEN"
    assert saved_ticket.category is None
    assert saved_ticket.priority is None
    assert saved_ticket.summary is None
    assert saved_ticket.requires_human_review is True