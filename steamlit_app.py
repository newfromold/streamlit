import streamlit as st
import os
import re
import streamlit.components.v1 as components
st.set_page_config(
    page_title="Zexitas pvt ltd",
    layout="wide"
)
components.html("""
<div style="
    width:100%;
    background:linear-gradient(90deg,#101D35,#164E63);
    padding:15px 20px;
    border-radius:10px;
    display:flex;
    justify-content:space-between;
    align-items:center;
    box-sizing:border-box;
    font-family:Arial;
">

    <div>
        <div style="
            color:#00FF99;
            font-size:26px;
            font-weight:bold;
            letter-spacing:2px;
        ">ZEXITAS</div>

        <div style="
            color:white;
            font-size:11px;
            letter-spacing:2px;
        ">PRIVATE LIMITED</div>
    </div>

    <div style="
        display:flex;
        gap:22px;
        color:white;
        font-size:14px;
        font-weight:bold;
    ">
        <span>HOME</span>
        <span>CAREERS</span>
        <span>ABOUT US</span>
        <span>CONTACT</span>
    </div>

</div>
""", height=85)
# ---------------- FOOTER BAR ----------------

st.markdown("""
<style>
.footer {
    background: linear-gradient(90deg, #14213d, #243b55);
    color: white;
    padding: 22px 15px;
    text-align: center;
    border-radius: 10px;
    margin-top: 45px;
    width: 100%;
}

.footer-company {
    font-size: 20px;
    font-weight: bold;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.footer-links {
    margin: 12px 0;
    font-size: 14px;
}

.footer-links span {
    margin: 0 12px;
    color: #dce6f1;
}

.footer-copy {
    font-size: 12px;
    color: #bdc9d6;
    margin-top: 12px;
}
</style>

<div class="footer">
    <div class="footer-company">ZEXITAS PVT LTD</div>

    <div>Building Careers. Creating Opportunities.</div>

    <div class="footer-links">
        <span>Home</span>
        <span>Careers</span>
        <span>About Us</span>
        <span>Contact</span>
    </div>

    <div class="footer-copy">
        © 2026 Zexitas Pvt Ltd. All Rights Reserved.
    </div>
</div>
""", unsafe_allow_html=True)
# GLOBAL LIVE CLOCK - TOP RIGHT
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
           PST
        </div>
        <div id="usa" style="
            color:#00ff99;
            font-size:22px;
            font-weight:bold;
        ">Loading...</div>

        <div style="color:white;font-size:13px;">
            IST
        </div>

        <div id="india" style="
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

# YOUR CAREERS PAGE

components.html("""
<div class="title-container">
    <div class="animated-title">
        Welcome to Zexitas Pvt Ltd Careers & apply for current Job Openings
    </div>
</div>

<style>
.title-container {
    width: 100%;
    overflow: hidden;
    white-space: nowrap;
    padding: 15px 0;
}

.animated-title {
    display: inline-block;
    font-size: 30px;
    font-weight: bold;
    animation:
        moveTitle 10s linear infinite,
        colorChange 3s linear infinite,
        blinkTitle 1s infinite;
}

@keyframes moveTitle {
    0% {
        transform: translateX(100%);
    }
    100% {
        transform: translateX(-100%);
    }
}

@keyframes colorChange {
    0% { color: red; }
    20% { color: orange; }
    40% { color: yellow; }
    60% { color: lime; }
    80% { color: cyan; }
    100% { color: magenta; }
}

@keyframes blinkTitle {
    50% { opacity: 0.2; }
}
</style>
""", height=80, scrolling=False)

st.set_page_config(
    page_title="Zexitas Careers",
    page_icon="💼"
)
#st.header("This is Zexitas pvt ltd and provide services infrastructure on multi cloud enviroment")
SAVE_DIR = "uploaded_files"
os.makedirs(SAVE_DIR, exist_ok=True)
fname = st.text_input('Enter your first name ')
lname = st.text_input('Enter your last name ')
phone_no = st.text_input("Enter your 10-digit phone number",max_chars=10,placeholder="1234567890")
email = st.text_input("Enter your email address")
dob = st.date_input(
    "Select your Date of Birth",
    min_value=__import__("datetime").date(1950, 1, 1),
    max_value=__import__("datetime").date.today(),
    format="DD/MM/YYYY"
)
uploaded_file = st.file_uploader("Upload Resume *")
email_valid = bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email.strip()))
phone_valid = bool(re.fullmatch(r"[0-9]{10}", phone_no))

all_fields_filled = bool(
    fname.strip()
    and lname.strip()
    and email_valid
    and phone_valid
    and dob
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
