from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import uuid4


class CustomerStatus(StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"


@dataclass(frozen=True)
class Address:
    line_1: str
    city: str
    state: str
    postal_code: str
    country: str
    line_2: str | None = None


@dataclass(frozen=True)
class Contact:
    name: str
    email: str
    id: str = field(default_factory=lambda: str(uuid4()))


@dataclass(frozen=True)
class CustomerCreated:
    customer_id: str
    occurred_at: datetime = field(default_factory=lambda: datetime.now(UTC))


@dataclass
class Customer:
    id: str
    name: str
    status: CustomerStatus
    contacts: list[Contact]
    billing_address: Address | None
    shipping_address: Address | None
    _events: list[object] = field(default_factory=list, repr=False)

    @classmethod
    def create(
        cls,
        *,
        name: str,
        contacts: list[Contact] | None = None,
        billing_address: Address | None = None,
        shipping_address: Address | None = None,
    ) -> "Customer":
        customer = cls(
            id=str(uuid4()),
            name=name.strip(),
            status=CustomerStatus.ACTIVE,
            contacts=list(contacts or []),
            billing_address=billing_address,
            shipping_address=shipping_address,
        )
        customer._events.append(CustomerCreated(customer_id=customer.id))
        return customer

    def pull_events(self) -> list[object]:
        events = list(self._events)
        self._events.clear()
        return events
