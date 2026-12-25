"""Streamlit demo UI. Run: streamlit run demo_app.py"""
import streamlit as st
st.title("Real-Time Fraud Detection — MLOps Pipeline")
st.image("docs/architecture.svg")
st.markdown(open("METRICS.md").read())
q=st.text_input("Try a query / task", "Score a high-value transaction")
if st.button("Run demo"):
    st.info("Offline demo: run `python example.py` (or demo.py) for full pipeline output. Query received: "+q)
