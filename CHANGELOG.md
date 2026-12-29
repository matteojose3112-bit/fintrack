## 2026-12-29 — Latest main verification refresh

- Verified current main commit `57b1de57d6f64ebabcdc28296d23356854e5a655`: FinTrack CI run [#749](https://github.com/matteojose3112-bit/fintrack/actions/runs/52522912254) passed all four jobs, including PostgreSQL 16 integration.
- Verified GitHub Pages deployment [#111](https://github.com/matteojose3112-bit/fintrack/actions/runs/52522912173) succeeded for the same commit.
- Reconciled README, roadmap, and manual QA baseline; corrected the earlier ambiguous Pages run reference.
- Manual QA, exact-money legacy API implementation, and platform security/tenant-isolation review remain open. No financial logic, schema, migrations, production data, credentials, or hosted services were changed.

## 2026-12-29 — Repository maintenance and QA gate

- Recorded the latest verified main-branch CI run (#738): all four jobs passed, including PostgreSQL 16 integration; GitHub Pages deployment #100 succeeded for the same commit.
- Clarified that automated CI and the browser-local demo do not establish production financial-data readiness or live integrations.
- Added `docs/MANUAL_QA.md` with manual demo, accessibility, API security, tenant-isolation, ledger, migration, and release-gate checks; manual execution remains outstanding.
- Kept the legacy floating-point API migration open: PR #60 is a draft contract/design document, not a runtime implementation.
- No financial logic, schema, migration, production data, credentials, or hosted services changed.

# Changelog

## Unreleased — Backend security hardening — 2026-12-07

- Added five-per-minute per-client-IP rate limits to registration and login endpoints.
- Added optional shared Redis/Valkey rate-limit storage configuration for multi-instance deployments; process-local memory remains the default.
- Neutralized formula-prefixed user text in backend transaction CSV exports, including values preceded by whitespace.
- Expanded regression coverage for authentication throttling, spreadsheet formula injection, and cross-account isolation of transactions, budgets, goals, summaries, and exports.

## [Unreleased] — Documentation maintenance — 2026-11-27

- Reconciled current feature descriptions with the implemented browser-local finance domain and CSV workflows.
- Preserved explicit boundaries: illustrative data, local-only persistence, reminder-only recurring rules, and no live bank/brokerage or trade execution.
- Identified hosted persistence, server-side audit history, richer analytics, and licensed investment data as future work.

## 0.4.8 — Account-linked transaction ledger
- Added account selection, transaction type and date to manual transaction entry.
- Assigned existing USD demo transactions to Main checking without discarding saved records.
- Calculated account and total balances from opening amounts, assigned income/expenses and paired transfers.
- Kept non-USD transactions out of USD account balances until matching-currency accounts are supported.
- Added tests for per-account balance calculations and transaction account-assignment persistence.

## 0.4.7 — Internal transfer management
- Added a Transfers screen with account selection, date, amount and description.
- Created balanced paired ledger entries with shared transfer IDs and integrity validation.
- Persisted transfer pairs locally and incorporated them into demo account balances.
- Kept internal transfers out of income and expense totals.
- Fixed recurring screen routing and date validation.

## 0.4.5 — Import audit trail
- Added a local activity log for completed CSV reviews, including imported rows, explicit possible-match decisions, duplicates and invalid rows.
- Recorded review timestamps, source filenames, row numbers and outcomes.
- Added a completion action so users can finish a review even when every candidate is skipped.
- Persisted the audit log with the browser demo workspace and documented its local-only, non-tamper-proof boundary.
- Added automated tests for audit entry coverage and validation.

## 0.4.4 — Transaction reconciliation review
- Added conservative possible-match detection using matching date, amount, transaction type and currency plus normalized description similarity.
- Added per-row review decisions; possible matches default to Skip and can be explicitly imported as separate records.
- Kept exact duplicates excluded and protected existing transactions from automatic edits, merges or overwrites.
- Added tests for likely matches, financial-attribute mismatches and exact-duplicate precedence.

## 0.4.1 — Test corrections
- Corrected the cash-flow expectation to reflect income minus expenses.
- Verified recurring duplicate prevention against the advanced rule state returned after materialization.

## 0.4.3 — Reviewed transaction CSV import
- Added local CSV file selection with 5 MB and 5,000-row limits.
- Added automatic column suggestions and editable transaction-field mapping.
- Added row-level validation and duplicate detection against existing records and within the import.
- Added a review preview and explicit confirmation before imported rows are added.
- Added automated mapping, validation and duplicate-detection tests.

## 0.4.2 — Transaction CSV export
- Added CSV export from the Transactions screen for the full demo transaction collection.
- Added escaping for commas, quotes and embedded line breaks.
- Neutralized formula-like text cells to reduce spreadsheet formula-injection risk.
- Added automated serializer tests for escaping, formula protection and invalid input.

## 0.4.0 — Financial domain foundation
- Added validated account, category, income/expense transaction and recurring-rule models.
- Added paired transfer entries and transfer integrity validation to avoid counting internal movement as income or spending.
- Added daily, weekly, biweekly, monthly and yearly recurrence scheduling with month-end clamping.
- Added account balance and date-/currency-filtered cash-flow reporting primitives.
- Added automated domain tests for validation, transfers, balances, recurrence and reporting.
- Hardened browser storage defaults for restricted storage environments.

## 0.3.0 — Persistent demo workspace and money primitives
- Added exact-precision money utilities using integer minor units, avoiding floating-point arithmetic drift.
- Added supported-currency handling for USD, COP, CAD, EUR and GBP with strict decimal precision validation.
- Added versioned browser-local persistence for transactions, budgets, savings goals, holdings and accounts.
- Added safe recovery for unavailable storage, malformed saved data and unknown schema versions.
- Added automated storage tests.

## 0.2.0 — FinTrack public dashboard
- Replaced the temporary CSV Studio entry screen with the FinTrack personal-finance dashboard.
- Added overview, transactions, budgets, savings goals, investments and accounts screens.
- Added responsive navigation and Aster-aligned dark styling.
- Added demo interactions for transaction creation, budgets and savings contributions.
- Added USD/COP display toggle and sample-data disclosures.

## 2026-12-20 — CI maintenance verification

- Confirmed the Node.js 24 legacy demo job completed dependency installation, high-severity npm audit, tests and production build in main CI run #699.
- Confirmed React frontend tests/build, backend compilation and SQLite migrations/tests, and PostgreSQL 16 ledger integration all passed in the same run.
- Confirmed GitHub Pages deployment #79 completed successfully.
- Updated README and roadmap to replace the earlier unresolved npm-install warning with the verified result.
- Documentation-only maintenance; no application logic, production infrastructure, secrets, or financial data were changed.


## 2026-12-20 — CI recovery and repository maintenance

- Verified the Node.js 24 legacy-demo toolchain adjustment: the complete legacy demo install, dependency audit, tests, and build passed in main-branch CI run #699.
- Verified React frontend tests/build, backend compilation and SQLite migrations/tests, and PostgreSQL 16 ledger integration also passed in the same run.
- Verified GitHub Pages deployment run #79 completed successfully for the same main commit.
- Updated README and roadmap to distinguish verified CI health from production deployment and live financial integrations.
- No financial calculations, monetary schemas, migrations, production data, credentials, or hosted services were changed.
- Left open dependency and Aurelius foundation pull requests, including draft integration PR #12, for separate review.


## Maintenance review — 2026-12-21

- Reviewed the legacy demo boundaries and the separate FastAPI/React platform foundation, including exact-money primitives, ledger posting/reversal logic, reconciliation, portfolio-lot, and settlement modules.
- The current `main` commit `5a48d7d` has passing CI checks for the legacy demo, React frontend, backend/SQLite tests, and PostgreSQL 16 integration; GitHub Pages deployment also passed.
- The public demo remains illustrative and browser-local. Backend financial capabilities are development foundations, not live bank/brokerage integrations or trading functionality.
- Open financial-feature and dependency PRs remain separate review work. No financial calculations, monetary schemas, migrations, production data, secrets, or hosted services were changed during this review.
- Any simplification of accounting, precision, or settlement code requires dedicated domain tests and review; no financial logic was changed as routine maintenance.

## 2026-12-26 — CI and deployment verification

- Verified current `main` commit `431c17a` with all four FinTrack CI jobs passing: legacy demo dependency audit/tests/build, React frontend tests/build, backend compilation/SQLite migrations/tests, and PostgreSQL 16 ledger integration (run #51976720373).
- Verified GitHub Pages deployment for the same commit (run #51976720479).
- Reviewed the open exact-money migration work at a high level. Its tests passed on its PR head, but the PR targets an older `main` base and changes financial schemas/API behavior; it remains unmerged pending revalidation against current `main` and full domain review.
- Documentation-only maintenance. No financial calculations, schemas, migrations, production data, credentials, or hosted services were changed.
