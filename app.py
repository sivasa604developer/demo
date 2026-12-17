import streamlit as st

st.title("Expense & Budget Predictor")
st.write("Will my money last until my next allowance?")

income = st.number_input("Money received (₹)", min_value=0, value=8000, step=100)
spent = st.number_input("Spent so far (₹)", min_value=0, value=3000, step=100)
bills = st.number_input("Unpaid bills (₹)", min_value=0, value=1200, step=100)
savings = st.number_input("Savings goal (₹)", min_value=0, value=1000, step=100)
days_left = st.number_input("Days left, including today", min_value=1, value=14)

left = income - spent - bills - savings

if left > 0:
    st.metric("Safe to spend today", f"₹{left / days_left:,.0f}")
else:
    st.error(f"Nothing safe to spend. You are short by ₹{-left:,.0f}.")
