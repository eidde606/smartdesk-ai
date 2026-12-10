from backend.app.schemas.ticket_schema import TicketData, TicketResponse, TicketStatus
from sqlalchemy.orm import Session
from backend.app.models.ticket import Ticket
from sqlalchemy.exc import SQLAlchemyError

from sqlalchemy import select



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

    def get_all_tickets(self) -> list[TicketResponse]:

        statement = select(Ticket)
        tickets = self.db.scalars(statement).all()

        responses = []
        for ticket in tickets:
            response = TicketResponse(
                id=ticket.ticket_id,
                customer_id=ticket.customer_id,
                description=ticket.description,
                status=ticket.status
            )

            responses.append(response)

        return responses

    def get_ticket(self, ticket_id: int) -> TicketResponse | None:
        ticket = self.db.get(Ticket, ticket_id)

        if ticket is None:
            return None

        return TicketResponse(
            id=ticket.ticket_id,
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=ticket.status
        )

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
        print(type(ticket.status))

        return TicketResponse(
            id=ticket.ticket_id,
            customer_id=ticket.customer_id,
            description=ticket.description,
            status=(ticket.status)
        )
