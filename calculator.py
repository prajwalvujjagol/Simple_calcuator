import streamlit as st

st.title("Simple Calculator")

a = st.number_input("Enter first number")
b = st.number_input("Enter second number")

op = st.selectbox(
    "Select Operator",
    ["+", "-", "*", "/"]
)

if st.button("Calculate"):
    match op:
        case "+":result=a+b
        case "-": result=a-b
        case "*":result=a*b
        case "/":
            if b!=0: 
                result=a/b
            else:
                result="Cannot divide by zero(0)"
        case _ : result="Invalid operator"
    st.success(f"Result for {a} {op} {b} is {result}")