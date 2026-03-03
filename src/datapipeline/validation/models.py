from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional
from datetime import datetime


class Product(BaseModel):
    product_id: str = Field(..., min_length=3)
    name: str
    # Positive quantity rule
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    # ISO country validation
    origin_country_code: str = Field(..., min_length=2, max_length=2)

    @field_validator("origin_country_code")
    @classmethod
    def validate_iso_country(cls, v: str) -> str:
        if not v.isupper():
            raise ValueError("Country code must be uppercase ISO format")
        return v


class Transaction(BaseModel):
    transaction_id: str
    product_id: str
    customer_id: str
    amount: float
    timestamp: datetime

    # Cross-field rules
    @model_validator(mode="after")
    def check_transaction_logic(self) -> "Transaction":
        if self.amount <= 0:
            raise ValueError("Transaction amount must be positive")
        return self
