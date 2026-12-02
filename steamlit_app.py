import streamlit as st
import os
st.title("Welcome to zexitas pvt careers on openings")
#st.header("This is Zexitas pvt ltd and provide services infrastructure on multi cloud enviroment")
SAVE_DIR = "uploaded_files"
os.makedirs(SAVE_DIR, exist_ok=True)
fname = st.text_input('Enter your first name ')
lname = st.text_input('Enter your last name ')
phone_no = st.number_input("Enter your phone number")
uploaded_file = st.file_uploader("Upload Resume *")

all_fields_filled = bool(
    fname.strip()
    and lname.strip()
    and phone_no.trip()
    and uploaded_file is not None
)

if st.button("Submit & Save", disabled=not all_fields_filled):
    file_path = os.path.join(SAVE_DIR, uploaded_file.name)
    
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    st.success(f"Saved **{uploaded_file.name}** for {fname} to `{file_path}`.")
