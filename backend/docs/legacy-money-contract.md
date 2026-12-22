# Legacy finance exact-money contract

- New transaction, budget, and goal writes require an explicit supported ISO 4217 currency and a decimal-string amount.
- Currency precision comes from the bundled ISO 4217 registry. Excess fractional digits are rejected; values are never silently rounded.
- Legacy database amounts are stored as decimal text. Existing rows retain a NULL currency until an authorized, explicit classification is made.
- Existing float values may already contain binary approximation. Migration preserves their database textual representation; it cannot recover the user's original intended decimal amount.
- Aggregations, budget comparisons, and savings contributions are performed with Decimal and only within the same explicit currency. Unresolved legacy rows are excluded from currency totals and surfaced as unresolved.
- API JSON and CSV exports use decimal strings and include currency. Clients must not submit JSON numbers for monetary values.
- The Aurelius ledger's integer-minor-unit model remains separate and unchanged.
- This migration is additive to the Alembic history and is not run against production by this change.
