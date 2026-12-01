import streamlit as st
st.title("Welcome to zexitas pvt careers on openings")
#st.header("This is Zexitas pvt ltd and provide services infrastructure on multi cloud enviroment")
fname = st.text_input('Enter your first name ')
lname = st.text_input('Enter your last name ')
phone_no = st.number_input("Enter your phone number")

if st.button("Submit"):
    st.success(f' hi {fname}{lname}, your application submitted successfully')
