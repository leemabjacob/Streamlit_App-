import streamlit as st
import pandas as pd

st.title("🎓 Student Registration Portal")

name = st.text_input("Enter Student Name")

age = st.number_input("Enter Age", min_value=16, max_value=40)

gender = st.radio(
    "Select Gender",
    ["Male", "Female", "Other"]
)

department = st.selectbox(
    "Select Department",
    ["BCA", "B.Sc CS", "B.Tech AI", "MCA"]
)

subjects = st.multiselect(
    "Choose Subjects",
    ["Python", "Java", "Data Science", "Cloud Computing", "AI"]
)

admission_date = st.date_input("Admission Date")

photo = st.file_uploader(
    "Upload Profile Photo",
    type=["jpg", "jpeg", "png"]
)

if st.button("Register"):

    st.success("Registration Successful!")

    data = {
        "Field": ["Name", "Age", "Gender", "Department", "Subjects", "Admission Date"],
        "Details": [
            name,
            age,
            gender,
            department,
            ", ".join(subjects),
            admission_date
        ]
    }

    st.table(pd.DataFrame(data))

    if photo is not None:
        st.image(photo, width=150)