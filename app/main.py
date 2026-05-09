import time
from datetime import datetime
from fastapi import FastAPI, HTTPException, Request, security
from db import create_all_tables
from models import Customer, Transaction, Invoice, CustomerCreate
from .routes import customer, transaction, plans
import zoneinfo
from typing import Annotated
from fastapi import Depends
from fastapi import status

app = FastAPI(lifespan=create_all_tables)

app.include_router(customer.router)
app.include_router(transaction.router)
app.include_router(plans.router)

@app.middleware("http")
async def log_request_time(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Request: {request.url} completed in {process_time:.4f} seconds")
    return response

security_scheme = security.HTTPBasic()

@app.get("/")
async def root(credentials: Annotated[security.HTTPBasicCredentials, Depends(security_scheme)]):
    print(f"User: {credentials.username}")
    if credentials.username == "g" and credentials.password == "12345678":
        return {"mensaje": f"Hola, {credentials.username}"}
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

current_id = 0

country_timezones =   {
    "CO": "America/Bogota",
    "MX": "America/Mexico_City",
    "AR": "America/Argentina/Buenos_Aires",
    "BR": "America/Sao_Paulo",
    "PE": "America/Lima",
}

@app.get("/time/{iso_code}")
async def time1(iso_code: str):
    iso = iso_code.upper()
    timezone = country_timezones.get(iso)
    tz = zoneinfo.ZoneInfo(timezone)
    return {"time": datetime.now(tz).isoformat()}



db_customers: list[Customer] = []




@app.post("/invoices/")
async def create_invoice(invoice_data: Invoice):
    return invoice_data

