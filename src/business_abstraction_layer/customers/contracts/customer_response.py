from pydantic import BaseModel, ConfigDict

from business_abstraction_layer.customers.domain.customer import Customer


class ContactResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    name: str
    email: str


class AddressResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    line_1: str
    line_2: str | None
    city: str
    state: str
    postal_code: str
    country: str


class CustomerResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    name: str
    status: str
    contacts: list[ContactResponse]
    billing_address: AddressResponse | None
    shipping_address: AddressResponse | None

    @classmethod
    def from_domain(cls, customer: Customer) -> "CustomerResponse":
        return cls(
            id=customer.id,
            name=customer.name,
            status=customer.status.value,
            contacts=[
                ContactResponse(id=contact.id, name=contact.name, email=contact.email)
                for contact in customer.contacts
            ],
            billing_address=(
                AddressResponse(
                    line_1=customer.billing_address.line_1,
                    line_2=customer.billing_address.line_2,
                    city=customer.billing_address.city,
                    state=customer.billing_address.state,
                    postal_code=customer.billing_address.postal_code,
                    country=customer.billing_address.country,
                )
                if customer.billing_address
                else None
            ),
            shipping_address=(
                AddressResponse(
                    line_1=customer.shipping_address.line_1,
                    line_2=customer.shipping_address.line_2,
                    city=customer.shipping_address.city,
                    state=customer.shipping_address.state,
                    postal_code=customer.shipping_address.postal_code,
                    country=customer.shipping_address.country,
                )
                if customer.shipping_address
                else None
            ),
        )
