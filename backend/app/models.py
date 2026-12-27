from sqlalchemy import Column, Date, ForeignKey, Integer, String, Text, UniqueConstraint
from .database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(254), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)


class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(160), nullable=False)
    amount = Column(Text, nullable=False)
    currency = Column(String(3), nullable=True)
    type = Column(String(10), nullable=False)
    category = Column(String(80), nullable=False, default="Other")
    date = Column(Date, nullable=False)


class Budget(Base):
    __tablename__ = "budgets"
    __table_args__ = (UniqueConstraint("user_id", "category", "currency", name="uq_budget_user_category_currency"),)
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    category = Column(String(80), nullable=False)
    limit = Column(Text, nullable=False)
    currency = Column(String(3), nullable=True)


class Goal(Base):
    __tablename__ = "goals"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(120), nullable=False)
    target_amount = Column(Text, nullable=False)
    saved_amount = Column(Text, nullable=False, default="0")
    currency = Column(String(3), nullable=True)


# Register Aurelius persistence tables on the shared metadata used by Alembic.
from app.persistence import models as aurelius_persistence_models  # noqa: F401,E402
from app.persistence import instrument_models as aurelius_instrument_models  # noqa: F401,E402
from app.persistence import portfolio_models as aurelius_portfolio_models  # noqa: F401,E402
from app.persistence import settlement_models as aurelius_settlement_models  # noqa: F401,E402
