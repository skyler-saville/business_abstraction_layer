# 004: CQRS From Day One

## Status

Accepted

## Supersedes

None

## Context

Workflow-heavy business platforms naturally separate write-side operations from read-side operational views. If those concerns are blended too early, aggregates and service layers become distorted by reporting and dashboard needs.

## Decision

Adopt CQRS as the default application modeling pattern from the beginning, even while the system remains a modular monolith.

Commands and queries are represented as separate application use cases.

CQRS is an organizational pattern, not an infrastructure requirement.

Separate databases, separate services, distributed projections, and messaging infrastructure are not required unless justified by measured operational needs.

## Alternatives Considered

* Add CQRS later only if scale requires it
* Use a single combined service model for commands and queries

## Consequences

The domain model stays cleaner, read models can evolve independently, and future projections or event-driven extensions become easier. The tradeoff is slightly more upfront structure in application services and documentation.
