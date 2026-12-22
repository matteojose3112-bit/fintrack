from datetime import date
from pydantic import BaseModel, EmailStr, Field, StrictStr, model_validator

from .domain.legacy_money import LegacyMoney


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    id: int
    email: EmailStr


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class ExactAmount(BaseModel):
    amount: StrictStr
    currency: StrictStr

    @model_validator(mode="after")
    def validate_money(self):
        self.currency = self.currency.upper()
        LegacyMoney.parse(self.amount, self.currency)
        return self


class TransactionCreate(ExactAmount):
    title: str = Field(min_length=1, max_length=160)
    type: str
    category: str = Field(default="Other", max_length=80)
    date: date


class BudgetCreate(BaseModel):
    category: str = Field(min_length=1, max_length=80)
    limit: StrictStr
    currency: StrictStr

    @model_validator(mode="after")
    def validate_money(self):
        self.currency = self.currency.upper()
        LegacyMoney.parse(self.limit, self.currency)
        return self


class GoalCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    target_amount: StrictStr
    currency: StrictStr

    @model_validator(mode="after")
    def validate_money(self):
        self.currency = self.currency.upper()
        LegacyMoney.parse(self.target_amount, self.currency)
        return self


class Contribution(BaseModel):
    amount: StrictStr
