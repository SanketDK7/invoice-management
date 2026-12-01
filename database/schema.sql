
-- 1. Main invoice table
CREATE TABLE IF NOT EXISTS workspace.invoice_manager.invoices (
    invoice_id STRING,
    user_id STRING,
    invoice_number STRING,
    vendor_name STRING,
    bill_name STRING,
    bill_date DATE,
    description STRING,
    category STRING,
    subtotal DECIMAL(18,2),
    tax_amount DECIMAL(18,2),
    discount DECIMAL(18,2),
    total_amount DECIMAL(18,2),
    currency STRING,
    payment_status STRING,
    processing_status STRING,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
) USING DELTA;


-- 2. Invoice items
CREATE TABLE IF NOT EXISTS workspace.invoice_manager.invoice_items (
    item_id STRING,
    invoice_id STRING,
    user_id STRING,
    item_description STRING,
    quantity DECIMAL(18,3),
    unit_price DECIMAL(18,2),
    amount DECIMAL(18,2)
) USING DELTA;


-- 3. Uploaded document metadata
CREATE TABLE IF NOT EXISTS workspace.invoice_manager.documents (
    document_id STRING,
    invoice_id STRING,
    user_id STRING,
    file_name STRING,
    volume_path STRING,
    file_type STRING,
    file_size_bytes BIGINT,
    file_hash STRING,
    uploaded_at TIMESTAMP
) USING DELTA;


-- 4. Processing history
CREATE TABLE IF NOT EXISTS workspace.invoice_manager.processing_logs (
    log_id STRING,
    invoice_id STRING,
    processing_status STRING,
    confidence_score DECIMAL(5,2),
    error_message STRING,
    created_at TIMESTAMP
) USING DELTA;
