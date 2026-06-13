from business_abstraction_layer.customers.application.commands.create_customer import (
    CreateCustomerCommand,
    CreateCustomerHandler,
)
from business_abstraction_layer.customers.domain.customer import CustomerCreated
from business_abstraction_layer.customers.infrastructure.event_bus.in_memory_event_bus import (
    InMemoryEventBus,
)
from business_abstraction_layer.customers.infrastructure.repositories.in_memory_customer_repository import (
    InMemoryCustomerRepository,
)


def test_create_customer_handler_saves_customer_and_publishes_event() -> None:
    repository = InMemoryCustomerRepository()
    event_bus = InMemoryEventBus()
    handler = CreateCustomerHandler(repository=repository, event_bus=event_bus)

    customer = handler.handle(CreateCustomerCommand(name="Acme Corp", contacts=[]))

    assert repository.exists(customer.id)
    assert repository.get(customer.id) is customer
    assert len(event_bus.published_events) == 1
    assert isinstance(event_bus.published_events[0], CustomerCreated)
    assert event_bus.published_events[0].customer_id == customer.id
