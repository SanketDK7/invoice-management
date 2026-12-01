import streamlit as st
from services.databricks_connection import test_connection

st.set_page_config(
    page_title="Invoice & Expense Manager",
    page_icon="🧾",
    layout="wide",
)

st.title("🧾 Invoice & Expense Manager")
st.caption("A personal workspace for organizing bills and tracking monthly expenses.")

st.info(
    "Development foundation is ready. Databricks storage and authentication "
    "will be connected after the workspace capability check."
)

c1, c2, c3 = st.columns(3)
c1.metric("Invoices this month", "—")
c2.metric("Total expenses", "—")
c3.metric("Needs review", "—")

st.subheader("Getting started")
st.write(
    "Use the pages in the sidebar to explore the planned workflow. "
    "Invoice upload and extraction will be enabled in later development phases."
)

st.divider()

st.subheader("Database Connection Test")

if st.button("Test Databricks SQL Connection"):
    with st.spinner("Connecting to Databricks SQL Warehouse..."):
        result = test_connection()

    if result["success"]:
        st.success("Successfully connected to Databricks SQL Warehouse!")
        st.write("Test query result:", result["result"])
    else:
        st.error("Database connection failed.")
        st.code(result["error"])
