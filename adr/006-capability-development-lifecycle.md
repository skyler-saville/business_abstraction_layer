# 006: Capability Development Lifecycle

## Status

Accepted

## Supersedes

None

## Context

The platform now has enough architectural guidance to begin delivering capabilities. Without a defined capability workflow, future contributors may invent inconsistent delivery sequences, skip key modeling steps, or begin implementation from the integration or API layer instead of the business capability.

## Decision

Every capability follows this lifecycle:

```text
Capability Brief
↓
Domain Model
↓
Commands & Queries
↓
Contracts
↓
Application Layer
↓
Persistence
↓
API
↓
Tests
↓
Documentation
```

Capabilities begin from business concepts and use cases, not provider integrations.

## Alternatives Considered

* Allow each contributor to choose their own delivery workflow
* Start from API-first implementation
* Start from provider integration-first implementation

## Consequences

The team gets a repeatable implementation workflow that reinforces domain-first delivery and makes capability work easier to review. The tradeoff is a small amount of process overhead, which is acceptable because it reduces architectural drift early.
