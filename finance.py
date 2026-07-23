import streamlit as st

st.title("PERSONAL FINANCE TRACKER")
expense = st.selectbox(
    "Select Category",
    ["Food", "Transportation", "Entertainment"]
)
amount1 = st.number_input("Enter First Amount", min_value=0.0)
amount2 = st.number_input("Enter Second Amount", min_value=0.0)
date = st.date_input("Select Date")
notes = st.text_area("Enter any additional notes:")
if st.button("Calculate Total Expense"):
    total = amount1 + amount2
    st.success(f"Total Expense: ₹{total:.2f}")