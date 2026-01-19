import streamlit as st
import os
from analyzer import analyze_logs

st.set_page_config(
    page_title="Web Server Log Analyzer",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Web Server Log Analyzer")
st.caption("Analyze large server log files safely using Python")

uploaded_file = st.file_uploader(
    "Upload a .log or .txt file",
    type=["log", "txt"]
)

if uploaded_file:
    os.makedirs("temp", exist_ok=True)
    temp_file_path = os.path.join("temp", uploaded_file.name)

    # Save uploaded file temporarily
    with open(temp_file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner("Analyzing log file..."):
        stats, errors = analyze_logs(temp_file_path)

    st.success("Analysis completed successfully")

    # --- Statistics ---
    st.subheader("📈 Log Statistics")
    for key, value in stats.items():
        st.write(f"**{key}** : {value}")

    # --- Errors ---
    st.subheader("⚠️ Corrupted Log Entries")
    if errors:
        st.dataframe(errors, use_container_width=True)
    else:
        st.write("No corrupted log entries found.")

    # Cleanup
    os.remove(temp_file_path)
