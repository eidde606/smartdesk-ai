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
    assert saved_ticket.ticket_id == data["id"]
    assert saved_ticket.customer_id == payload["customer_id"]
    assert saved_ticket.description == payload["description"]
    assert saved_ticket.status == "OPEN"


def test_create_ticket_missing_description(client):
    payload = {
        "customer_id": 1,
    }

    result = client.post("/api/tickets", json=payload)

    assert result.status_code == 422


def test_get_all_tickets(client):
    # Arrange
    payload1 = {
        "customer_id": 1,
        "description": "Printer not working"
    }

    payload2 = {
        "customer_id": 2,
        "description": "Internet connection lost"
    }

    created1 = client.post("/api/tickets", json=payload1)
    created2 = client.post("/api/tickets", json=payload2)

    assert created1.status_code == 201
    assert created2.status_code == 201

    # Act
    result = client.get("/api/tickets")

    # Assert
    assert result.status_code == 200

    data = result.json()

    assert len(data) == 2

    ticket_ids = [ticket["id"] for ticket in data]

    assert created1.json()["id"] in ticket_ids
    assert created2.json()["id"] in ticket_ids


def test_get_ticket_by_id(client):
    # Arrange
    payload = {
        "customer_id": 1,
        "description": "Printer not working"
    }

    created = client.post("/api/tickets", json=payload)

    assert created.status_code == 201

    ticket_id = created.json()["id"]

    # Act
    result = client.get(f"/api/tickets/{ticket_id}")

    # Assert
    assert result.status_code == 200

    data = result.json()

    assert data["id"] == ticket_id
    assert data["customer_id"] == payload["customer_id"]
    assert data["description"] == payload["description"]
    assert data["status"] == "OPEN"


def test_get_all_tickets_empty(client):
    # Act
    result = client.get("/api/tickets")

    # Assert
    assert result.status_code == 200
    assert result.json() == []


def test_get_ticket_not_found(client):
    # Act
    result = client.get("/api/tickets/999999")

    # Assert
    assert result.status_code == 404
    assert result.json()["detail"] == "Ticket not found"