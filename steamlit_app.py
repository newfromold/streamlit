
import streamlit as st
import os
import re
import json
import hashlib
import secrets
import hmac
import streamlit.components.v1 as components
from datetime import date

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Zexitas Pvt Ltd",
    page_icon="💼",
    layout="wide"
)

# ---------------- EMPLOYEE AUTHENTICATION ----------------

EMPLOYEE_FILE = "employees.json"

def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return salt, password_hash


def initialize_employees():
    if not os.path.exists(EMPLOYEE_FILE):
        salt, password_hash = hash_password("Zexitas@123")

        employees = {
            "EMP1001": {
                "name": "Employee One",
                "salt": salt,
                "password_hash": password_hash
            }
        }

        with open(EMPLOYEE_FILE, "w") as file:
            json.dump(employees, file, indent=4)


def load_employees():
    with open(EMPLOYEE_FILE, "r") as file:
        return json.load(file)


def verify_password(password, employee):
    _, entered_hash = hash_password(
        password,
        employee["salt"]
    )

    return hmac.compare_digest(
        entered_hash,
        employee["password_hash"]
    )


initialize_employees()

if "employee" not in st.session_state:
    st.session_state.employee = None


# ---------------- HEADER BAR ----------------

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
        gap:20px;
        align-items:center;
        flex-wrap:wrap;
        font-size:13px;
        font-weight:bold;
    ">
        <a href="?page=home" target="_top"
        style="color:white;text-decoration:none;">HOME</a>

        <a href="?page=careers" target="_top"
        style="color:white;text-decoration:none;">CAREERS</a>

        <a href="?page=about" target="_top"
        style="color:white;text-decoration:none;">ABOUT US</a>

        <a href="?page=contact" target="_top"
        style="color:white;text-decoration:none;">CONTACT US</a>

        <a href="?page=login" target="_top"
        style="
            background:#00FF99;
            color:#101D35;
            padding:10px 14px;
            border-radius:6px;
            text-decoration:none;
        ">EMPLOYEE LOGIN</a>
    </div>
