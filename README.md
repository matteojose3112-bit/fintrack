# FinTrack

**Personal finance, made clearer.**

A responsive personal finance dashboard concept for cash flow, transactions, budgets, savings goals, accounts and investment holdings.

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


## Documentation maintenance — 2026-11-27

FinTrack remains a browser-local portfolio demo using illustrative data. Account-linked ledger calculations, exact-precision money utilities, paired transfers, recurring-rule reminders, reviewed CSV import/reconciliation, local import audit history, and spreadsheet-safe export are implemented. Production authentication, hosted user-specific persistence, live bank/brokerage feeds, market pricing, and trade execution are not provided. Recurring rules do not post transactions automatically.


## Platform foundation (in development)

The repository now also contains a separate FastAPI backend in `backend/` and a React/Vite application in `frontend/`. The original root-level JavaScript demo and its GitHub Pages deployment are intentionally retained during this transition; the new application does not silently replace the existing public demo.

The backend foundation includes authenticated APIs, registry-backed currency and instrument data, exact-minor-unit ledger primitives, portfolio-lot accounting, market-data provider interfaces, and evidence-first CSV reconciliation. Backend and frontend validation are included in GitHub Actions alongside the legacy demo tests.

The API also applies a five-requests-per-minute limit to registration and login, and neutralizes spreadsheet formula prefixes in backend CSV exports. Rate limiting uses process-local memory by default; multi-instance deployments require a private shared Redis/Valkey storage URL via `RATE_LIMIT_STORAGE_URI`. These controls do not change the demo's browser-local data boundary.

### Run the new services locally

```bash
# Backend
python -m venv .venv
# Activate the environment, then:
pip install -r backend/requirements.txt
cd backend
alembic upgrade head
uvicorn app.main:app --reload

# Frontend (in another terminal)
cd frontend
npm install
npm run dev
```

The Render Blueprint in `render.yaml` describes a possible API, static frontend, and PostgreSQL deployment; it has not been deployed by this repository change. Review migrations and deployment configuration before using it with production data. No bank or brokerage connection, broker order execution, real-money transfer, or autonomous financial action is enabled.


## Maintenance review — 2026-12-20

The 2026-12-19 CI run passed backend compilation/migrations/tests, React frontend tests/build, and PostgreSQL 16 integration tests. The legacy root demo job stopped at dependency installation with an npm Arborist error (`Cannot read properties of null (reading 'edgesOut')`), so its tests and build did not run. GitHub Pages deployment succeeded. This is an unresolved CI/tooling issue, not a confirmed application test failure. The public demo remains illustrative and browser-local; no live bank/brokerage connection or trade execution is enabled.


### CI toolchain adjustment — 2026-12-20

The legacy demo CI job now uses Node.js 24 so its install step runs with the newer npm 11 toolchain rather than Node 22's npm 10. This targets the observed npm Arborist `edgesOut` resolver crash; the workflow must complete successfully before the issue is considered verified as resolved.
