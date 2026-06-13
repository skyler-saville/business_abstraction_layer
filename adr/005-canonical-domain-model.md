# 005: Canonical Domain Model

## Status

Accepted

## Supersedes

None

## Context

The platform only creates durable value if it owns stable business concepts above provider-specific schemas. Without a canonical model, domain code will drift toward vendor-shaped entities and the abstraction layer will collapse.

## Decision

The platform owns canonical business entities.

External providers are mapped into platform entities through adapters.

Provider schemas shall never become domain entities.

## Alternatives Considered

* Use provider schemas directly inside domain modules
* Maintain separate provider-specific domain models with thin translation at the UI layer

## Consequences

The platform preserves a stable business language and keeps workflows independent from vendor changes. The tradeoff is that every provider integration must invest in translation and reconciliation against the canonical model.