</div>
""", height=85)


# ---------------- PAGE SELECTION ----------------

page = st.query_params.get("page", "home")


# ---------------- GLOBAL LIVE CLOCK ----------------

def show_clock():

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
            ">🌍 GLOBAL LIVE CLOCK</div>

            <div style="color:white;font-size:13px;">
                California (PT)
            </div>

            <div id="usa" style="
                color:#00ff99;
                font-size:22px;
                font-weight:bold;
            ">Loading...</div>

            <div style="color:white;font-size:13px;">
                India (IST)
            </div>

            <div id="india" style="
                color:#00ff99;
                font-size:22px;
                font-weight:bold;
            ">Loading...</div>
        </div>

        <script>
        function updateClock() {

            const zones = {
                usa: "America/Los_Angeles",
                india: "Asia/Kolkata"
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


# ---------------- HOME PAGE ----------------

if page == "home":

    show_clock()

    st.title("Welcome to ZEXITAS Pvt Ltd")

    st.write("""
    Welcome to ZEXITAS Private Limited.

    We provide technology infrastructure and multi-cloud
    environment services.
    """)

    st.subheader("Explore Our Careers")

    st.write(
        "Explore current job openings and submit your resume."
    )

    if st.button("Apply for Jobs"):
        st.query_params["page"] = "careers"
        st.rerun()


# ---------------- CAREERS PAGE ----------------

elif page == "careers":

    show_clock()

    components.html("""
    <div class="title-container">
        <div class="animated-title">
            Welcome to Zexitas Pvt Ltd Careers & Apply for Current Job Openings
        </div>
    </div>

    <style>
    .title-container {
        width:100%;
        overflow:hidden;
        white-space:nowrap;
        padding:15px 0;
    }

    .animated-title {
        display:inline-block;
        font-size:30px;
        font-weight:bold;
        animation:
            moveTitle 10s linear infinite,
            colorChange 3s linear infinite,
            blinkTitle 1s infinite;
    }

    @keyframes moveTitle {
        0% {transform:translateX(100%);}
        100% {transform:translateX(-100%);}
    }

    @keyframes colorChange {
        0% {color:red;}
        20% {color:orange;}
        40% {color:yellow;}
        60% {color:lime;}
        80% {color:cyan;}
        100% {color:magenta;}
    }

    @keyframes blinkTitle {
        50% {opacity:0.2;}
    }
    </style>
    """, height=80, scrolling=False)

    st.header("ZEXITAS Careers Application")

    SAVE_DIR = "uploaded_files"
    os.makedirs(SAVE_DIR, exist_ok=True)

    fname = st.text_input("Enter your first name")
    lname = st.text_input("Enter your last name")

    phone_no = st.text_input(
        "Enter your 10-digit phone number",
        max_chars=10,
        placeholder="1234567890"
    )

    email = st.text_input("Enter your email address")

    dob = st.date_input(
        "Select your Date of Birth",
        min_value=date(1950, 1, 1),
        max_value=date.today(),
        format="DD/MM/YYYY"
    )

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "doc", "docx"]
    )

    email_valid = bool(
        re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            email.strip()
        )
    )

    phone_valid = bool(
        re.fullmatch(r"[0-9]{10}", phone_no)
    )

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

        safe_filename = os.path.basename(uploaded_file.name)

        file_path = os.path.join(
            SAVE_DIR,
            safe_filename
        )

        with open(file_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        st.success(
            f"Saved {safe_filename} successfully for {fname}."
        )


# ---------------- ABOUT US PAGE ----------------

elif page == "about":

    st.title("About ZEXITAS Pvt Ltd")

    st.subheader("Who We Are")

    st.write("""
    ZEXITAS Private Limited focuses on technology
    infrastructure and multi-cloud services.
    """)

    st.subheader("Our Services")

    st.markdown("""
    - Cloud Infrastructure
    - Linux and Windows Administration
    - DevOps and Automation
    - Network Infrastructure
    - IT Infrastructure Management
    """)


# ---------------- CONTACT US PAGE ----------------

elif page == "contact":

    st.title("📞 Contact ZEXITAS")

    st.write(
        "Please submit your details and message using the form below."
    )

    with st.form("contact_form"):

        contact_name = st.text_input("Your Name")

        contact_email = st.text_input("Your Email")

        contact_phone = st.text_input(
            "Phone Number",
            max_chars=10,
            placeholder="1234567890"
        )

        subject = st.selectbox(
            "Select Subject",
            [
                "General Enquiry",
                "Careers",
                "Technical Support",
                "Business Enquiry",
                "Other"
            ]
        )

        message = st.text_area("Your Message")

        send_message = st.form_submit_button("Submit Message")

    if send_message:

        contact_email_valid = bool(
            re.fullmatch(
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                contact_email.strip()
            )
        )

        contact_phone_valid = bool(
            re.fullmatch(r"[0-9]{10}", contact_phone)
        )

        if not contact_name.strip():
            st.error("Please enter your name.")

        elif not contact_email_valid:
            st.error("Please enter a valid email address.")

        elif not contact_phone_valid:
            st.error("Phone number must contain exactly 10 digits.")

        elif not message.strip():
            st.error("Please enter your message.")

        else:
            st.success(
                "Thank you! Your message has been submitted."
            )

            # Add email or database integration here
            # to permanently store or forward contact messages.


# ---------------- EMPLOYEE LOGIN PAGE ----------------

elif page == "login":

    st.title("🔐 ZEXITAS Employee Login")

    if st.session_state.employee is None:

        with st.form("employee_login_form"):

            emp_id = st.text_input(
                "Employee ID",
                placeholder="EMP1001"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button("Login")

        if login_button:

            employees = load_employees()

            if emp_id in employees:

                employee = employees[emp_id]

                if verify_password(password, employee):

                    st.session_state.employee = {
                        "id": emp_id,
                        "name": employee["name"]
                    }

                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.error("Invalid Employee ID or Password.")

            else:
                st.error("Invalid Employee ID or Password.")

    else:

        st.success(
            f"Welcome {st.session_state.employee['name']}!"
        )

        st.subheader("Employee Dashboard")

        st.write(
            "Employee ID:",
            st.session_state.employee["id"]
        )

        st.write("Welcome to ZEXITAS Employee Portal.")

        if st.button("Logout"):

            st.session_state.employee = None
            st.query_params["page"] = "login"
            st.rerun()


# ---------------- INVALID PAGE ----------------

else:

    st.warning("Page not found.")

    if st.button("Return Home"):
        st.query_params["page"] = "home"
        st.rerun()


# ---------------- FOOTER BAR ----------------

components.html("""
<div style="
    width:100%;
    background:linear-gradient(90deg,#101D35,#164E63);
    padding:25px 15px;
    border-radius:10px;
    text-align:center;
    font-family:Arial;
    color:white;
    box-sizing:border-box;
">

    <div style="
        color:#00FF99;
        font-size:23px;
        font-weight:bold;
        letter-spacing:3px;
    ">
        ZEXITAS
    </div>

    <div style="font-size:13px;margin-top:5px;">
        PRIVATE LIMITED
    </div>

    <div style="
        margin-top:15px;
        font-size:13px;
        color:#D1D5DB;
    ">
        HOME &nbsp; | &nbsp; CAREERS &nbsp; | &nbsp;
        ABOUT US &nbsp; | &nbsp; CONTACT US
    </div>

    <hr style="border:0;border-top:1px solid #64748b;
    margin:18px 0;">

    <div style="font-size:12px;color:#CBD5E1;">
        © 2026 Zexitas Pvt Ltd. All Rights Reserved.
    </div>
</div>
""", height=190, scrolling=False)
