import streamlit as st  # Importing streamlit library
st.title("Welcome to Streamlit!!")  #Creating a title using st.title()
User=st.text_input("Enter your name:") #Creating an input text box using st.text_input()
if st.button("Greet Me!!"):             #Creating button using st.button()   
    st.write(f"Hello, {User}!!")
# Task Completed!!!
