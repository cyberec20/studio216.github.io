# Commercial design decisions

## D15 — Design for payment-provider change

**Design origin.** The early commercial design required common business behavior across payment providers. The November 17–23, 2026 transition evaluated the change from Lemon Squeezy to Paddle Billing.

**Context.** Commercial rules should remain meaningful when the company changes payment providers.

**Alternatives and decision.** The early payment specification explicitly selected a provider-adapter design around common commercial behavior. Later work introduced Paddle Billing while preserving the relevant historical relationship with the previous provider, Lemon Squeezy.

**Rationale.** A commercial action is not equivalent to a particular provider's interface or a browser confirmation. The application needs consistent concepts of verified purchase, paid period, cancellation, refund and access.

**Trade-off.** A common commercial layer does not eliminate provider-specific semantics. The transition required comparison of real provider behavior, historical transactions and the corresponding user interface.

**Verification and outcome.** A November 23 automated campaign records 945 passing backend cases, 196 passing frontend cases and three isolated PostgreSQL checks. The release history also records Paddle Sandbox journeys. These are different types of evidence, not a claim that every possible Live renewal or refund journey was repeated. Production checkout availability was checked at launch.

**Related reading.** [Released subscription workflow](../docs/clinic-and-account.md#subscription-and-trial); [C05 — Payment-provider transition: preserve business meaning](../engineering/case-studies.md#c05-payment-provider-transition-preserve-business-meaning).

## D14 — Separate clinic access from personal membership and patient payments

**Design origin.** The original dental and commercial requirements separated membership, clinic access, staff invitations, referrals and payments for patient treatment. The [official product FAQ](https://dentitrace.studios216.com/faq) confirms clinic-scoped subscriptions and records.

A clinician may belong to several clinics with different responsibilities. A clinic also records money received for care and purchases access to the software itself.

**Decision.** Maintain distinct clinic memberships and commercial access for each workspace. Patient payments remain associated with treatment plans; they are not the software subscription. Team invitations and acquisition referrals have different purposes.

**Rationale.** Membership, clinical authority, patient balances and paid software access answer different business questions. Their separation avoids ambiguous interpretation.

**Evolution and trade-off.** The early requirements considered charging according to seats, storage or feature access. The released product uses clinic-scoped access and permissions. The records reviewed do not establish a complete contemporaneous comparison of alternative pricing models, so the commercial rationale for every change is not attributed retrospectively to the owner.

**Verification and outcome.** The [official product FAQ](https://dentitrace.studios216.com/faq) describes independent clinic subscriptions, records and allowances. The released financial workspace tracks treatment payments separately.

**Related reading.** [Clinic workspace](../docs/product-overview.md#users-and-clinic-workspace); [Patient payments versus subscriptions](../docs/clinical-finances.md#distinct-financial-contexts).

## D16 — Preserve the meaning of a paid period

**Design origin.** The original commercial requirements established distinct trial, payment, cancellation and refund concepts. The November transition and December pricing FAQ clarify the released paid-period and renewal rules.

The original payment requirements describe trial, paid plans, cancellation, resumption and refund behavior, but contain older commercial proposals. Later release records establish the implemented policy.

**Decision.** Activate paid access after verified payment; distinguish stopping future renewal from immediate loss of a paid period; distinguish cancellation from a refund. The current recurring-plan change policy preserves access through the applicable paid period before a new recurring plan is purchased.

**Rationale.** The customer should not lose already paid rights merely because a renewal preference changed. A visible commercial status must reflect the verified outcome, not merely the initiation of a request.

**Trade-off.** Clear lifecycle semantics require careful state transitions and reconciliation. Simplifying the interface must not obscure the difference between pending and confirmed outcomes.

**Verification and outcome.** The [official pricing FAQ](https://dentitrace.studios216.com/pricing) describes a free trial without automatic charging, current recurring-plan behavior and eligible refund actions. The transition records provide focused automated and sandbox evidence, with explicit exceptions for scenarios not executed.

**Related reading.** [Subscription and trial](../docs/clinic-and-account.md#subscription-and-trial); [C05 — Payment-provider transition: preserve business meaning](../engineering/case-studies.md#c05-payment-provider-transition-preserve-business-meaning).

[Clinic and account management](../docs/clinic-and-account.md) · [Commercial case study](../engineering/case-studies.md)
