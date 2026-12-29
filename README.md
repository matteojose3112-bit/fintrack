# FinTrack

**Personal finance, made clearer.**

A responsive personal finance dashboard concept for cash flow, transactions, budgets, savings goals, accounts and investment holdings.

## Project overview

**Problem:** Personal-finance information can be fragmented across accounts and spreadsheets, making it harder to review cash flow, organize transactions, and understand balances.

**Solution:** FinTrack is a finance-workspace concept with a browser-local demo for transactions, budgets, savings goals, accounts, transfers, and investment holdings. A separate FastAPI/React platform foundation explores more rigorous ledger and portfolio-accounting capabilities.

**Who benefits:** Individuals who want a clearer view of their finances, and developers interested in financial-data modeling, exact monetary arithmetic, reconciliation, and ledger design.

**Key features:** Cash-flow summaries; transaction management; CSV import/export; duplicate and possible-match review; recurring reminders; paired internal transfers; multi-account balances; budget and savings views; exact-minor-unit domain utilities in the platform foundation.

**Technologies:** Vanilla JavaScript, HTML, CSS, Vite, Vitest, Python, FastAPI, React, PostgreSQL, and GitHub Actions.

## Screenshots

These captures show the FinTrack interface and its finance-management workflows using illustrative demo data. Open the [screenshots folder](./docs/screenshots/) to view the image files individually.

![FinTrack screenshot 1](docs/screenshots/ft%201.png)

![FinTrack screenshot 2](docs/screenshots/ft%202.png)

![FinTrack screenshot 3](docs/screenshots/ft%203.png)

![FinTrack screenshot 4](docs/screenshots/ft%204.png)

![FinTrack screenshot 5](docs/screenshots/ft%205.png)

![FinTrack screenshot 6](docs/screenshots/ft%206.png)

![FinTrack screenshot 7](docs/screenshots/ft%207.png)

![FinTrack screenshot 8](docs/screenshots/ft%208.png)

![FinTrack screenshot 9](docs/screenshots/ft%209%20.png)



## Live demo

