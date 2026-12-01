
import uuid
from datetime import date
from decimal import Decimal, InvalidOperation

from services.databricks_connection import get_connection


# Databricks table
INVOICES_TABLE = "workspace.invoice_manager.invoices"


def _to_decimal(value):
    """Convert numeric values safely to Decimal."""
    if value is None or value == "":
        return None

    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(f"Invalid monetary value: {value}")


def _to_date(value):
    """Convert an ISO date string into a Python date."""
    if value is None or value == "":
        return None

    if isinstance(value, date):
        return value

    return date.fromisoformat(str(value))


def insert_invoice(invoice_data):
    """
    Insert a new invoice into the invoices table.

    Args:
        invoice_data (dict): Invoice details.

    Returns:
        str: Generated invoice_id.
    """

    # Validate required field
    user_id = invoice_data.get("user_id")

    if not user_id:
        raise ValueError("user_id is required.")

    # Generate unique invoice ID
    invoice_id = str(uuid.uuid4())

    query = f"""
        INSERT INTO {INVOICES_TABLE} (
            invoice_id,
            user_id,
            invoice_number,
            vendor_name,
            bill_name,
            bill_date,
            description,
            category,
            subtotal,
            tax_amount,
            discount,
            total_amount,
            currency,
            payment_status,
            processing_status,
            created_at,
            updated_at
        )
        VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?, CURRENT_TIMESTAMP(), CURRENT_TIMESTAMP()
        )
    """

    values = (
        invoice_id,
        user_id,
        invoice_data.get("invoice_number"),
        invoice_data.get("vendor_name"),
        invoice_data.get("bill_name"),
        _to_date(invoice_data.get("bill_date")),
        invoice_data.get("description"),
        invoice_data.get("category"),
        _to_decimal(invoice_data.get("subtotal")),
        _to_decimal(invoice_data.get("tax_amount")),
        _to_decimal(invoice_data.get("discount")),
        _to_decimal(invoice_data.get("total_amount")),
        invoice_data.get("currency", "INR"),
        invoice_data.get("payment_status"),
        invoice_data.get("processing_status", "PENDING"),
    )

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(query, values)

        return invoice_id

    except Exception as error:
        raise RuntimeError(
            f"Failed to insert invoice: {error}"
        ) from error

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()



def insert_invoice_items(invoice_id, user_id, items):
    """
    Insert multiple items associated with an invoice.

    Args:
        invoice_id (str): Parent invoice ID.
        user_id (str): Owner of the invoice.
        items (list): List of item dictionaries.

    Returns:
        list: Generated item IDs.
    """

    if not isinstance(items, list):
        raise ValueError("items must be a list.")

    if not invoice_id:
        raise ValueError("invoice_id is required.")

    if not user_id:
        raise ValueError("user_id is required.")

    if not items:
        return []

    query = """
        INSERT INTO workspace.invoice_manager.invoice_items (
            item_id,
            invoice_id,
            user_id,
            item_description,
            quantity,
            unit_price,
            amount
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    item_ids = []
    values = []

    for item in items:

        if not isinstance(item, dict):
            raise ValueError("Each item must be a dictionary.")

        description = item.get("item_description")

        if not description:
            raise ValueError("Every item must have a description.")

        try:
            quantity = Decimal(str(item["quantity"]))
            unit_price = Decimal(str(item["unit_price"]))
            amount = Decimal(str(item["amount"]))

        except (KeyError, InvalidOperation, TypeError, ValueError):
            raise ValueError(
                "Each item must have valid quantity, unit_price and amount."
            )

        if not all(v.is_finite() for v in (quantity, unit_price, amount)):
            raise ValueError("Item values must be finite numbers.")

        if quantity <= 0:
            raise ValueError("Item quantity must be greater than zero.")

        if unit_price < 0 or amount < 0:
            raise ValueError("Price and amount cannot be negative.")

        item_id = str(uuid.uuid4())
        item_ids.append(item_id)

        values.append((
            item_id,
            invoice_id,
            user_id,
            description,
            quantity,
            unit_price,
            amount
        ))

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        for item_values in values:
            cursor.execute(query, item_values)

        return item_ids

    except Exception as error:
        raise RuntimeError(
            f"Failed to insert invoice items: {error}"
        ) from error

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()
