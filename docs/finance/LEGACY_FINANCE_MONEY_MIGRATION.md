# Legacy Finance API — Exact Money Migration Plan

**Status:** Implementation plan for Issue #6  
**Scope:** Legacy personal-finance transactions, budgets, savings goals, and contributions only. The Aurelius journal/ledger remains separate.

## Decisions

### 1. Currency is mandatory for new monetary values

Every newly created transaction, budget, and savings goal must carry an explicit currency code. Contributions inherit the goal's currency; a contribution request must not be allowed to introduce a different currency.

Validate currency against `DEFAULT_CURRENCY_REGISTRY.get_money_unit()`. Do not infer currency from locale, browser settings, account location, or the current USD-only presentation.

### 2. Canonical API representation

Use canonical decimal strings for major-unit amounts and explicit ISO currency codes:

- Transaction: `amount: "1250.40", currency: "USD"`
- Budget: `limit: "500.00", currency: "USD"`
- Goal: `target_amount: "2500.00", currency: "USD"`
- Contribution: `amount: "25.00"` (currency is inherited from the goal)

Responses use the same string representation. Reject JSON numbers, booleans, non-finite values, malformed strings, and values with unsupported precision. Normalize to the currency's published minor-unit exponent using the existing `Money` primitive. No JavaScript `Number` conversion is permitted for authoritative money.

### 3. Persistence and legacy records

Do not reinterpret existing `Float` values as exact monetary facts. The current legacy tables contain no currency column, so a migration cannot safely assign USD, COP, or any other currency.

Use an expand-and-contract migration:

1. Preserve each old floating-point value in a clearly named legacy column without rewriting or rounding it.
2. Add nullable canonical decimal-string and currency columns for the new representation. Keep these nullable for historical rows.
3. New writes populate only the canonical fields. Historical rows remain explicitly unresolved until the owner supplies a currency and confirms the intended amount.
4. Do not silently convert a legacy float into a canonical amount. Any owner-confirmed resolution must be an explicit, auditable application action in a later slice.
5. Keep the migration reversible without discarding either legacy values or canonical values.

The migration must be tested on SQLite and PostgreSQL. No production migration is part of Issue #6.

### 4. Aggregation and currency boundaries

Never add amounts across different currencies. Summary totals, monthly charts, category totals, and budget spending must be grouped by currency. Unresolved historical rows must be surfaced separately and excluded from canonical totals; do not include them in a guessed currency bucket.

Savings goals have one currency. Contributions must use the goal's currency and exact Decimal arithmetic.

### 5. CSV export and frontend

CSV exports must include the currency code and canonical decimal string. Unresolved legacy rows must be identified as unresolved rather than exported as authoritative amounts.

The frontend must:
- keep entered amounts as strings from input through request serialization;
- use a decimal-string formatter/parser or integer-minor-unit operations, never binary floating-point arithmetic;
- make currency selection explicit for new transactions, budgets, and goals;
- show unresolved historical values with a clear status and never format them as USD by default;
- group summaries and charts by currency instead of combining unlike units.

### 6. Rollout sequence

1. Add contract tests and migration tests for the expand schema on SQLite and PostgreSQL.
2. Add nullable canonical fields and preserve the legacy columns.
3. Switch schemas, services, aggregation, contribution logic, and exports to Decimal/Money.
4. Update frontend forms, formatting, charts, and unresolved-record states.
5. Run the complete backend/frontend suites and GitHub Actions; review migration upgrade/downgrade round trips.
6. Deploy code only after review. Production data migration, record currency resolution, and any backfill require separate explicit approval.

## Acceptance checks

- No float types or arithmetic remain in legacy monetary request schemas, calculations, or canonical responses.
- New values require an explicit supported currency and obey its published precision.
- Mixed-currency arithmetic is rejected or grouped, never combined.
- Existing rows remain preserved and visibly unresolved; no currency or precision is guessed.
- Fractional accumulation, budgets, contributions, exports, and migration round trips are tested on SQLite and PostgreSQL.
- No production data is modified by this issue.
