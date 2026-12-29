# FinTrack Manual QA and Release Gate

**Status:** Prepared; manual execution not yet recorded  
**Last reviewed:** 2026-12-29  
**Scope:** Public browser-local demo and separately developed API/platform foundation.

This checklist is a release gate, not evidence that testing has been performed. Record the browser, OS, viewport, date, tester, result, and evidence for each executed item. Use synthetic records only. Do not connect real bank, brokerage, payment, or personal financial accounts.

## Earlier automated baseline verified on 2026-12-27

Main commit: `d345a744687c13f6dc36de5b43c3f9970fffc27a`

- FinTrack CI run #738 passed all four jobs:
  - Legacy demo dependency install, high-severity npm audit, tests, and build.
  - React frontend tests and production build.
  - Backend compilation, SQLite migrations, and backend tests.
  - PostgreSQL 16 migrations and ledger/portfolio/settlement/reconciliation integration tests.
- GitHub Pages deployment run #100 succeeded for that same commit.

## Latest automated baseline verified on 2026-12-29

Main commit: `57b1de57d6f64ebabcdc28296d23356854e5a655`

- FinTrack CI [run #749](https://github.com/matteojose3112-bit/fintrack/actions/runs/52522912254) passed all four jobs, including PostgreSQL 16 integration.
- GitHub Pages deployment [run #111](https://github.com/matteojose3112-bit/fintrack/actions/runs/52522912173) succeeded for the same commit.

Automated CI does not establish production API/database deployment, real financial integration, or completion of manual browser/accessibility QA.

## Public browser-local demo

- [ ] Open the published Pages demo in a clean browser profile; confirm it loads without console errors.
- [ ] Verify dashboard navigation and responsive layout at desktop, tablet, and mobile widths.
- [ ] Verify empty, populated, and validation/error states for transactions, budgets, savings goals, accounts, and holdings.
- [ ] Create, edit, and delete representative synthetic transactions; reload and verify browser-local persistence.
- [ ] Verify CSV import mapping, validation preview, duplicate handling, possible-match review, and explicit confirmation.
- [ ] Verify import activity log records row outcomes without claiming tamper resistance.
- [ ] Verify CSV export escaping and formula-prefix neutralization; exported data must remain clearly illustrative.
- [ ] Create paired internal transfers; verify equal amount/currency/date, account balance changes, and exclusion from income/expense totals.
- [ ] Verify recurring rules are reminders only and do not automatically post transactions or initiate payments.
- [ ] Verify currency display and zero-decimal COP versus two-decimal currencies in the demo.
- [ ] Verify keyboard-only navigation, visible focus, labels, contrast, and chart/text alternatives.
- [ ] Confirm the UI clearly communicates that data is browser-local and no bank/brokerage/payment account is connected.

## API and platform foundation

- [ ] Review authentication, authorization, session, and account-owner boundaries before any real financial data is considered.
- [ ] Verify tenant isolation across account, transaction, import, portfolio, and reporting endpoints using synthetic users.
- [ ] Exercise invalid, oversized, malformed, duplicate, and unauthorized import requests.
- [ ] Verify idempotency, rollback, concurrent writes, and reconciliation edge cases.
- [ ] Verify ledger currency-definition references, integral minor-unit constraints, positive posting magnitudes, and documented magnitude bounds.
- [ ] Verify SQLite and PostgreSQL migration behavior from representative prior schemas; document backup/restore and rollback expectations.
- [ ] Confirm API monetary boundaries use documented exact representations and do not serialize authoritative amounts as JSON floats.
- [ ] Confirm no production account, payment, or brokerage data is used in fixtures, screenshots, or portfolio demos.

## Test record

| Date | Environment | Scope | Result | Evidence / notes |
|---|---|---|---|---|
| — | — | Manual QA | Not run | Checklist prepared; no manual result claimed. |

## Exit criteria

Manual QA is complete only when the executed checklist and evidence are recorded. Security, tenant-isolation, financial-precision, migration, and ledger-integrity requirements remain release gates. Do not claim live bank connectivity, production financial-data readiness, real-money transfers, or brokerage execution based on the public demo or CI alone.
