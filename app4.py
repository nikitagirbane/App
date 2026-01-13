import streamlit as st
import google.generativeai as genai

st.title("Welcome To My Streamlit App")

user_input = st.text_input("ASK ME ANYTHING")


genai.configure(api_key="AIzaSyDOXWskd4BZefgupnW2qy-UNNh7Xun4lZM")

model = genai.GenerativeModel("models/gemini-2.5-flash")
if user_input:
    response =model.generate_content(user_input)
    st.write("Response - ",response.text)
