
from datetime import date
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from fastapi.middleware.cors import CORSMiddleware

from database import (
    create_table,
    insert_customer,
    get_all_customers,
    get_customer_by_id as db_get_customer_by_id,
    update_customer_record,
    delete_customer_record
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



create_table()


class Customer(BaseModel):
    first_name: str
    middle_name: str
    last_name: str
    sex: Literal["Male", "Female"]
    date_of_birth: date
    region: str
    zone: str
    woreda: str
    daily_sales: float = Field(gt=0)
    number_of_employees: int = Field(ge=0)

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, value: date):

        today = date.today()

        age = today.year - value.year - (
            (today.month, today.day) < (value.month, value.day)
        )

        if value >= today:
            raise ValueError("Date of birth must be in the past")

        if age > 150:
            raise ValueError("Age cannot exceed 150 years")

        return value


@app.get("/")
def home():
    return {
        "message": "Customer KYC Backend is running!"
    }


@app.post("/customers")
def create_customer(customer: Customer):

    customer_data = customer.model_dump()

    customer_data["id"] = str(uuid4())

    customer_data["date_of_birth"] = (
        customer_data["date_of_birth"].isoformat()
    )

    insert_customer(customer_data)

    return {
        "message": "Customer created successfully",
        "customer": customer_data
    }


@app.get("/customers")
def get_customers():

    customers = get_all_customers()

    return {
        "message": "Customer list retrieved successfully",
        "customers": customers
    }


@app.get("/customers/{customer_id}")
def get_customer_by_id(customer_id: str):

    customer = db_get_customer_by_id(customer_id)

    if customer:
        return {
            "message": "Customer retrieved successfully",
            "customer": customer
        }

    return {
        "message": "Customer not found"
    }


@app.put("/customers/{customer_id}")
def update_customer(
    customer_id: str,
    updated_customer: Customer
):

    customer_data = updated_customer.model_dump()

    customer_data["date_of_birth"] = (
        customer_data["date_of_birth"].isoformat()
    )

    success = update_customer_record(
        customer_id,
        customer_data
    )

    if success:
        return {
            "message": "Customer updated successfully",
            "customer": db_get_customer_by_id(customer_id)
        }

    return {
        "message": "Customer not found"
    }


@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: str):

    success = delete_customer_record(customer_id)

    if success:
        return {
            "message": "Customer deleted successfully"
        }

    return {
        "message": "Customer not found"
    }
