from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any


def parse_amount(value: Any) -> Decimal | None:
    """Parse a monetary value safely. Returns None for blank/invalid input."""
    if value is None or str(value).strip() == "":
        return None
    cleaned = str(value).replace(",", "").replace("₹", "").strip()
    try:
        return Decimal(cleaned).quantize(Decimal("0.01"))
    except InvalidOperation:
        return None


def validate_invoice(payload: dict) -> list[str]:
    """Return validation issues; do not silently invent missing values."""
    issues = []
    bill_date = payload.get("bill_date")
    if bill_date:
        try:
            date.fromisoformat(str(bill_date))
        except ValueError:
            issues.append("Bill date must use YYYY-MM-DD format.")

    total = parse_amount(payload.get("total_amount"))
    if payload.get("total_amount") not in (None, "") and total is None:
        issues.append("Total amount is not a valid number.")

    if not payload.get("vendor_name"):
        issues.append("Vendor name is missing.")
    if total is None:
        issues.append("Total amount is missing or invalid.")
    return issues
