## Task Completed--9
# Creating a simple form UI:
import streamlit as st
st.title("Product Form")#Using streamlit sidebar to enter 
product=st.sidebar.text_input("Product Name")    #1.Product Name    
st.header(f"{product} Details")                   #2.Category(Select box with 3-5 options)  
option=st.sidebar.selectbox("Select Category",('clothes','foot wear','acessories','electronics','home & decor'))
price=st.sidebar.number_input("Enter Price")      #3. Price
if st.sidebar.button("Add Product"):               #When user clicks the Add product option it prints the success message prints product details.    
    st.success(f"{product} is successfully added to the cart")
    product_details=[["Product Details","Product","Category","Price"],[f"{product}",f"{option}",f"{price:.2f}Rs"]]
st.table(product_details)
## Task Completed!!!



