import streamlit as st

st.title("🏢 Employee Feedback System")

emp_id = st.text_input("Enter Employee ID")

emp_name = st.text_input("Enter Employee Name")

department = st.selectbox(
    "Select Department",
    ["HR", "Finance", "IT", "Marketing"]
)

rating = st.slider(
    "Workplace Satisfaction",
    1,
    10,
    5
)

facilities = st.multiselect(
    "Facilities Used",
    ["Cafeteria", "Transport", "Gym", "Library"]
)

improvements = st.text_area("Suggest Improvements")

document = st.file_uploader(
    "Upload Supporting Document",
    type=["pdf", "docx"]
)

if st.button("Submit Feedback"):

    st.info("Thank you for your feedback!")

    st.metric("Satisfaction Rating", rating)

    st.write("### Feedback Details")

    st.write("Employee ID:", emp_id)
    st.write("Employee Name:", emp_name)
    st.write("Department:", department)
    st.write("Facilities:", facilities)
    st.write("Suggestions:", improvements)

    if document is not None:
        st.write("Document Uploaded:", document.name)