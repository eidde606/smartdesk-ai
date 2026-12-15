from ..schemas.ticket_schema import TicketData, TicketCreate, TicketResponse, TicketStatusUpdate

from ..repositories.ticket_repository import TicketRepository, TicketStatus

from backend.app.exceptions.ticket_exceptions import InvalidStatusTransitionError

from collections.abc import Callable
from ..schemas.ai_schema import TicketClassification

from openai import OpenAIError


class TicketService:
    ALLOWED_TRANSITIONS = {
        TicketStatus.OPEN: {TicketStatus.IN_PROGRESS},
        TicketStatus.IN_PROGRESS: {TicketStatus.RESOLVED},
        TicketStatus.RESOLVED: {TicketStatus.CLOSED},
        TicketStatus.CLOSED: set(),
    }

    def __init__(self, repository: TicketRepository, classifier: Callable[[str], TicketClassification] | None = None):
        self.repository = repository
        self.classifier = classifier

    def create_ticket(self, ticket: TicketCreate) -> TicketResponse:
        classification = None
        if self.classifier is not None:
            try:
                classification = self.classifier(ticket.description)
            except (OpenAIError, ValueError):
                classification = None

        response_data = TicketData(
            customer_id=ticket.customer_id,
            description=ticket.description,
            status="OPEN",
            category=classification.category if classification is not None else None,
            priority=classification.priority if classification is not None else None,
            summary=classification.summary if classification is not None else None,
            requires_human_review=classification.requires_human_review if classification is not None else True,
        )
        return self.repository.create(response_data)

    def get_all_tickets(self, status: TicketStatus | None = None,
                        customer_id: int | None = None,
                        limit: int = 20,
                        offset: int = 0) -> list[TicketResponse]:
        return self.repository.get_all_tickets(
            customer_id=customer_id,
            status=status,
            limit=limit,
            offset=offset
        )

    def get_ticket_by_id(self, ticket_id: int) -> TicketResponse | None:
        return self.repository.get_ticket(ticket_id)

    def update_ticket_status(self, ticket_id: int, status: TicketStatus) -> TicketResponse | None:

        ticket = self.repository.get_ticket(ticket_id)

        if ticket is None:
            return None

        current_status = TicketStatus(ticket.status)

        allowed = self.ALLOWED_TRANSITIONS[current_status]

        if status not in allowed:
            raise InvalidStatusTransitionError(
                f"Cannot transition from {current_status} to {status}"
            )
        return self.repository.update_ticket_status(ticket_id, status)
