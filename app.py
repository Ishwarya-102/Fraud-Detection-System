import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="💳",
    layout="centered"
)

# Title
st.title("💳 Fraud Detection System")
st.markdown("Enter transaction details to detect potential fraud.")
st.divider()

# Load Model - silent ah load aagum, message varadhu
@st.cache_resource
def load_model():
    return joblib.load("fraud_detection_model.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()

# Inputs - 2 column la professional ah
st.subheader("Enter Transaction Details")

col1, col2 = st.columns(2)

with col1:
    step = st.number_input("Transaction Step", min_value=1, value=10)
    amount = st.number_input("Transaction Amount", min_value=0.0, value=50000.0)
    transaction_type = st.selectbox(
        "Transaction Type",
        ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
    )

with col2:
    oldbalanceOrg = st.number_input("Sender Old Balance", min_value=0.0, value=60000.0)
    oldbalanceDest = st.number_input("Receiver Old Balance", min_value=0.0, value=10000.0)
    newbalanceDest = st.number_input("Receiver New Balance", min_value=0.0, value=10000.0)

st.divider()

if st.button("🔍 Predict Transaction", use_container_width=True):

    input_data = pd.DataFrame([{
        'step': step,
        'amount': amount,
        'oldbalanceOrg': oldbalanceOrg,
        'oldbalanceDest': oldbalanceDest,
        'is_zero_oldbalanceOrg': int(oldbalanceOrg == 0),
        'is_zero_oldbalanceDest': int(oldbalanceDest == 0),
        'type_CASH_IN': int(transaction_type == "CASH_IN"),
        'type_CASH_OUT': int(transaction_type == "CASH_OUT"),
        'type_DEBIT': int(transaction_type == "DEBIT"),
        'type_PAYMENT': int(transaction_type == "PAYMENT"),
        'type_TRANSFER': int(transaction_type == "TRANSFER")
    }])

    try:
        prediction = model.predict(input_data)

        if prediction[0] == 1:
            st.error("⚠️ Fraud Transaction Detected!")
            st.write("This transaction shows suspicious patterns. Please verify.")
        else:
            st.success("✅ Genuine Transaction")
            st.write("This transaction appears to be legitimate.")

    except Exception as e:
        st.error(f"Prediction failed: {e}")

st.caption("Developed by S. Ishwarya | Capstone Project")