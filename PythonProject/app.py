import streamlit as st

st.set_page_config(
    page_title="GBV Risk Prediction System",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ GBV Risk Prediction System")
st.markdown("""
A machine learning application for analyzing how **socio-economic factors**
influence **gender-based violence in households**.

Use the menu on the left to navigate.
""")

st.warning("Predictions are for research purposes.")
