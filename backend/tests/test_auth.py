from datetime import date


def test_register_login_and_current_user(client):
    client.headers.pop("Authorization")
    registered = client.post("/api/auth/register", json={"email": "new@example.com", "password": "securepass123"})
    assert registered.status_code == 201
    token = registered.json()["access_token"]
    assert registered.json()["user"]["email"] == "new@example.com"

    client.headers["Authorization"] = f"Bearer {token}"
    current = client.get("/api/auth/me")
    assert current.status_code == 200
    assert current.json()["email"] == "new@example.com"

    logged_in = client.post("/api/auth/login", data={"username": "new@example.com", "password": "securepass123"})
    assert logged_in.status_code == 200
    assert logged_in.json()["user"]["email"] == "new@example.com"


def test_registration_validation_and_duplicate_email(client):
    client.headers.pop("Authorization")
    assert client.post("/api/auth/register", json={"email": "invalid", "password": "securepass123"}).status_code == 422
    assert client.post("/api/auth/register", json={"email": "weak@example.com", "password": "short"}).status_code == 422
    duplicate = client.post("/api/auth/register", json={"email": "tester@example.com", "password": "securepass123"})
    assert duplicate.status_code == 409


def test_financial_routes_require_authentication(client):
    client.headers.pop("Authorization")
    assert client.get("/api/summary").status_code == 401
    assert client.get("/api/transactions").status_code == 401
    assert client.post("/api/budgets", json={"category": "Food", "limit": 100}).status_code == 401


def test_financial_records_are_isolated_between_users(client):
    # The fixture authenticates the first account before yielding the client.
    first_transaction = client.post("/api/transactions", json={
        "title": "Private salary",
        "amount": "4200.00",
        "currency": "USD",
        "type": "income",
        "category": "Salary",
        "date": date.today().isoformat(),
    })
    assert first_transaction.status_code == 201
    transaction_id = first_transaction.json()["id"]

    first_budget = client.post("/api/budgets", json={"category": "Housing", "limit": "1200.00", "currency": "USD"})
    assert first_budget.status_code == 201

    first_goal = client.post("/api/goals", json={"name": "Private goal", "target_amount": "5000.00", "currency": "USD"})
    assert first_goal.status_code == 201
    goal_id = first_goal.json()["id"]

    second_account = client.post("/api/auth/register", json={
        "email": "second@example.com",
        "password": "another-secure-pass",
    })
    assert second_account.status_code == 201
    first_token = client.headers["Authorization"]
    client.headers["Authorization"] = f"Bearer {second_account.json()['access_token']}"

    assert client.get("/api/transactions").json() == []
    assert client.get("/api/budgets").json() == []
    assert client.get("/api/goals").json() == []

    summary = client.get("/api/summary")
    assert summary.status_code == 200
    assert summary.json()["currencies"] == []
    assert summary.json()["unresolved_transactions"] == 0

    exported = client.get("/api/export/transactions")
    assert exported.status_code == 200
    assert "Private salary" not in exported.text

    # Account two cannot mutate account one's records by guessing their IDs.
    assert client.delete(f"/api/transactions/{transaction_id}").status_code == 404
    assert client.post(f"/api/goals/{goal_id}/contribute", json={"amount": "100.00"}).status_code == 404

    # The same budget category is valid in a separate account.
    second_budget = client.post("/api/budgets", json={"category": "Housing", "limit": "800.00", "currency": "USD"})
    assert second_budget.status_code == 201

    # Switching back confirms the original account's records remain intact.
    client.headers["Authorization"] = first_token
    assert [item["id"] for item in client.get("/api/transactions").json()] == [transaction_id]
    assert [item["category"] for item in client.get("/api/budgets").json()] == ["Housing"]
    assert client.get("/api/goals").json()[0]["id"] == goal_id
    assert client.get("/api/goals").json()[0]["saved_amount"] == "0.00"
