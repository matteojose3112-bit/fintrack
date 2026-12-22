from datetime import date


def test_health_endpoint(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_currency_registry_endpoint(client):
    currencies = {item["code"]: item["exponent"] for item in client.get("/api/currencies").json()}
    assert currencies["USD"] == 2
    assert currencies["COP"] == 2
    assert currencies["JPY"] == 0
    assert currencies["KWD"] == 3


def test_transaction_lifecycle_and_currency_summary(client):
    payload = {
        "title": "Monthly salary", "amount": "2500.00", "currency": "USD",
        "type": "income", "category": "Salary", "date": date.today().isoformat(),
    }
    created = client.post("/api/transactions", json=payload)
    assert created.status_code == 201
    transaction = created.json()
    assert transaction["amount"] == "2500.00"
    assert transaction["currency"] == "USD"

    expense = {**payload, "title": "Groceries", "amount": "350.25", "type": "expense", "category": "Food"}
    assert client.post("/api/transactions", json=expense).status_code == 201
    listed = client.get("/api/transactions")
    assert listed.status_code == 200
    assert len(listed.json()) == 2

    summary = client.get("/api/summary").json()
    usd = next(item for item in summary["currencies"] if item["currency"] == "USD")
    assert usd["income"] == "2500.00"
    assert usd["expenses"] == "350.25"
    assert usd["balance"] == "2149.75"
    assert usd["savings_rate"] == 86.0
    assert usd["categories"] == [{"category": "Food", "amount": "350.25"}]

    deleted = client.delete(f"/api/transactions/{transaction['id']}")
    assert deleted.status_code == 200
    assert deleted.json() == {"deleted": transaction["id"]}
    assert len(client.get("/api/transactions").json()) == 1


def test_transaction_rejects_json_numbers_and_excess_precision(client):
    base = {"title": "Exact", "type": "expense", "category": "Other", "date": date.today().isoformat()}
    assert client.post("/api/transactions", json={**base, "amount": 1.25, "currency": "USD"}).status_code == 422
    assert client.post("/api/transactions", json={**base, "amount": "1.251", "currency": "USD"}).status_code == 422
    assert client.post("/api/transactions", json={**base, "amount": "1", "currency": "ZZZ"}).status_code == 422
    assert client.post("/api/transactions", json={**base, "amount": "1", "currency": "JPY"}).status_code == 201


def test_summary_never_combines_currencies(client):
    base = {"title": "Entry", "type": "income", "category": "Other", "date": date.today().isoformat()}
    client.post("/api/transactions", json={**base, "amount": "100.00", "currency": "USD"})
    client.post("/api/transactions", json={**base, "amount": "100.00", "currency": "COP"})
    summary = client.get("/api/summary").json()
    assert {item["currency"] for item in summary["currencies"]} == {"USD", "COP"}
    assert all(item["balance"] == "100.00" for item in summary["currencies"])


def test_budget_currency_and_duplicate_protection(client):
    payload = {"category": "Food", "limit": "500.00", "currency": "USD"}
    created = client.post("/api/budgets", json=payload)
    assert created.status_code == 201
    assert created.json()["limit"] == "500.00"
    assert created.json()["spent"] == "0.00"
    assert client.post("/api/budgets", json=payload).status_code == 409
    other_currency = client.post("/api/budgets", json={**payload, "currency": "COP"})
    assert other_currency.status_code == 201
    assert len(client.get("/api/budgets").json()) == 2


def test_savings_goal_and_exact_contribution(client):
    created = client.post("/api/goals", json={"name": "Emergency fund", "target_amount": "1000.00", "currency": "USD"})
    assert created.status_code == 201
    goal_id = created.json()["id"]
    assert created.json()["saved_amount"] == "0.00"
    contribution = client.post(f"/api/goals/{goal_id}/contribute", json={"amount": "125.35"})
    assert contribution.status_code == 200
    assert contribution.json()["saved_amount"] == "125.35"
    assert client.post(f"/api/goals/{goal_id}/contribute", json={"amount": 1.2}).status_code == 422
    assert len(client.get("/api/goals").json()) == 1
    assert client.post("/api/goals/999/contribute", json={"amount": "10.00"}).status_code == 404


def test_csv_export_includes_currency_and_exact_amount(client):
    client.post("/api/transactions", json={
        "title": "Consulting", "amount": "800.25", "currency": "USD",
        "type": "income", "category": "Work", "date": date.today().isoformat(),
    })
    response = client.get("/api/export/transactions")
    assert response.status_code == 200
    assert "text/csv" in response.headers["content-type"]
    assert "Date,Description,Type,Category,Amount,Currency" in response.text
    assert "800.25,USD" in response.text
    assert "Consulting" in response.text


def test_csv_export_escapes_spreadsheet_formulas(client):
    client.post("/api/transactions", json={
        "title": '=HYPERLINK("https://example.com","open")', "amount": "25.00",
        "currency": "USD", "type": "expense", "category": "+SUM(1,2)",
        "date": date.today().isoformat(),
    })
    client.post("/api/transactions", json={
        "title": "\t=1+1", "amount": "5.00", "currency": "USD",
        "type": "expense", "category": "Other", "date": date.today().isoformat(),
    })
    response = client.get("/api/export/transactions")
    assert response.status_code == 200
    assert "'=HYPERLINK" in response.text
    assert "'+SUM" in response.text
    assert "'\t=1+1" in response.text


def test_login_is_rate_limited(client):
    for _ in range(5):
        response = client.post("/api/auth/login", data={"username": "tester@example.com", "password": "incorrect-password"})
        assert response.status_code == 401
    assert client.post("/api/auth/login", data={"username": "tester@example.com", "password": "incorrect-password"}).status_code == 429


def test_registration_is_rate_limited(client):
    for attempt in range(5):
        response = client.post("/api/auth/register", json={"email": f"new-user-{attempt}@example.com", "password": "securepass123"})
        assert response.status_code == 201
    assert client.post("/api/auth/register", json={"email": "sixth-user@example.com", "password": "securepass123"}).status_code == 429
