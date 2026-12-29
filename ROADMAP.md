# FinTrack Roadmap

## 0.1 — Public portfolio experience
- [x] Replace the temporary CSV Studio entry experience with the FinTrack dashboard.
- [x] Establish Aster-aligned dark styling and responsive layout.
- [x] Add overview, transactions, budgets, savings goals, investments and accounts.
- [x] Add interactive demo transactions, budget creation and savings contributions.
- [x] Disclose sample data and unavailable live integrations.
- [x] Verify production build and publish GitHub Pages.

## 0.2 — Frontend quality
- [ ] Add interaction tests for navigation, transactions, budgets, goals and recurring rules.
- [ ] Improve chart accessibility and empty states.
- [x] Add versioned local browser storage for demo transactions, budgets, goals, holdings and accounts.
- [ ] Add portfolio screenshots and project presentation.
- [x] Publish the live GitHub Pages demo URL in the README.

## 0.3 — API integration
- [ ] Connect authentication and owner-scoped financial data.
- [ ] Replace sample transactions, budgets and goals with API-backed records.
- [ ] Add loading, error, retry and session-expiry states.
- [ ] Verify production CORS and API configuration.

## 0.4 — Full personal finance
- [x] Add validated account, category and transaction domain models.
- [x] Add balanced paired-entry transfers with integrity validation.
- [x] Add recurring transaction rules with safe calendar scheduling.
- [x] Add currency-scoped account balance and cash-flow reporting.
- [x] Add user-facing transfer management with paired-entry creation and account-balance integration.
- [x] Link new income and expense transactions to accounts and calculate balances from the full assigned demo ledger.
- [x] Add recurring transaction rule management with pause/resume controls in the demo UI (reminder-only; no automatic posting).
- [x] Correct recurring screen navigation and date validation; add paired transfer UI with local persistence and balance updates.
- [x] Add CSV reconciliation review with conservative possible-match detection and explicit per-row import/skip decisions.
- [x] Add integer minor-unit money parsing and arithmetic for USD, COP, CAD, EUR and GBP.
- [ ] Add persisted currency-aware multi-currency reporting.
- [x] Add a reusable cash-flow reporting primitive with internal transfers excluded.
- [ ] Add interactive cash-flow reports, budgets and goal analytics.
- [x] CSV export for demo transactions with spreadsheet-formula injection protection.
- [x] CSV import with column mapping, validation preview, duplicate detection and explicit confirmation.
- [x] Local append-only import audit trail with row outcomes, timestamps and source filenames.
- [ ] Server-side tamper-resistant audit history and transaction change history.

## 0.5 — Investments
- [ ] Persist portfolios, holdings and instrument metadata.
- [ ] Connect appropriately licensed market/reference data providers.
- [ ] Show timestamped valuations and source attribution.
- [ ] No brokerage execution without a separately approved design.

## Maintenance review — 2026-12-20

- [x] Move the legacy demo CI install job to Node.js 24 following the npm Arborist install failure.
- [x] Verify the legacy demo install, high-severity npm audit, tests and build in main CI run #699.
- [x] Verify React frontend tests/build, backend compilation/SQLite migrations/tests, and PostgreSQL 16 ledger integration in the same CI run.
- [x] Verify GitHub Pages deployment #79 completed successfully.
- [ ] Continue to keep API-backed persistence, licensed investment data, and any financial execution outside the public demo until separately implemented and validated.

The verified CI run confirms repository checks only. It does not represent a production API/database deployment, hosted financial-data integration, or live-money capability.


### Repository maintenance — 2026-12-20

