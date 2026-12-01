import streamlit as st
st.title("Welcome to Zexitas pvt ltd")
#st.header("Zexitas")
name = st.text_input("Enter the name:")
no = st.number_input("Ener the numuer ")
#passwd = st.passwd_input("enter the name:")
if st.button("Submit"):
    if name:
      st.success(f"Welcome {name}!")
      st.write(f"you enter numebr {no}")
