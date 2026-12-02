import streamlit as st
import os
import re
import streamlit.components.v1 as components
components.html("""
<style>
.clock-container {
    position: fixed;
    top: 10px;
    right: 15px;
    z-index: 999999;
    background: #111827;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid red;
    color: white;
    font-family: Arial;
    min-width: 220px;
}

.clock-title {
    color: #ff3333;
    font-size: 15px;
    font-weight: bold;
    animation: blink 1s infinite;
    text-align: center;
}

.clock-row {
    display: flex;
    justify-content: space-between;
    padding: 4px;
    font-size: 13px;
}

.clock-time {
    color: #00ff99;
    font-weight: bold;
}

@keyframes blink {
    50% { opacity: 0.3; }
}
</style>

<div class="clock-container">
    <div class="clock-title">🌍 GLOBAL LIVE TIME</div>

    <div class="clock-row">
        <span>USA - New York</span>
        <span class="clock-time" id="newyork"></span>
    </div>

    <div class="clock-row">
        <span>USA - California</span>
        <span class="clock-time" id="california"></span>
    </div>

    <div class="clock-row">
        <span>India</span>
        <span class="clock-time" id="india"></span>
    </div>

    <div class="clock-row">
        <span>UK - London</span>
        <span class="clock-time" id="london"></span>
    </div>

    <div class="clock-row">
        <span>UAE - Dubai</span>
        <span class="clock-time" id="dubai"></span>
    </div>

    <div class="clock-row">
        <span>Singapore</span>
        <span class="clock-time" id="singapore"></span>
    </div>
</div>

<script>
function updateGlobalClock() {

    const zones = {
        newyork: "America/New_York",
        california: "America/Los_Angeles",
        india: "Asia/Kolkata",
        london: "Europe/London",
        dubai: "Asia/Dubai",
        singapore: "Asia/Singapore"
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

updateGlobalClock();
setInterval(updateGlobalClock, 1000);
</script>
""", height=0)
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
