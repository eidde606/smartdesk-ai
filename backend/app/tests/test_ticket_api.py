from backend.app.models.ticket import Ticket


def test_create_ticket_api(client, db_session):
    payload = {
        "customer_id": 1,
        "description": "Printer not working"
    }

    result = client.post("/api/tickets", json=payload)

    assert result.status_code == 201
    data = result.json()

    assert data["customer_id"] == payload["customer_id"]
    assert data["description"] == payload["description"]
    assert data["id"] is not None
    assert data["status"] == "OPEN"

    db_session.expire_all()

    saved_ticket = db_session.get(Ticket, data["id"])

    assert saved_ticket is not None
    assert saved_ticket.ticket_id
    assert saved_ticket.customer_id
    assert saved_ticket.description


def test_create_ticket_missing_description(client):
    payload = {
        "customer_id": 1,
    }

    result = client.post("/api/tickets", json=payload)

    assert result.status_code == 422
