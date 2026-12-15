from fastapi import FastAPI, HTTPException
from pathlib import Path
import csv
from decimal import Decimal, InvalidOperation

app = FastAPI(
    title="SWYNEX Invoice Reporting API",
    description="API for generating invoice summaries by customer",
    version="1.0"
)

DATA_FILE = Path(__file__).parent / "validated_invoices.csv"


def load_invoices():
    if not DATA_FILE.exists():
        raise HTTPException(
            status_code=500,
            detail="Invoice data file is missing"
        )

    with open(DATA_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)


def to_decimal(value):
    try:
        return Decimal(value or "0")
    except InvalidOperation:
        return Decimal("0")


@app.get("/")
def home():
    return {"message": "SWYNEX Reporting API is running"}


@app.get("/summary")
def all_customer_summaries():
    invoices = load_invoices()

    if not invoices:
        raise HTTPException(
            status_code=404,
            detail="No invoice records found"
        )

    summaries = {}

    for invoice in invoices:
        customer = invoice["customer_code"]

        if customer not in summaries:
            summaries[customer] = {
                "customer_code": customer,
                "invoice_count": 0,
                "total_quantity": 0,
                "subtotal": Decimal("0"),
                "tax_amount": Decimal("0"),
                "invoice_total": Decimal("0")
            }

        summary = summaries[customer]
        summary["invoice_count"] += 1
        summary["total_quantity"] += int(invoice["quantity"])
        summary["subtotal"] += to_decimal(invoice["subtotal"])
        summary["tax_amount"] += to_decimal(invoice["tax_amount"])
        summary["invoice_total"] += to_decimal(invoice["invoice_total"])

    return {
        "total_invoices": len(invoices),
        "total_customers": len(summaries),
        "customer_summaries": [
            {
                **summary,
                "subtotal": str(summary["subtotal"].quantize(Decimal("0.01"))),
                "tax_amount": str(summary["tax_amount"].quantize(Decimal("0.01"))),
                "invoice_total": str(summary["invoice_total"].quantize(Decimal("0.01")))
            }
            for summary in summaries.values()
        ]
    }


@app.get("/summary/customer/{customer_code}")
def customer_summary(customer_code: str):
    if not customer_code.strip():
        raise HTTPException(status_code=400, detail="Customer code cannot be empty")

    invoices = load_invoices()

    matching = [
        invoice for invoice in invoices
        if invoice["customer_code"].casefold() == customer_code.strip().casefold()
    ]

    if not matching:
        raise HTTPException(status_code=404, detail="Customer not found")

    subtotal = sum(
        (to_decimal(row["subtotal"]) for row in matching),
        Decimal("0")
    )
    tax_amount = sum(
        (to_decimal(row["tax_amount"]) for row in matching),
        Decimal("0")
    )
    invoice_total = sum(
        (to_decimal(row["invoice_total"]) for row in matching),
        Decimal("0")
    )

    return {
        "customer_code": customer_code,
        "invoice_count": len(matching),
        "total_quantity": sum(int(row["quantity"]) for row in matching),
        "subtotal": str(subtotal.quantize(Decimal("0.01"))),
        "tax_amount": str(tax_amount.quantize(Decimal("0.01"))),
        "invoice_total": str(invoice_total.quantize(Decimal("0.01")))
    }