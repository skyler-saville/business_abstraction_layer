from business_abstraction_layer.customers.domain.customer import Customer


class InMemoryCustomerRepository:
    def __init__(self) -> None:
        self._customers: dict[str, Customer] = {}

    def save(self, customer: Customer) -> None:
        self._customers[customer.id] = customer

    def get(self, customer_id: str) -> Customer | None:
        return self._customers.get(customer_id)

    def exists(self, customer_id: str) -> bool:
        return customer_id in self._customers

    def search(self, filters: dict[str, str]) -> list[Customer]:
        name = filters.get("name")
        customers = list(self._customers.values())
        if not name:
            return customers
        lowered_name = name.lower()
        return [
            customer
            for customer in customers
            if lowered_name in customer.name.lower()
        ]
