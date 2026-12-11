## Task-8.2: Price Calculator(app_discount.py)
# Building a simple calculator
import streamlit as st
st.title("Price Calculator")
Original_price=st.number_input("Enter Product Price: ") # Taking input as numbers
discount=st.slider("Select Discount Percentage:",0, 25, 50) 
if st.button("Final Price!"):                           # on button click: Prints final price
    final_price=Original_price-(Original_price* discount/100)
    st.success(f"Original Price : {Original_price}   Discount : {discount}%   Final Price : {final_price}")

st.write("Price Comparison :")                  # Optional: Shows Comparison in small table using st.table()
comparison=[["Before","After"],[f"{Original_price:.2f}", f"{final_price:.2f}"]]
st.table(comparison)






