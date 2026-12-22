import os
import sqlite3
import subprocess
import sys
from pathlib import Path


def test_sqlite_migration_preserves_legacy_values_and_leaves_currency_unresolved(tmp_path):
    backend = Path(__file__).resolve().parents[1]
    database = tmp_path / "legacy-migration.db"
    env = {**os.environ, "DATABASE_URL": f"sqlite:///{database}"}

    subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "0010_reconciliation_matches"],
        cwd=backend, env=env, check=True, capture_output=True, text=True,
    )
    with sqlite3.connect(database) as connection:
        connection.execute(
            "INSERT INTO users (id, email, password_hash) VALUES (1, 'migration@example.com', 'hash')"
        )
        connection.execute(
            "INSERT INTO transactions (id, user_id, title, amount, type, category, date) "
            "VALUES (1, 1, 'Legacy', 12.34, 'expense', 'Food', '2026-01-02')"
        )
        connection.execute(
            'INSERT INTO budgets (id, user_id, category, "limit") VALUES (1, 1, "Food", 99.95)'
        )
        connection.execute(
            "INSERT INTO goals (id, user_id, name, target_amount, saved_amount) "
            "VALUES (1, 1, 'Reserve', 1000.25, 10.50)"
        )

    subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "head"],
        cwd=backend, env=env, check=True, capture_output=True, text=True,
    )
    with sqlite3.connect(database) as connection:
        transaction = connection.execute(
            "SELECT amount, currency, typeof(amount) FROM transactions WHERE id = 1"
        ).fetchone()
        budget = connection.execute(
            'SELECT "limit", currency, typeof("limit") FROM budgets WHERE id = 1'
        ).fetchone()
        goal = connection.execute(
            "SELECT target_amount, saved_amount, currency FROM goals WHERE id = 1"
        ).fetchone()

    assert transaction == ("12.34", None, "text")
    assert budget == ("99.95", None, "text")
    assert goal == ("1000.25", "10.5", None)
