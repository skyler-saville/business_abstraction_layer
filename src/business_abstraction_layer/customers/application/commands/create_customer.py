from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from business_abstraction_layer.customers.domain.customer import (
    Address,
    Contact,
    Customer,
)


@dataclass(frozen=True)
class CreateCustomerCommand:
    name: str
    contacts: list[Contact]
    billing_address: Address | None = None
    shipping_address: Address | None = None


class CustomerRepository(Protocol):
    def save(self, customer: Customer) -> None: ...

    def get(self, customer_id: str) -> Customer | None: ...

    def exists(self, customer_id: str) -> bool: ...

    def search(self, filters: dict[str, str]) -> list[Customer]: ...


class EventBus(Protocol):
    def publish_all(self, events: list[object]) -> None: ...


class CreateCustomerHandler:
    def __init__(self, *, repository: CustomerRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    def handle(self, command: CreateCustomerCommand) -> Customer:
        customer = Customer.create(
            name=command.name,
            contacts=command.contacts,
            billing_address=command.billing_address,
            shipping_address=command.shipping_address,
        )
        self._repository.save(customer)
        self._event_bus.publish_all(customer.pull_events())
        return customer
