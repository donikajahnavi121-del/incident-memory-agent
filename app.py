import streamlit as st
from agent import diagnose_without_memory, diagnose_with_memory, save_postmortem

st.set_page_config(page_title="Incident Memory Agent", layout="wide")
st.title("Incident Response Agent (Powered by Hindsight)")

tab1, tab2 = st.tabs(["Triage Incident (Before vs. After)", "Log New Post-Mortem"])

with tab1:
    error_log = st.text_area(
        "Paste incoming error log or alert:",
        value="checkout-api throwing 504 Gateway Timeout right after analytics-sync job started. PgBouncer pool at 100/100.",
        height=100,
    )
    if st.button("Diagnose Incident", type="primary"):
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Without Memory (Generic)")
            with st.spinner("Thinking..."):
                st.write(diagnose_without_memory(error_log))
        with col2:
            st.subheader("With Hindsight Memory")
            with st.spinner("Recalling past incidents..."):
                answer, recalled = diagnose_with_memory(error_log)
                st.write(answer)
                with st.expander("View Recalled Hindsight Memories"):
                    st.text(recalled or "No memories found.")

with tab2:
    st.subheader("Save a Resolved Incident to Hindsight")
    new_incident = st.text_area(
        "Describe the incident ID, service, root cause, failed fixes, and working fix:",
        placeholder="INC-1120 (2026-12-19) | Service: payment-api | Error: ... | WORKING FIX: ...",
        height=120,
    )
    if st.button("Save to Memory (retain)"):
        if new_incident.strip():
            save_postmortem(new_incident.strip())
            st.success("Saved to Hindsight! Go back to Tab 1 and test recalling it.")
        else:
            st.warning("Please enter an incident description first.")