import streamlit as st

st.title("🎬 Movie Ticket Booking System")

name = st.text_input("Enter Customer Name")

movie = st.selectbox(
    "Select Movie",
    ["Avatar", "Inception", "Avengers", "Interstellar"]
)

timing = st.radio(
    "Select Show Timing",
    ["Morning", "Afternoon", "Evening"]
)

tickets = st.number_input(
    "Number of Tickets",
    min_value=1,
    max_value=10,
    value=1
)

seat = st.select_slider(
    "Select Seat Type",
    options=["Silver", "Gold", "Platinum"]
)

snacks = st.multiselect(
    "Choose Snacks",
    ["Popcorn", "Coke", "Nachos", "Sandwich"]
)

agree = st.checkbox("I agree to the Terms and Conditions")

if st.button("Book Ticket"):

    if agree:

        st.balloons()

        st.success("Ticket Booked Successfully!")

        st.markdown("## 🎟 Booking Details")

        st.write("Customer:", name)
        st.write("Movie:", movie)
        st.write("Show Timing:", timing)
        st.write("Tickets:", tickets)
        st.write("Seat Type:", seat)
        st.write("Snacks:", snacks)

    else:
        st.warning("Please accept the Terms and Conditions.")