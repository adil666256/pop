import streamlit as st

# Title of the app
st.title("Simple Streamlit Calculator")

# Number inputs
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

# Operation dropdown
operation = st.selectbox(
    "Choose an operation",
    ("Add", "Subtract", "Multiply", "Divide")
)

# Calculate button
if st.button("Calculate"):

    if operation == "Add":
        result = num1 + num2
        st.success(f"Result: {result}")

    elif operation == "Subtract":
        result = num1 - num2
        st.success(f"Result: {result}")

    elif operation == "Multiply":
        result = num1 * num2
        st.success(f"Result: {result}")

    elif operation == "Divide":
        if num2 == 0:
            st.error("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            st.success(f"Result: {result}")
