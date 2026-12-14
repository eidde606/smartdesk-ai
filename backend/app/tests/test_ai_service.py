from unittest.mock import patch, MagicMock
import pytest

from backend.app.schemas.ai_schema import (
    TicketClassification,
    TicketCategory,
    TicketPriority,
)
from backend.app.services.ai_service import apply_guardrails, classify_ticket


@patch("backend.app.services.ai_service.client.responses.parse")
def test_classify_ticket_missing_output(mock_parse):
    mock_response = MagicMock()
    mock_response.output_parsed = None
    mock_parse.return_value = mock_response

    with pytest.raises(ValueError, match="Unable to classify ticket"):
        classify_ticket("Company network is down.")

    mock_parse.assert_called_once()

@patch("backend.app.services.ai_service.client.responses.parse")
def test_classify_ticket_success(mock_parse):
    classification = TicketClassification(
        category=TicketCategory.TECHNICAL_SUPPORT,
        priority=TicketPriority.CRITICAL,
        summary="Company network is down.",
        requires_human_review=False
    )
    mock_response = MagicMock()
    mock_response.output_parsed = classification
    mock_parse.return_value = mock_response

    result = classify_ticket("Company network is down.")

    assert result.requires_human_review is True
    assert result.priority == TicketPriority.CRITICAL
    mock_parse.assert_called_once()


def test_critical_ticket_requires_human_review():
    # Arrange
    classification = TicketClassification(
        category=TicketCategory.TECHNICAL_SUPPORT,
        priority=TicketPriority.CRITICAL,
        summary="Company network is down.",
        requires_human_review=False
    )

    # Act
    result = apply_guardrails(classification)

    # Assert
    assert result.requires_human_review is True


def test_other_ticket_requires_human_review():
    # Arrange
    classification = TicketClassification(
        category=TicketCategory.OTHER,
        priority=TicketPriority.MEDIUM,
        summary="Something else.",
        requires_human_review=False
    )

    # Act
    result = apply_guardrails(classification)

    # Assert
    assert result.requires_human_review is True


def test_normal_ticket_does_not_require_human_review():
    # Arrange
    classification = TicketClassification(
        category=TicketCategory.BILLING,
        priority=TicketPriority.LOW,
        summary="I was charged double.",
        requires_human_review=False
    )

    # Act
    result = apply_guardrails(classification)

    # Assert
    assert result.requires_human_review is False


def test_existing_human_review_is_preserved():
    # Arrange
    classification = TicketClassification(
        category=TicketCategory.ACCOUNT,
        priority=TicketPriority.MEDIUM,
        summary="I can't access my account.",
        requires_human_review=True
    )

    # Act
    result = apply_guardrails(classification)

    # Assert
    assert result.requires_human_review is True
