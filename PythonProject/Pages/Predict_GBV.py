import streamlit as st
import pickle
import pandas as pd

st.title("🔍 GBV Risk Prediction")

# Load model and encoders
model = pickle.load(open("model.pkl", "rb"))
encoders = pickle.load(open("encoders.pkl", "rb"))

st.subheader("Enter Household Socio-Economic Details")

age = st.number_input("Age", min_value=18, max_value=100, value=30)
income = st.number_input("Monthly Income", min_value=0, value=0)

education = st.selectbox("Education", encoders["Education"].classes_)
employment = st.selectbox("Employment", encoders["Employment"].classes_)
marital = st.selectbox("Marital Status", encoders["Marital status"].classes_)

if st.button("Predict GBV Risk"):
    input_df = pd.DataFrame([{
        "Age": age,
        "Income": income,
        "Education": encoders["Education"].transform([education])[0],
        "Employment": encoders["Employment"].transform([employment])[0],
        "Marital status": encoders["Marital status"].transform([marital])[0],
    }])

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][prediction] * 100

    if prediction == 1:
        st.error(f"⚠️ Higher Risk of Gender-Based Violence ({probability:.2f}%)")
    else:
        st.success(f"✅ Lower Risk of Gender-Based Violence ({probability:.2f}%)")
