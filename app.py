import streamlit as st

st.title("My first Streamlit app")
name = st.text_input("Your name")

if st.button("Submit"):
    st.success(f"Hi, {name}!")
