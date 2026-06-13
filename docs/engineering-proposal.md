# Engineering Proposal

## Composable Business Operations Platform

## Engineering Vision

The platform is a domain-driven orchestration layer that abstracts external software systems behind a unified business capability model.

The key engineering challenge is not simply integration. It is creating a stable domain model that supports multiple providers without leaking vendor-specific concepts into business workflows.

## Engineering Objectives

### Canonical Business Model

Establish a unified representation of core entities such as:

* Customer
* Contact
* Opportunity
* Project
* Product
* Inventory Item
* Purchase Order
* Invoice
* Vendor
* Employee

Provider-specific schemas are translated into canonical representations through adapters.

### Provider Abstraction

Application services communicate with capabilities rather than providers.

```text
CustomerCapability
    ├── SalesforceAdapter
    ├── HubSpotAdapter
    └── ZohoAdapter
```

### Workflow Orchestration

Workflows are defined at the platform level and remain independent of UI, infrastructure, and provider-specific APIs.

### Modular Domain Boundaries

Each capability owns:

* Domain models
* Application services
* Events
* Infrastructure adapters
* Persistence

Cross-module communication occurs through events and contracts.

## Architectural Style

### Modular Monolith First

The initial implementation should be a modular monolith.

Reasons:

* Lower operational complexity
* Easier refactoring
* Stronger transactional consistency
* Faster development velocity
* Simpler testing

Target structure:

```text
platform/

├── customers/
├── sales/
├── projects/
├── inventory/
├── purchasing/
├── accounting/
├── reporting/
├── workflow/
├── auth/
└── integrations/
```

### CQRS From Day One

Even inside a modular monolith, command and query responsibilities should be separated from the start.

Commands represent workflow-heavy business actions such as:

* Create invoice
* Approve purchase order
* Archive customer

Queries represent read-focused operational views such as:

* Show operational dashboard
* Search customers
* List overdue invoices

This separation is recommended early not because of scale, but because business systems naturally diverge between write-side behavior and read-side needs. Starting with CQRS helps keep aggregates and workflows focused, allows read models to evolve without distorting domain logic, and creates a clean path toward analytics, event-driven projections, and future distributed expansion.

CQRS here is an organizational pattern, not an infrastructure requirement. Commands and queries should be modeled as separate application use cases, while separate databases, services, projections, and messaging infrastructure remain optional until justified by measured operational needs.

## Domain-Driven Design

Each bounded context follows a consistent structure.

```text
customers/

├── domain/
├── application/
├── infrastructure/
├── contracts/
└── tests/
```

### Domain Layer

Contains entities, value objects, aggregates, domain events, and business rules.

### Application Layer

Contains commands, queries, use cases, and orchestration logic.

### Infrastructure Layer

Contains repositories, external API clients, provider adapters, and event publishers.

### Contracts Layer

Contains public DTOs, API schemas, and event contracts.

### Canonical Domain Model

The platform owns canonical business entities and business language.

External providers are mapped into those canonical entities through adapters.

Provider schemas must never become domain entities.

## Data Architecture

### Primary Database

PostgreSQL serves as:

* Operational database
* Workflow state storage
* Reporting source

### Cache Layer

Redis supports session storage, distributed locking, rate limiting, and temporary workflow state.

### Object Storage

S3-compatible storage supports attachments, generated reports, import/export files, and audit artifacts.

## Event Architecture

### Internal Event Bus

Modules communicate through domain events to remain loosely coupled.

### Event Storage

Events should be persisted for:

* Auditability
* Replayability
* Diagnostics
* Future event-sourcing options

### External Messaging

Distributed messaging should be deferred until scale requires it. NATS is a reasonable future candidate; Kafka is intentionally deferred.

## Workflow Engine

The workflow engine is the core differentiator. It should handle:

* Process orchestration
* State transitions
* Human approvals
* Automated actions
* Provider coordination

Workflow definitions should be stored as metadata so business users can modify workflows without code deployments.

## Security Architecture

### Authentication

OpenID Connect with providers such as Google, Microsoft, Okta, and Auth0.

### Authorization

Role-Based Access Control first, with future evolution toward Attribute-Based Access Control.

### Audit Logging

Every business operation should produce an immutable audit record.

## Frontend Architecture

Use React and TypeScript with server-state-first patterns such as TanStack Query. Navigation should reflect business capabilities, not provider brands.

## Observability

Adopt structured logging, metrics, and distributed tracing early enough to support workflow and provider diagnostics.

## Architecture Decision Records

Every significant architectural decision should be captured as a short ADR in `adr/`.

Example:

```text
adr/
├── 001-modular-monolith.md
├── 002-postgresql-primary-store.md
├── 003-provider-abstraction-layer.md
├── 004-cqrs-from-day-one.md
└── 005-canonical-domain-model.md
```

ADR template:

* Status
* Supersedes
* Context
* Decision
* Alternatives Considered
* Consequences

In long-running platform projects, ADRs become a durable memory for why key choices were made and prevent the team from repeatedly re-litigating settled decisions.
