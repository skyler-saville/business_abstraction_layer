from business_abstraction_layer.customers.domain.customer import (
    Address,
    Contact,
    Customer,
    CustomerCreated,
    CustomerStatus,
)


def test_create_customer_sets_default_status_and_records_event() -> None:
    customer = Customer.create(name="Acme Corp")

    events = customer.pull_events()

    assert customer.name == "Acme Corp"
    assert customer.status == CustomerStatus.ACTIVE
    assert len(events) == 1
    assert isinstance(events[0], CustomerCreated)
    assert events[0].customer_id == customer.id


def test_create_customer_includes_contacts_and_addresses() -> None:
    customer = Customer.create(
        name="Northwind",
        contacts=[Contact(name="Jane Doe", email="jane@example.com")],
        billing_address=Address(
            line_1="123 Main St",
            city="Denver",
            state="CO",
            postal_code="80202",
            country="USA",
        ),
    )

    assert len(customer.contacts) == 1
    assert customer.contacts[0].email == "jane@example.com"
    assert customer.billing_address is not None
    assert customer.billing_address.city == "Denver"
