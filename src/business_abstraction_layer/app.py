from fastapi import FastAPI, status

from business_abstraction_layer.customers.application.commands.create_customer import (
    CreateCustomerCommand,
    CreateCustomerHandler,
)
from business_abstraction_layer.customers.contracts.create_customer_request import (
    CreateCustomerRequest,
)
from business_abstraction_layer.customers.contracts.customer_response import (
    CustomerResponse,
)
from business_abstraction_layer.customers.infrastructure.event_bus.in_memory_event_bus import (
    InMemoryEventBus,
)
from business_abstraction_layer.customers.infrastructure.repositories.in_memory_customer_repository import (
    InMemoryCustomerRepository,
)


def create_app() -> FastAPI:
    app = FastAPI(title="Business Abstraction Layer")

    repository = InMemoryCustomerRepository()
    event_bus = InMemoryEventBus()
    create_customer_handler = CreateCustomerHandler(
        repository=repository,
        event_bus=event_bus,
    )

    app.state.customer_repository = repository
    app.state.customer_event_bus = event_bus
    app.state.create_customer_handler = create_customer_handler

    @app.post(
        "/customers",
        response_model=CustomerResponse,
        status_code=status.HTTP_201_CREATED,
    )
    def create_customer(request: CreateCustomerRequest) -> CustomerResponse:
        customer = app.state.create_customer_handler.handle(
            CreateCustomerCommand(
                name=request.name,
                contacts=[contact.to_domain() for contact in request.contacts],
                billing_address=request.billing_address.to_domain()
                if request.billing_address
                else None,
                shipping_address=request.shipping_address.to_domain()
                if request.shipping_address
                else None,
            )
        )
        return CustomerResponse.from_domain(customer)

    return app


app = create_app()
