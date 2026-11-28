import streamlit as st

st.title("Upload bills")
st.write("Upload invoice images or PDFs. Processing will be added in Phase 3–4.")

uploaded_files = st.file_uploader(
    "Choose bill files",
    type=["jpg", "jpeg", "png", "pdf"],
    accept_multiple_files=True,
)

if uploaded_files:
    st.write(f"{len(uploaded_files)} file(s) selected.")
    for file in uploaded_files:
        st.write(f"- {file.name} ({file.size:,} bytes)")
    st.warning("Files are not stored yet. Persistent upload storage is not configured.")
