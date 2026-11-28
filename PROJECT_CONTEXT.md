# Project Context

## Goal
Build a personal web application to manage monthly invoices and expenses. Users upload bill images/PDFs;
the system extracts invoice details, lets the user verify them, stores confirmed records, and provides analytics.

## Requirements
- Multiple user accounts with strict per-user data isolation.
- JPG, JPEG, PNG, and PDF uploads.
- Extract date, bill name, vendor, description, invoice number, line items, subtotal, taxes, charges,
  discount, total, currency, and payment details when present.
- Do not invent missing fields; represent unknown values as null and flag for review.
- User review/correction before an extracted invoice becomes confirmed.
- Monthly dashboard, category analytics, search/filter, and exports.
- INR as initial display currency; preserve currency on each invoice.
- No paid services or paid API dependencies; verify all free-tier quotas and terms.
- Do not rely on the user's laptop for heavy processing.

## Agreed architecture direction
- Streamlit UI.
- Python service modules for validation, extraction, and database operations.
- Databricks Free Edition as the candidate cloud data/compute platform.
- Delta tables for structured data, if supported.
- Unity Catalog Volumes for original documents, if supported.
- Open-source OCR/PDF extraction plus a free-tier AI API selected after testing.
- Plotly for charts.
- Databricks Apps is a candidate hosting option, subject to Free Edition limits.

## Data model (initial)
- users
- invoices
- invoice_items
- documents
- categories
- processing_logs

The current `database/schema.sql` is only a starting logical schema and will be revised after
workspace capabilities and authentication approach are confirmed.

## Workflow
1. Upload and validate file.
2. Hash file and detect exact duplicates.
3. Store original file persistently.
4. Extract embedded PDF text or OCR image/scanned pages.
5. Convert extracted content into strict structured fields.
6. Validate dates, amounts, and arithmetic programmatically.
7. Display source document and extracted fields for user review.
8. Save only after user confirmation.
9. Refresh analytics.

## Current milestone
Phase 1 – project foundation. No Databricks connection, authentication, OCR, or deployment has been completed.

## Next action
The user should confirm whether they already have a Databricks Free Edition workspace and provide the non-secret workspace details/screenshots needed to inspect available features. Never ask them to paste passwords, tokens, or API keys into chat.
