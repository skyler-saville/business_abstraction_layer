# 002: PostgreSQL as Primary Store

## Status

Accepted

## Supersedes

None

## Context

The platform needs a reliable operational database with strong transactional guarantees, flexible querying, and support for evolving workflow-heavy data models.

## Decision

Use PostgreSQL as the primary operational data store and default persistence layer for early platform development.

## Alternatives Considered

* Document database as the primary store
* Polyglot persistence from the start
* Managed SaaS backend products

## Consequences

The system benefits from mature tooling, transactions, and flexible relational modeling. The tradeoff is that teams must model aggregates carefully rather than treating JSON fields as a substitute for good domain design.
