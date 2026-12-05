from backend.app.schemas.ticket_schema import TicketData, TicketResponse
from sqlalchemy.orm import Session
from backend.app.models.ticket import Ticket
from sqlalchemy.exc import SQLAlchemyError


class TicketRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, ticket: TicketData) -> TicketResponse:
        new_ticket = Ticket(
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=ticket.status
        )

        try:
            self.db.add(new_ticket)
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
        self.db.refresh(new_ticket)

        return TicketResponse(
            id=new_ticket.ticket_id,
            customer_id=new_ticket.customer_id,
            description=new_ticket.description,
            status=new_ticket.status
        )
