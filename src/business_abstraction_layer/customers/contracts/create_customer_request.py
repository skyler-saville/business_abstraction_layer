from pydantic import BaseModel, ConfigDict, Field

from business_abstraction_layer.customers.domain.customer import Address, Contact


class ContactPayload(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=255)
    email: str = Field(min_length=3, max_length=320)

    def to_domain(self) -> Contact:
        return Contact(name=self.name.strip(), email=str(self.email))


class AddressPayload(BaseModel):
    model_config = ConfigDict(extra="forbid")

    line_1: str = Field(min_length=1, max_length=255)
    line_2: str | None = Field(default=None, max_length=255)
    city: str = Field(min_length=1, max_length=255)
    state: str = Field(min_length=1, max_length=255)
    postal_code: str = Field(min_length=1, max_length=50)
    country: str = Field(min_length=1, max_length=100)

    def to_domain(self) -> Address:
        return Address(
            line_1=self.line_1.strip(),
            line_2=self.line_2.strip() if self.line_2 else None,
            city=self.city.strip(),
            state=self.state.strip(),
            postal_code=self.postal_code.strip(),
            country=self.country.strip(),
        )


class CreateCustomerRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=255)
    contacts: list[ContactPayload] = Field(default_factory=list)
    billing_address: AddressPayload | None = None
    shipping_address: AddressPayload | None = None
