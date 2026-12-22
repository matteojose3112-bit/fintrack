import csv
import io
import os
from calendar import month_abbr
from datetime import date
from decimal import Decimal

from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import func, text
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session

from .api.ledger import router as aurelius_ledger_router
from .api.reconciliation import router as fintrack_reconciliation_router
from .auth import create_access_token, get_current_user, hash_password, verify_password
from .database import get_db
from .domain.currency import DEFAULT_CURRENCY_REGISTRY
from .domain.legacy_money import LegacyMoney, decimal_text
from .models import Budget, Goal, Transaction, User
from .schemas import AuthResponse, BudgetCreate, Contribution, GoalCreate, RegisterRequest, TransactionCreate, UserResponse

limiter = Limiter(key_func=get_remote_address, storage_uri=os.getenv("RATE_LIMIT_STORAGE_URI", "memory://"))
app = FastAPI(title="FinTrack API", version="2.2.0", description="Personal finance and budgeting API")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
allowed_origins = [origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if origin.strip()]
app.add_middleware(CORSMiddleware, allow_origins=allowed_origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(aurelius_ledger_router)
app.include_router(fintrack_reconciliation_router)


def month_range(year: int, month: int):
    start = date(year, month, 1)
    end = date(year + (month == 12), 1 if month == 12 else month + 1, 1)
    return start, end


def auth_response(user: User):
    return {"access_token": create_access_token(user), "token_type": "bearer", "user": {"id": user.id, "email": user.email}}


def csv_safe_text(value: str) -> str:
    if value.lstrip(" \t\r\n")[:1] in {"=", "+", "-", "@"}:
        return f"'{value}"
    return value


def serialize_transaction(item):
    return {"id": item.id, "title": item.title, "amount": str(item.amount), "currency": item.currency,
            "currency_resolved": item.currency is not None, "type": item.type, "category": item.category,
            "date": item.date.isoformat()}


def serialize_budget(item, db, user_id):
    spent = None
    if item.currency is not None:
        today = date.today()
        start, end = month_range(today.year, today.month)
        rows = db.query(Transaction.amount).filter(
            Transaction.user_id == user_id, Transaction.type == "expense",
            Transaction.category == item.category, Transaction.currency == item.currency,
            Transaction.date >= start, Transaction.date < end,
        ).all()
        spent = decimal_text(sum((Decimal(row[0]) for row in rows), Decimal(0)), item.currency)
    return {"id": item.id, "category": item.category, "limit": str(item.limit),
            "currency": item.currency, "spent": spent}


def serialize_goal(item):
    return {"id": item.id, "name": item.name, "target_amount": str(item.target_amount),
            "saved_amount": str(item.saved_amount), "currency": item.currency}


@app.get("/")
def root():
    return {"name": "FinTrack API", "docs": "/docs", "status": "online"}


@app.get("/api/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}


@app.get("/api/currencies")
def list_currencies():
    return [{"code": code, "exponent": exponent} for code, exponent in sorted(DEFAULT_CURRENCY_REGISTRY.current_money_units.items())]


@app.post("/api/auth/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit("5/minute")
def register(request: Request, payload: RegisterRequest, db: Session = Depends(get_db)):
    email = payload.email.lower()
    if db.query(User).filter(func.lower(User.email) == email).first():
        raise HTTPException(status_code=409, detail="An account with this email already exists")
    user = User(email=email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return auth_response(user)


@app.post("/api/auth/login", response_model=AuthResponse)
@limiter.limit("5/minute")
def login(request: Request, form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(func.lower(User.email) == form.username.lower()).first()
    if user is None or not verify_password(form.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect email or password", headers={"WWW-Authenticate": "Bearer"})
    return auth_response(user)


@app.get("/api/auth/me", response_model=UserResponse)
def current_account(user: User = Depends(get_current_user)):
    return {"id": user.id, "email": user.email}


@app.get("/api/summary")
def summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    today = date.today()
    start, end = month_range(today.year, today.month)
    rows = db.query(Transaction).filter(Transaction.user_id == user.id).all()
    unresolved_count = sum(1 for row in rows if row.currency is None)
    grouped = {}
    for row in rows:
        if row.currency is not None:
            grouped.setdefault(row.currency, []).append(row)

    currencies = []
    for currency, items in sorted(grouped.items()):
        def total(kind, lower=None, upper=None):
            selected = [x for x in items if x.type == kind and (lower is None or x.date >= lower) and (upper is None or x.date < upper)]
            return sum((Decimal(x.amount) for x in selected), Decimal(0))

        income = total("income", start, end)
        expenses = total("expense", start, end)
        all_income, all_expenses = total("income"), total("expense")
        monthly = []
        for offset in range(5, -1, -1):
            month_num, year = today.month - offset, today.year
            while month_num <= 0:
                month_num += 12
                year -= 1
            month_start, month_end = month_range(year, month_num)
            monthly.append({"month": month_abbr[month_num],
                            "income": decimal_text(total("income", month_start, month_end), currency),
                            "expenses": decimal_text(total("expense", month_start, month_end), currency)})
        category_totals = {}
        for item in items:
            if item.type == "expense" and start <= item.date < end:
                category_totals[item.category] = category_totals.get(item.category, Decimal(0)) + Decimal(item.amount)
        categories = [{"category": name, "amount": decimal_text(value, currency)}
                      for name, value in sorted(category_totals.items(), key=lambda pair: pair[1], reverse=True)]
        currencies.append({
            "currency": currency, "balance": decimal_text(all_income - all_expenses, currency),
            "income": decimal_text(income, currency), "expenses": decimal_text(expenses, currency),
            "savings_rate": round(max(0, (income - expenses) / income * 100), 1) if income else 0,
            "monthly": monthly, "categories": categories,
        })
    return {"currencies": currencies, "unresolved_transactions": unresolved_count}


@app.get("/api/transactions")
def list_transactions(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    items = db.query(Transaction).filter(Transaction.user_id == user.id).order_by(Transaction.date.desc(), Transaction.id.desc()).all()
    return [serialize_transaction(item) for item in items]


@app.post("/api/transactions", status_code=201)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if payload.type not in ("income", "expense"):
        raise HTTPException(422, "type must be income or expense")
    item = Transaction(**payload.model_dump(), user_id=user.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return serialize_transaction(item)


@app.delete("/api/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    item = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == user.id).first()
    if not item:
        raise HTTPException(404, "Transaction not found")
    db.delete(item)
    db.commit()
    return {"deleted": transaction_id}


@app.get("/api/budgets")
def list_budgets(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    items = db.query(Budget).filter(Budget.user_id == user.id).order_by(Budget.category).all()
    return [serialize_budget(item, db, user.id) for item in items]


@app.post("/api/budgets", status_code=201)
def create_budget(payload: BudgetCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    existing = db.query(Budget).filter(Budget.user_id == user.id, Budget.category == payload.category, Budget.currency == payload.currency).first()
    if existing:
        raise HTTPException(409, "A budget already exists for this category and currency")
    item = Budget(category=payload.category, limit=payload.limit, currency=payload.currency, user_id=user.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return serialize_budget(item, db, user.id)


@app.get("/api/goals")
def list_goals(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    items = db.query(Goal).filter(Goal.user_id == user.id).order_by(Goal.id.desc()).all()
    return [serialize_goal(item) for item in items]


@app.post("/api/goals", status_code=201)
def create_goal(payload: GoalCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    item = Goal(user_id=user.id, name=payload.name, target_amount=payload.target_amount,
                saved_amount=decimal_text(Decimal(0), payload.currency), currency=payload.currency)
    db.add(item)
    db.commit()
    db.refresh(item)
    return serialize_goal(item)


@app.post("/api/goals/{goal_id}/contribute")
def contribute(goal_id: int, payload: Contribution, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    item = db.query(Goal).filter(Goal.id == goal_id, Goal.user_id == user.id).first()
    if not item:
        raise HTTPException(404, "Goal not found")
    if item.currency is None:
        raise HTTPException(409, "This historical goal has no currency. Assign its currency before contributing.")
    try:
        contribution = LegacyMoney.parse(payload.amount, item.currency)
    except (TypeError, ValueError) as exc:
        raise HTTPException(422, str(exc)) from exc
    item.saved_amount = decimal_text(Decimal(item.saved_amount) + contribution.amount, item.currency)
    db.commit()
    db.refresh(item)
    return serialize_goal(item)


@app.get("/api/export/transactions")
def export_transactions(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Date", "Description", "Type", "Category", "Amount", "Currency"])
    items = db.query(Transaction).filter(Transaction.user_id == user.id).order_by(Transaction.date.desc()).all()
    for item in items:
        writer.writerow([item.date.isoformat(), csv_safe_text(item.title), item.type, csv_safe_text(item.category),
                         str(item.amount), item.currency or "UNRESOLVED"])
    output.seek(0)
    return StreamingResponse(iter([output.getvalue()]), media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=fintrack-transactions.csv"})
