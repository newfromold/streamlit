import streamlit as st
import os
import re
import streamlit.components.v1 as components
left, right = st.columns([4, 1])
with right:
    components.html("""
    <div style="
        background:#111827;
        border:2px solid red;
        border-radius:10px;
        padding:12px;
        text-align:center;
        font-family:Arial;
        width:100%;
        box-sizing:border-box;
    ">

        <div style="
            color:red;
            font-size:16px;
            font-weight:bold;
            animation:blink 1s infinite;
        ">
            🌍 GLOBAL LIVE CLOCK
        </div>

        <div style="color:white;font-size:13px;">
            USA - California
        </div>

        <div id="usa" style="
            color:#00ff99;
            font-size:22px;
            font-weight:bold;
        ">Loading...</div>

        <div style="color:white;font-size:13px;">
            India
        </div>

        <div id="india" style="
            color:#00ff99;
            font-size:22px;
            font-weight:bold;
        ">Loading...</div>

        <div style="color:white;font-size:13px;">
            UK - London
        </div>

        <div id="uk" style="
            color:#00ff99;
            font-size:22px;
            font-weight:bold;
        ">Loading...</div>

    </div>

    <style>
    @keyframes blink {
        50% { opacity:0.2; }
    }
    </style>

    <script>
    function updateClock() {

        const zones = {
            usa: "America/Los_Angeles",
            india: "Asia/Kolkata",
            uk: "Europe/London"
        };

        for (const [id, zone] of Object.entries(zones)) {

            const time = new Intl.DateTimeFormat(
                "en-US",
                {
                    timeZone: zone,
                    hour: "2-digit",
                    minute: "2-digit",
                    second: "2-digit",
                    hour12: true
                }
            ).format(new Date());

            document.getElementById(id).textContent = time;
        }
    }

    updateClock();
    setInterval(updateClock, 1000);
    </script>
    """, height=240, scrolling=False)
st.set_page_config(
    page_title="Zexitas Careers",
    page_icon="💼"
)
st.title("Welcome to zexitas pvt careers on openings")
#st.header("This is Zexitas pvt ltd and provide services infrastructure on multi cloud enviroment")
SAVE_DIR = "uploaded_files"
os.makedirs(SAVE_DIR, exist_ok=True)
fname = st.text_input('Enter your first name ')
lname = st.text_input('Enter your last name ')
phone_no = st.text_input("Enter your 10-digit phone number",max_chars=10,placeholder="1234567890")
email = st.text_input("Enter your email address")
uploaded_file = st.file_uploader("Upload Resume *")
email_valid = bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email.strip()))
phone_valid = bool(re.fullmatch(r"[0-9]{10}", phone_no))

all_fields_filled = bool(
    fname.strip()
    and lname.strip()
    and email_valid
    and phone_valid
    and uploaded_file is not None
)
if email and not email_valid:
    st.error("Please enter a valid email address.")

if phone_no and not phone_valid:
    st.error("Phone number must contain exactly 10 digits.")

if st.button("Submit & Save", disabled=not all_fields_filled):
    file_path = os.path.join(SAVE_DIR, uploaded_file.name)
    
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    st.success(f"Saved **{uploaded_file.name}** for {fname} to `{file_path}`.")
