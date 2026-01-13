import streamlit as st

st.title("make a simple calculator app")
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")
operation = st.selectbox("Choose operation",["add","subtract","multiple","division"])

if st.button("calculation"):
    if operation == "add":
        result = num1 + num2
        st.success(f"Result: {result}")

    elif operation == "subtract":
        result = num1 - num2
        st.success(f"Result: {result}")

    elif operation == "multiple":
        result = num1 * num2
        st.success(f"Result: {result}")

    elif operation == "division":
        if num2 != 0:
            result = num1 / num2
            st.success(f"Result: {result}")
        else:
            st.error("Division by zero is not allowed")
