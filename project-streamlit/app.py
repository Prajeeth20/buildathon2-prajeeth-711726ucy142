
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="centered"
)

# Title
st.title("🎓 Student Performance Dashboard")
st.write("Welcome to my first Streamlit application!")

# User input
name = st.text_input("Enter your name")

mark1 = st.number_input("Enter Subject 1 Mark", 0, 100)
mark2 = st.number_input("Enter Subject 2 Mark", 0, 100)
mark3 = st.number_input("Enter Subject 3 Mark", 0, 100)

# Button
if st.button("Calculate Result"):

    total = mark1 + mark2 + mark3
    average = total / 3

    st.success(f"Hello, {name}!")

    st.metric("Total Marks", total)
    st.metric("Average", f"{average:.2f}")

    if average >= 50:
        st.success("Congratulations! You Passed 🎉")
    else:
        st.error("You need to improve. Keep Learning!")

# Footer
st.divider()
st.caption("Created using Python and Streamlit")