- [x] Verify the Node.js 24 legacy-demo CI adjustment against a completed main-branch run.
- [x] Verify all four CI jobs pass: legacy demo, React frontend, backend/SQLite, and PostgreSQL 16 integration.
- [x] Verify the GitHub Pages deployment for the same main commit.
- [ ] Review the legacy API floating-point amount issue (#6) under its currency-precision and migration acceptance criteria; do not change financial storage or migrate production data as part of routine maintenance.
- [ ] Continue review of the open Aurelius foundation and dependency PRs. The combined release-hardening integration PR #12 remains draft; do not treat its historical CI result as approval to merge or deploy.


## Maintenance review — 2026-12-21

- Reviewed the legacy demo boundaries and the separate FastAPI/React platform foundation, including exact-money primitives, ledger posting/reversal logic, reconciliation, portfolio-lot, and settlement modules.
- The current `main` commit `5a48d7d` has passing CI checks for the legacy demo, React frontend, backend/SQLite tests, and PostgreSQL 16 integration; GitHub Pages deployment also passed.
- The public demo remains illustrative and browser-local. Backend financial capabilities are development foundations, not live bank/brokerage integrations or trading functionality.
- Open financial-feature and dependency PRs remain separate review work. No financial calculations, monetary schemas, migrations, production data, secrets, or hosted services were changed during this review.
- Any simplification of accounting, precision, or settlement code requires dedicated domain tests and review; no financial logic was changed as routine maintenance.

## Maintenance verification — 2026-12-26

- [x] Verify all four FinTrack CI jobs on current `main` commit `431c17a`: legacy demo dependency audit/tests/build, React frontend tests/build, backend compilation/SQLite migrations/tests, and PostgreSQL 16 ledger integration (run #51976720373).
- [x] Verify GitHub Pages deployment for the same commit (run #51976720479).
- [ ] Review open financial-domain changes against the latest `main` base and exact-money acceptance criteria before merging; successful checks on an older base are not sufficient for approval.

The checks cover repository code and the static browser-local demo. They do not establish a production API/database deployment or live financial integration. Financial schema and migration changes remain subject to dedicated review; no hosted data was accessed or modified.


## Maintenance review — 2026-12-29

- [x] Verify latest main commit `d345a744687c13f6dc36de5b43c3f9970fffc27a` and inspect the four-job FinTrack CI run #738; all four jobs passed.
- [x] Verify GitHub Pages deployment run #100 succeeded for the same commit.
- [x] Reconfirm the public demo is browser-local and illustrative; no production API/database or live financial integration is claimed.
- [x] Add a manual QA and release-gate checklist at [docs/MANUAL_QA.md](docs/MANUAL_QA.md).
- [ ] Execute and record desktop/tablet/mobile, keyboard/accessibility, and browser workflow QA.
- [ ] Complete security and tenant-isolation review, ledger-integrity edge cases, import API negative tests, and migration backup/restore review tracked in issue #63.
- [ ] Complete the legacy API exact-money implementation and currency-aware migration for issue #6; draft PR #60 is contract documentation only.
- [ ] Review open dependency and financial-domain PRs against current `main`; successful historical checks on older bases are not merge approval.

No financial calculations, monetary schemas, migrations, production data, credentials, or hosted services were changed during this maintenance review.


## Repository maintenance follow-up — 2026-12-29

- [x] Verify latest `main` commit `57b1de57d6f64ebabcdc28296d23356854e5a655` with all four CI jobs passing in [run #749](https://github.com/matteojose3112-bit/fintrack/actions/runs/52522912254).
- [x] Verify GitHub Pages deployment [run #111](https://github.com/matteojose3112-bit/fintrack/actions/runs/52522912173) succeeded for the same commit.
- [x] Reconcile the manual QA checklist with the latest verified baseline and correct the historical Pages run reference.
- [ ] Execute manual browser/accessibility QA and record results.
- [ ] Complete exact-money migration work for the legacy float-based API under issue #6; draft PR #60 is contract documentation only.
- [ ] Continue security, tenant-isolation, ledger-edge-case, and migration backup/restore review under issue #63.

These checks verify repository CI and Pages publication only. They do not establish production financial-data readiness, live integrations, or permission to migrate production data.
