# Capability-001: Customer Management

## Purpose

The purpose of Customer Management is not to build a full CRM.

The purpose of this first capability is to validate the platform architecture through one narrowly scoped, end-to-end business capability.

This capability should validate:

* Modular monolith boundaries
* Domain-driven design structure
* CQRS organization
* Repository contracts
* Domain event publishing
* API conventions
* Testing strategy
* ADR usage
* Capability delivery workflow

## Scope

This capability is intentionally narrow.

Included:

* Customer
* Contact
* Billing Address
* Shipping Address
* Customer Status

Excluded:

* Leads
* Opportunities
* Sales pipelines
* Notes
* Tasks
* Activities
* Messaging
* Marketing
* Documents

## Business Purpose

Provide a stable canonical customer capability that can create, manage, archive, and retrieve customer records without any dependency on external CRM providers.

## Actors

* Operations user
* Sales administrator
* Support administrator
* Internal platform services

## Aggregate

```text
Customer
├── Contacts
├── Billing Address
├── Shipping Address
└── Status
```

### Status Values

```text
Active
Inactive
Archived
```

No custom statuses are allowed in Capability-001.

## Commands

```text
CreateCustomer
UpdateCustomer
ArchiveCustomer
AddContact
RemoveContact
```

Customer deletion is explicitly out of scope. Customers are archived rather than deleted.

## Queries

```text
GetCustomer
SearchCustomers
ListCustomers
```

## Business Rules

* A customer must have a stable platform identifier.
* A customer has one status from the approved status set.
* An archived customer cannot be modified except through explicitly approved future restore flows.
* Contacts belong to a customer and cannot exist independently within this capability.
* Provider-specific schemas must never appear in domain entities.

## Events Produced

```text
CustomerCreated
CustomerUpdated
CustomerArchived
ContactAdded
ContactRemoved
```

These are domain events, not event-sourcing records.

## Events Consumed

None for Capability-001.

Cross-capability event consumers are intentionally deferred until the customer capability works independently.

## Repository Contract

```python
CustomerRepository

save(customer)
get(customer_id)
exists(customer_id)
search(filters)
```

The repository contract must remain business-oriented and persistence-agnostic.

## Provider Strategy

Capability-001 does not integrate with Salesforce, HubSpot, QuickBooks, or any external provider.

Initial provider implementation:

```text
InternalCustomerProvider
```

The goal is to validate the capability internally before introducing external adapters.

## Testing Requirements

### Domain Tests

* Customer creation
* Contact addition
* Archive rules

### Application Tests

* CreateCustomer handler
* ArchiveCustomer handler

### Integration Tests

* Repository persistence behavior

### API Tests

* Customer endpoints

If any test category feels unusually difficult, treat that as an architectural signal rather than a testing inconvenience.

## Delivery Notes

Capability-001 should become the reference template for future capabilities. If the architecture is sound, future capabilities should mostly reuse the same structure with different business rules.

No additional platform-level documents should be created unless this capability exposes a concrete architectural gap.

## Implementation Status

### Slice 001: Create Customer

Implemented as the first end-to-end vertical slice using:

* `Customer` aggregate
* `CreateCustomer` command handler
* `InMemoryCustomerRepository`
* `InMemoryEventBus`
* `POST /customers`

Deferred intentionally:

* PostgreSQL persistence
* External provider adapters
* Additional customer commands
* Read/query endpoints
