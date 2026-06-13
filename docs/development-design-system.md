# Development Design System

## Composable Business Operations Platform

## Purpose

This document establishes engineering rules, workflows, architectural constraints, and development standards for the platform. The goal is to prevent architectural drift, reduce unnecessary complexity, and keep the system maintainable as it grows.

## Core Engineering Principles

### Rule #1: The Domain Comes First

The domain model is the product.

The API is not the product.

The database is not the product.

The UI is not the product.

The integrations are not the product.

Every implementation decision begins with the business capability being modeled.

### Rule #2: Providers Are Infrastructure

External systems are implementation details. Vendor concepts must never leak into the domain.

Bad:

```python
SalesforceCustomer
HubspotCustomer
QuickBooksInvoice
```

Good:

```python
Customer
Invoice
```

### Rule #3: Build for One Business Concept at a Time

Do not build "the platform" all at once. Build one capability at a time.

### Rule #4: Favor Simplicity Over Flexibility

Build abstractions after the second real implementation, not before.

Rule:

```text
First instance = implementation
Second instance = abstraction
```

### Rule #5: Record Significant Architecture Decisions

Every significant architectural decision gets a short ADR in `adr/`.

Expected structure:

```text
adr/
├── 001-modular-monolith.md
├── 002-postgresql-primary-store.md
├── 003-provider-abstraction-layer.md
```

Template:

```text
Status
Supersedes
Context
Decision
Alternatives Considered
Consequences
```

This rule protects the team from repeatedly revisiting decisions that were already made intentionally.

## Development Workflow

### Phase 1: Capability Discovery

Before writing code, create a capability brief:

```text
Capability Name

Business Purpose

Actors

Commands

Queries

Business Rules

Events Produced

Events Consumed

External Providers
```

### Phase 2: Domain Modeling

Define aggregates, entities, value objects, and domain events before designing persistence or APIs.

### Phase 3: Use Case Modeling

Define commands and queries explicitly.

Example:

```text
CreateCustomer
ArchiveCustomer
UpdateCustomer

GetCustomer
SearchCustomers
```

### Phase 4: Contract Definition

Define public DTOs before implementation.

### Phase 5: Application Layer

Implement use cases and orchestration logic without embedding business rules there.

### Phase 6: Persistence

Add repository interfaces and concrete persistence implementations after the domain is solid.

### Phase 7: API

Expose functionality last, not first.

## Architectural Rules

### CQRS Is The Default Application Pattern

Model commands and queries as separate application concerns from the beginning, even within the modular monolith.

Why:

* Workflow-heavy write operations have different constraints than read models
* Dashboards and reporting views evolve differently than transactional behavior
* Read optimization should not distort aggregates or business rules
* Future projections and event-driven expansion become much easier

CQRS here is an organizational pattern, not an infrastructure requirement.

Commands and queries shall be represented as separate application use cases.

Separate databases, services, projections, and messaging infrastructure are not required unless justified by measured operational needs.

It is a modeling discipline for keeping the platform clean as capabilities grow.

### Capability Before Integration

No provider integration may be implemented until the corresponding business capability exists.

Bad:

```text
Implement Salesforce Integration
```

Good:

```text
Implement Customer Capability

Then:

Implement Salesforce Customer Adapter
```

This prevents the platform from degrading into a collection of API wrappers.

### Modules Require Clear Boundaries

New modules require:

```text
domain/
application/
infrastructure/
contracts/
tests/
```

### Shared Code Has a High Bar

Extract shared code only after three proven consumers.

## Database Rules

### Database Is Not the Domain

Model the domain first, then implement persistence.

### Migrations

Every schema change requires:

```text
Migration
Rollback
Test
```

## API Rules

Controllers should only:

```text
Validate
Call Use Case
Return Result
```

## Testing Rules

Priority order:

```text
Domain Tests
Application Tests
Integration Tests
E2E Tests
```

Every bug gets a test.

## Provider Integration Rules

Create capability contracts before implementing provider adapters. Adapters stay thin and contain translation, validation, mapping, and retry logic only.

## Workflow Engine Rules

Workflows should be data-driven and human approval should be treated as a first-class concept early.

## Observability Rules

Every feature must include:

* Logs
* Metrics
* Error handling

Definition of done:

```text
Works
Tested
Observable
Documented
```

## Anti-Patterns

Never build these first:

* Generic workflow engines
* Plugin marketplaces
* Microservices
* Event sourcing
* Multi-tenancy
* AI features

These are scaling concerns, not MVP concerns.

## The Golden Rule

At every design decision ask:

```text
Does this make implementing the next business capability easier?
```
