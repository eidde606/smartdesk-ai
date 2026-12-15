from fastapi import Depends
from sqlalchemy.orm import Session
from backend.app.repositories.ticket_repository import TicketRepository
from backend.app.services.ticket_service import TicketService
from backend.app.db.database import get_db
from collections.abc import Callable
from backend.app.services.ai_service import classify_ticket
from backend.app.schemas.ai_schema import TicketClassification


def get_ticket_repository(db: Session = Depends(get_db)) -> TicketRepository:
    return TicketRepository(db)


def get_classifier() -> Callable[[str], TicketClassification]:
    return classify_ticket


def get_ticket_service(
    repository: TicketRepository = Depends(get_ticket_repository),
    classifier: Callable[[str], TicketClassification] = Depends(get_classifier)
) -> TicketService:
    return TicketService(repository, classifier)
