from backend.app.schemas.ticket_schema import TicketData, TicketResponse, TicketStatus
from sqlalchemy.orm import Session
from backend.app.models.ticket import Ticket
from sqlalchemy.exc import SQLAlchemyError
from backend.app.schemas.ai_schema import TicketCategory, TicketPriority

from sqlalchemy import select


class TicketRepository:

    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def _to_response(ticket: Ticket) -> TicketResponse:
        return TicketResponse(
            id=ticket.ticket_id,
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=ticket.status,
            category=TicketCategory(ticket.category) if ticket.category is not None else None,
            priority=TicketPriority(ticket.priority) if ticket.priority is not None else None,
            summary=ticket.summary,
            requires_human_review=ticket.requires_human_review
        )

    def create(self, ticket: TicketData) -> TicketResponse:
        new_ticket = Ticket(
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=ticket.status,
            category=ticket.category.value if ticket.category is not None else None,
            priority=ticket.priority.value if ticket.priority is not None else None,
            summary=ticket.summary,
            requires_human_review=ticket.requires_human_review
        )

        try:
            self.db.add(new_ticket)
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
        self.db.refresh(new_ticket)

        return self._to_response(new_ticket)

    def get_all_tickets(
            self,
            status: TicketStatus | None = None,
            customer_id: int | None = None,
            limit: int = 20,
            offset: int = 0
    ) -> list[TicketResponse]:

        statement = select(Ticket)
        # TODO: Filter by status
        if status is not None:
            statement = statement.where(Ticket.status == status.value)
        # TODO: Filter by customer_id
        if customer_id is not None:
            statement = statement.where(Ticket.customer_id == customer_id)
        # TODO: Order by ticket_id
        statement = statement.order_by(Ticket.ticket_id)
        # Todo: Apply limit and offset
        statement = statement.limit(limit).offset(offset)

        tickets = self.db.scalars(statement).all()

        return [self._to_response(ticket) for ticket in tickets]

    def get_ticket(self, ticket_id: int) -> TicketResponse | None:
        ticket = self.db.get(Ticket, ticket_id)

        if ticket is None:
            return None

        return self._to_response(ticket)

    def update_ticket_status(self, ticket_id: int, status: TicketStatus) -> TicketResponse | None:
        ticket = self.db.get(Ticket, ticket_id)
        if ticket is None:
            return None

        ticket.status = status.value

        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise

        self.db.refresh(ticket)

        return self._to_response(ticket)
