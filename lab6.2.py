import streamlit as st

st.title("🍔 Online Food Ordering System")

name = st.text_input("Enter Customer Name")

restaurant = st.selectbox(
    "Select Restaurant",
    ["McDonald's", "KFC", "Domino's", "Pizza Hut"]
)

food = st.multiselect(
    "Select Food Items",
    ["Burger", "Pizza", "French Fries", "Coke", "Ice Cream"]
)

quantity = st.slider(
    "Select Quantity",
    1,
    10,
    1
)

instructions = st.text_area("Delivery Instructions")

payment = st.radio(
    "Payment Method",
    ["Cash", "UPI", "Card"]
)

confirm = st.checkbox("Confirm Order")

if st.button("Place Order"):

    if confirm:

        st.success("Order Placed Successfully!")

        order = {
            "Customer": name,
            "Restaurant": restaurant,
            "Food": food,
            "Quantity": quantity,
            "Instructions": instructions,
            "Payment": payment
        }

        st.json(order)

    else:
        st.warning("Please confirm your order.")