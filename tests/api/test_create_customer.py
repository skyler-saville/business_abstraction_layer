from fastapi.testclient import TestClient

from business_abstraction_layer.app import create_app
from business_abstraction_layer.customers.domain.customer import CustomerCreated


def test_post_customers_creates_customer_and_publishes_event() -> None:
    app = create_app()
    client = TestClient(app)

    response = client.post(
        "/customers",
        json={
            "name": "Acme Corp",
            "contacts": [{"name": "Jane Doe", "email": "jane@example.com"}],
            "billing_address": {
                "line_1": "123 Main St",
                "city": "Denver",
                "state": "CO",
                "postal_code": "80202",
                "country": "USA",
            },
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Acme Corp"
    assert body["status"] == "active"
    assert body["contacts"][0]["email"] == "jane@example.com"
    assert body["billing_address"]["city"] == "Denver"

    repository = app.state.customer_repository
    event_bus = app.state.customer_event_bus

    assert repository.exists(body["id"])
    assert len(event_bus.published_events) == 1
    assert isinstance(event_bus.published_events[0], CustomerCreated)
