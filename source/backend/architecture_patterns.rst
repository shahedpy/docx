Architecture Patterns
=====================

Architecture patterns help teams decide how application code is organized, how
services communicate, and how failures are contained.

Microservices
-------------

Microservices split an application into independent services. Each service owns
a focused business capability and can often be deployed separately.

Benefits include independent scaling, smaller ownership boundaries, and easier
technology specialization. Costs include network complexity, distributed
debugging, and harder data consistency.

Monolith
--------

A monolith is an application where most features run together as one deployable
unit.

Monoliths are often easier to build, test, and operate at the beginning of a
product. They become painful when boundaries are unclear, deployments are slow,
or unrelated teams block each other.

Feature Flag
------------

A feature flag enables or disables behavior without deploying new code.

Feature flags support:

- Gradual rollouts.
- A/B tests.
- Fast rollback of risky features.
- Hiding incomplete work in production.

Remove old flags after rollout so they do not become permanent complexity.

Circuit Breaker
---------------

A circuit breaker prevents repeated failures from cascading through a system.

When an upstream service fails repeatedly, the circuit opens and new calls fail
fast or use fallback behavior. After a cooldown, the system tries a limited
number of calls again before fully closing the circuit.

Idempotency
-----------

Idempotency means repeated requests produce the same final result.

It matters when clients retry requests after timeouts or network failures. For
example, a payment endpoint should not charge a customer twice just because the
client retried the same request.

Common techniques:

- Idempotency keys.
- Natural unique constraints.
- Safe retry windows.
- Returning the original result for duplicate requests.
