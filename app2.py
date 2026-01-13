import streamlit as st

st.title("Some Basic Commands Like Slider Button etc")

age = st.slider("Enter Your Age", 1,100)
city = st.selectbox("choose your city",["delhi","mumbai","pune","bangalore"])
if st.button("Show details"):
    st.write("age",age)
    st.write("city",city)