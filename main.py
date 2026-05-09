from datetime import datetime
from fastapi import FastAPI
from db import SessionDep, create_all_tables
from models import Customer, Transaction, Invoice, CustomerCreate
import zoneinfo

app = FastAPI(lifespan=create_all_tables)

@app.get("/")
async def root():
    return {"message": "Hello, World!"}

current_id = 0

country_timezones =   {
    "CO": "America/Bogota",
    "MX": "America/Mexico_City",
    "AR": "America/Argentina/Buenos_Aires",
    "BR": "America/Sao_Paulo",
    "PE": "America/Lima",
}

@app.get("/time/{iso_code}")
async def time(iso_code: str):
    iso = iso_code.upper()
    timezone = country_timezones.get(iso)
    tz = zoneinfo.ZoneInfo(timezone)
    return {"time": datetime.now(tz).isoformat()}



db_customers: list[Customer] = []


@app.post("/customers", response_model=Customer)
async def create_customer(customer_data: CustomerCreate, session: SessionDep):
    customer = Customer.model_validate(customer_data.model_dump())
    # Ausmiendo que hace base de datos
    customer.id = len(db_customers)
    db_customers.append(customer)
    return customer


@app.get("/customers", response_model=list[Customer])
async def list_customer():
    return db_customers

@app.post("/transactions/")
async def create_transaction(transaction_data: Transaction):
    return transaction_data

@app.post("/invoices/")
async def create_invoice(invoice_data: Invoice):
    return invoice_data

