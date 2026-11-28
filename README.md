# Invoice & Expense Manager

A personal multi-user invoice and expense tracking prototype.

## Current status

**Phase 1 – project foundation.** The UI skeleton and initial logical schema are present.
Databricks connectivity, persistent document storage, authentication, OCR, AI extraction,
and deployment are not configured yet.

## Planned stack

- Streamlit: application UI
- Databricks Free Edition: cloud data processing and, if supported by the workspace, app hosting
- Delta tables: structured invoice records
- Unity Catalog Volumes: original invoice files, subject to workspace capability checks
- PyMuPDF / Tesseract: PDF text extraction and OCR
- A suitable free-tier AI API: structured field extraction, after quota and privacy review
- Plotly: analytics

## Run the UI shell

For a lightweight UI-only preview:

```bash
pip install -r requirements.txt
streamlit run app.py
```

This preview runs on the machine where Streamlit is started. It does not perform
OCR or other heavy processing. Cloud deployment will be evaluated separately.

## Security principles

- Never store plaintext passwords.
- Never commit credentials or API keys.
- Every invoice query must be scoped to the authenticated owner.
- Do not treat extraction output as confirmed until reviewed.
- Use decimal types for monetary values.
- Keep original documents and extraction/audit metadata separate from confirmed invoice data.

## Next milestone

Verify the user's Databricks Free Edition workspace:
1. Confirm the workspace is Free Edition.
2. Confirm a SQL warehouse or supported serverless SQL access is available.
3. Confirm a persistent Unity Catalog Volume or equivalent supported file store is available.
4. Confirm Databricks Apps is available and can deploy a Streamlit app.
5. Run a create/insert/select test before building the upload pipeline.

See `PROJECT_CONTEXT.md` and `DEVELOPMENT_LOG.md` for handoff notes.
# invoice-management
# invoice-management
