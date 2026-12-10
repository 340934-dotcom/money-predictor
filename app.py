
import streamlit as st

st.set_page_config(page_title="Money Predictor", page_icon="💰")

st.title("💰 Money Predictor")
st.write("Estimate how much money your business could make!")

st.header("Enter Your Business Information")

business = st.text_input("What is your business name?")

price = st.number_input("Price per sale ($)", min_value=0.0, value=20.0)

sales = st.number_input("Expected sales per month", min_value=0, value=100)

expenses = st.number_input("Monthly expenses ($)", min_value=0.0, value=500.0)

if st.button("Predict My Money"):

    revenue = price * sales
    profit = revenue - expenses

    st.subheader("Your Prediction")

    st.metric("Estimated Monthly Revenue", f"${revenue:,.2f}")

    st.metric("Estimated Monthly Expenses", f"${expenses:,.2f}")

    st.metric("Estimated Monthly Profit", f"${profit:,.2f}")

    if profit > 0:
        st.success("Your business could make a profit!")
    elif profit == 0:
        st.info("Your business could break even.")
    else:
        st.warning("Your business could lose money.")

    st.caption("These are estimates, not guaranteed results.")

