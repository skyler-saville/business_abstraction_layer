# 003: Provider Abstraction Layer

## Status

Accepted

## Supersedes

None

## Context

The platform's value depends on stable business capabilities while allowing external vendors to change over time.

## Decision

Isolate external systems behind provider abstraction contracts and adapters. The domain and application layers interact with canonical business capabilities, not vendor APIs directly.

## Alternatives Considered

* Direct integration with each provider throughout the codebase
* Provider-specific modules with no canonical capability layer

## Consequences

The platform preserves vendor independence and keeps business workflows stable. The tradeoff is added adapter design and translation work, which must be maintained with discipline.