**[Open FinTrack](https://matteojose3112-bit.github.io/fintrack/)**

The GitHub Pages demo is live. It runs with illustrative sample data in your browser; no bank, brokerage or payment account is connected.

## Features
- Financial overview with balance, income, expenses and savings-rate cards.
- Cash-flow and spending visualizations.
- Searchable transaction list, add-transaction interaction, CSV import and export.
- Import column mapping, row validation preview, exact duplicate detection and explicit confirmation before adding transactions.
- Conservative reconciliation flags possible matches with the same date, amount, type and currency plus similar normalized descriptions. Each candidate is held for review; users can import it as a separate record or skip it. Existing records are never overwritten or merged.
- Local import activity log records imported rows, explicit possible-match decisions, exact duplicates and invalid rows with timestamps and source filenames.
- Recurring transaction rules for tracking repeating bills and income, with pause/resume controls. Rules are reminders only and do not automatically post transactions.
- Internal transfers with paired ledger entries, transfer integrity checks and account-balance updates. Transfers are excluded from income/expense totals.
- Account-linked income and expense transactions; balances combine opening amounts, assigned transactions and internal transfers.
- Spreadsheet-safe CSV serialization with quoted-field escaping.
- Budget categories and spending progress.
- Savings goals and contributions.
- Multi-account and investment holdings views.
- USD/COP display toggle for the demo workspace.
- Versioned browser-local persistence for demo workspace collections.
- Responsive desktop and mobile navigation.

## Run locally
```bash
npm install
npm run dev
npm test
npm run build
```

## Product boundaries
This frontend currently runs in demo mode with illustrative sample data persisted locally in the browser. It does not provide production authentication, hosted user-specific persistence, live bank balances, live market prices, brokerage connectivity or trade execution. Recurring rules are planning reminders, not automated payment instructions. Internal transfers update demo account balances only; they do not move real money. API integration is a subsequent milestone.

## Financial domain layer
- `src/domain.js` defines validated account, category, income/expense transaction, transfer and recurring-rule records.
- Transfers are represented as paired entries sharing a transfer ID, with validation for matching amount, currency and date. The Transfers screen creates these pairs and updates the demo account balances; transfer records are persisted locally.
- Recurring rules support daily, weekly, biweekly, monthly and yearly schedules, including end-of-month date clamping.
- Account balances and cash-flow summaries are computed from integer minor-unit values; internal transfers are excluded from income/expense reporting.
- Domain behavior is covered by `tests/domain.test.js`.

## Financial domain utilities
- `src/money.js` provides exact-precision parsing, formatting, addition and subtraction using integer minor units.
- Supported currencies: USD, COP, CAD, EUR and GBP. COP is treated as zero-decimal; other listed currencies use two decimals.

## Data portability
- CSV imports are processed locally in the browser demo, limited to 5 MB / 5,000 rows, and require ISO dates and explicit income/expense types.
- The Transactions screen can export the demo transaction collection as a CSV file. Text cells are escaped and spreadsheet formula prefixes are neutralized. The export contains illustrative workspace data only; it is not a bank statement or a verified financial record.

## Technology
Vanilla JavaScript, HTML5, CSS3, Vite and Vitest.

## Platform foundation (in development)

The repository also contains a separate FastAPI backend in `backend/` and a React/Vite application in `frontend/`. The original root-level JavaScript demo and its GitHub Pages deployment are intentionally retained during this transition; the new application does not silently replace the existing public demo.

The backend foundation includes authenticated APIs, registry-backed currency and instrument data, exact-minor-unit ledger primitives, portfolio-lot accounting, market-data provider interfaces, and evidence-first CSV reconciliation. Backend and frontend validation are included in GitHub Actions alongside the legacy demo tests.

The API applies a five-requests-per-minute limit to registration and login endpoints. Rate limiting uses process-local memory by default; multi-instance deployments require a private shared Redis/Valkey storage URL via `RATE_LIMIT_STORAGE_URI`. These controls do not change the demo's browser-local data boundary.

The Render Blueprint in `render.yaml` describes a possible API, static frontend, and PostgreSQL deployment; it has not been deployed by this repository change. Review migrations and deployment configuration before using them with production data. No bank or brokerage connection, broker order execution, real-money transfer, or autonomous financial action is enabled.

## CI and deployment status — 2026-12-20

The latest main-branch CI run (#699, commit `cc06596`) passed all four jobs:
- Legacy demo dependency installation, high-severity npm audit, tests and production build.
- React frontend tests and production build.
- Backend compilation, SQLite migrations and tests.
- PostgreSQL 16 ledger integration tests.

The GitHub Pages deployment (#79) also completed successfully. The earlier npm Arborist install failure was not reproduced after the legacy CI job moved to Node.js 24; the install, audit, tests and build all passed in the verified run.

These are CI and GitHub Pages results, not evidence of a production API/database deployment or live financial integration. The public demo remains illustrative and browser-local.


### CI verification — 2026-12-20 (follow-up)

The Node.js 24 adjustment is now verified on `main`. FinTrack CI run #699 passed all four jobs: legacy demo install/audit/tests/build, React frontend tests/build, backend compilation/SQLite migrations/tests, and PostgreSQL 16 ledger integration. GitHub Pages deployment run #79 also succeeded for the same main commit. This verifies the CI/toolchain issue is resolved; it does not represent a production API deployment or live financial integration.


## Maintenance review — 2026-12-21

- Reviewed the legacy demo boundaries and the separate FastAPI/React platform foundation, including exact-money primitives, ledger posting/reversal logic, reconciliation, portfolio-lot, and settlement modules.
- The current `main` commit `5a48d7d` has passing CI checks for the legacy demo, React frontend, backend/SQLite tests, and PostgreSQL 16 integration; GitHub Pages deployment also passed.
- The public demo remains illustrative and browser-local. Backend financial capabilities are development foundations, not live bank/brokerage integrations or trading functionality.
- Open financial-feature and dependency PRs remain separate review work. No financial calculations, monetary schemas, migrations, production data, secrets, or hosted services were changed during this review.
- Any simplification of accounting, precision, or settlement code requires dedicated domain tests and review; no financial logic was changed as routine maintenance.

## CI verification — 2026-12-26

The previous verified `main` commit `d345a744687c13f6dc36de5b43c3f9970fffc27a` passed all four CI jobs (run #738) and its GitHub Pages deployment (run #100). The latest verified `main` commit is `01bbacbf8efbcd35bfb34b629920eea7fa273b7b` (2026-12-29): FinTrack CI [run #745](https://github.com/matteojose3112-bit/fintrack/actions/runs/52521157414) passed all four jobs, and GitHub Pages deployment [run #107](https://github.com/matteojose3112-bit/fintrack/actions/runs/52521157434) succeeded on the same commit. The four jobs cover the legacy demo install/audit/tests/build, React frontend tests/build, backend compilation/SQLite migrations/tests, and PostgreSQL 16 ledger/portfolio/settlement/reconciliation integration tests.

These are automated repository checks and a static Pages deployment only. They do not establish production API/database deployment, manual browser/accessibility QA, live bank or brokerage connections, or real-money capability. The public demo remains illustrative and browser-local. The separate platform remains subject to the security, ledger-integrity, migration, and manual-QA gates tracked in [issue #63](https://github.com/matteojose3112-bit/fintrack/issues/63). The legacy floating-point API issue [#6](https://github.com/matteojose3112-bit/fintrack/issues/6) remains open; draft PR [#60](https://github.com/matteojose3112-bit/fintrack/pull/60) documents a migration contract but does not implement the runtime migration. See [Manual QA and Release Gate](docs/MANUAL_QA.md).
