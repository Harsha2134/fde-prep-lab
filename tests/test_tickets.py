import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.ticket_service import tickets

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_tickets():
    tickets.clear()

# This test is used for sending valid details creates a ticket with ID 1, status open and code 201
def test_create_valid_ticket():
    response = client.post(
        "/tickets", json = {"customer": "Asha", "issue": "Login broken", "priority": "high"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["customer"] == "Asha"
    assert data["priority"] == "high"
    assert data["status"] == "open"

# Skipping priority still work and automatically sets it to low
def test_create_ticket_default_priority():
    response = client.post(
        "/tickets", json = {"customer": "Ashu", "issue" : " Login break"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["customer"] == "Ashu"
    assert data["priority"] == "low"

# sending {} gets bloacked politely with code 422
def test_create_ticket_empty_payload():
    response = client.post(
        "/tickets", json = {},
    )
    assert response.status_code == 422
    data = response.json() # Can delete this line

#Sending only a customer without a issue gets rejected with 422
def test_create_ticket_missing_issue():
    response = client.post(
        "/tickets", json = {"customer" : "Ravi"},
    )

    assert response.status_code == 422

#Asing for all tickets when none exist returns [] with code 200
def test_list_tickets_when_empty():
    response = client.get("/tickets")
    assert response.status_code == 200
    assert response.json() == []

#Filtering by ?status = open returns  matching tickets, while ?status= closed returns []
def test_filter_tickets_by_status():
    client.post(
        "/tickets", json = {"customer" : "Ashu", "issue" : "Login break"},
    )
    open_res = client.get("/tickets?status=open")
    assert open_res.status_code == 200
    assert len(open_res.json()) == 1
    closed_res = client.get("/tickets?status=closed")
    assert closed_res.status_code == 200
    assert closed_res.json() == []

#Creating a ticket and fetching /tickets/1 return that exact ticket with code 200
def test_get_ticket_by_valid_id():
    response = client.post(
        "/tickets", json = {"customer" : "Ashu", "issue" : "Login broken"}
    )
    response = client.get("/tickets/1")
    assert response.status_code == 200
    assert response.json()["customer"] == "Ashu"

#asking for /tickets/999 return code 404 with clear "not found" message
def test_get_ticket_not_found():
    response = client.get("/tickets/999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower() 



    
