-- Initial logical schema. We will adapt data types and constraints
-- after confirming the available Databricks SQL features.

CREATE TABLE IF NOT EXISTS invoices (
    invoice_id STRING,
    owner_id STRING,
    invoice_number STRING,
    bill_name STRING,
    vendor_name STRING,
    bill_date DATE,
    description STRING,
    category STRING,
    currency STRING,
    subtotal DECIMAL(18,2),
    tax_amount DECIMAL(18,2),
    discount_amount DECIMAL(18,2),
    additional_charges DECIMAL(18,2),
    total_amount DECIMAL(18,2),
    payment_status STRING,
    extraction_status STRING,
    source_file_name STRING,
    source_file_hash STRING,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
USING DELTA;

CREATE TABLE IF NOT EXISTS invoice_items (
    item_id STRING,
    invoice_id STRING,
    item_name STRING,
    quantity DECIMAL(18,3),
    unit_price DECIMAL(18,2),
    line_total DECIMAL(18,2)
)
USING DELTA;
