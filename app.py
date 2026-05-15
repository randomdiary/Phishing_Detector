# app.py

import streamlit as st
from predictor import predict_url

st.set_page_config(page_title="PhishGuard Industry", layout="wide")

st.title("🛡️ Industry-Level Phishing Detector")

url = st.text_input("Enter URL")

if st.button("Analyze"):
    if url:
        label, score = predict_url(url)

        st.subheader(f"Result: {label}")
        st.write(f"Risk Score: {score:.2f}/100")

        if label == "PHISHING":
            st.error("⚠️ Dangerous URL detected!")
        elif label == "SUSPICIOUS":
            st.warning("⚠️ Suspicious URL")
        else:
            st.success("✅ Safe URL")