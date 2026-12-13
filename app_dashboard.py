## Task-8.4
## Creating a simple Dashboard
import streamlit as st
# title + discriptions
st.title("Simple Sales Dashboard")
st.subheader("Select a month below to view its sales figures and compare monthly performance:")
# Creating a select box for months
month=st.selectbox("Select a month ",("January","February","March","April"))
# Creating a dictionary to display the sales
sales={"January":1200,"February":1500,"March":900,"April":500}
st.metric(label=f"{month} Sales", value=f"{sales[month]}Rs")
# plotting a Bar chart using st.bar_chart()
st.bar_chart(list(sales.values()))
## Task Completed!!!
