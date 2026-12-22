# Legacy personal-finance money contract (Issue #6)

## New-write contract

- Monetary API input is a canonical, plain decimal **string**, never a JSON number.
- Every new transaction, budget, savings goal, and contribution must carry an explicit ISO 4217 currency code.
- Currency support and fractional precision come from the bundled currency registry. The exponent is not assumed to be two.
- Inputs with more fractional digits than the currency permits are rejected; the API does not silently round.
- Monetary aggregation is performed with Python `Decimal`; values in different currencies are never added together without an explicit FX operation.
- API responses and CSV exports retain canonical decimal strings and currency codes.

## Existing-record migration policy

The legacy tables currently have floating-point amount columns and no currency columns. The existing stored values can be preserved as decimal text representing the database's current float value, but their original intended decimal input and currency cannot be reconstructed reliably.

A migration must therefore:
1. Preserve each existing amount as text without assigning a currency.
2. Leave the currency nullable for historical rows and expose them as `currency_status=unresolved`.
3. Require an explicit user decision before a historical row is assigned a currency.
4. Keep unresolved values out of cross-currency totals and budget comparisons.
5. Never infer a currency from locale, account location, UI formatting, or a default setting.

No production migration is part of this change. The Alembic migration must be tested against disposable SQLite and PostgreSQL databases before deployment.

## Storage decision

Use canonical decimal text for the legacy personal-finance amount columns. This avoids SQLite's floating-point storage behavior and avoids imposing one fixed decimal scale on all ISO currencies. It is intentionally separate from Aurelius's integer-minor-unit journal model.

## Rollout

The migration is additive/reversible where possible, with old amount values preserved during conversion. API and frontend changes must ship together because the existing frontend currently sends JavaScript numbers and formats every value as USD.
