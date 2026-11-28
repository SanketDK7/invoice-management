import streamlit as st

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
