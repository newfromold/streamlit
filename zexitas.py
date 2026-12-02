import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
import re
import hashlib
import hmac

st.set_page_config(page_title="Zexitas | Technology & Innovation", page_icon="💠", layout="wide")

# ---------- Brand / styling ----------
PRIMARY = "#153B5B"
ACCENT = "#19A7A1"
LIGHT = "#F3F7FA"
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

st.markdown("""
<style>
:root { --primary:#153B5B; --accent:#19A7A1; }
.block-container { padding-top: 1.2rem; padding-bottom: 1rem; max-width: 1200px; }
header[data-testid="stHeader"] { background: transparent; }
.brand { display:flex; align-items:center; gap:12px; padding:8px 0 15px 0; }
.brand-mark { width:46px; height:46px; border-radius:14px; background:linear-gradient(135deg,#153B5B,#19A7A1);
 display:flex; align-items:center; justify-content:center; color:white; font-size:25px; font-weight:800; }
.brand-name { color:#153B5B; font-size:25px; font-weight:800; letter-spacing:1px; line-height:1.05; }
.brand-tag { color:#617487; font-size:11px; letter-spacing:2px; }
.hero { background:linear-gradient(120deg,#102F4A,#176D78); padding:48px 42px; border-radius:20px; color:white; }
.hero h1 { color:white; font-size:42px; line-height:1.12; margin-bottom:12px; }
.hero p { color:#E4F3F5; font-size:18px; max-width:720px; }
.pill { display:inline-block; background:#DDF5F1; color:#12645F; padding:6px 12px; border-radius:20px; font-size:12px; font-weight:700; }
.section-title { color:#153B5B; font-size:27px; font-weight:750; margin:20px 0 8px; }
.info-card { background:#F3F7FA; border:1px solid #E1EAF0; border-radius:15px; padding:20px; min-height:150px; }
.info-card h3 { color:#153B5B; margin-top:0; }
.footer { background:#102F4A; color:#E7F1F5; border-radius:14px; padding:20px 24px; margin-top:34px; }
.footer small { color:#BBD0DA; }
a { color:#168C8A !important; }
div.stButton > button { border-radius:9px; }
</style>
""", unsafe_allow_html=True)

def logo_header():
    st.markdown("""
    <div class="brand">
      <div class="brand-mark">Z</div>
      <div><div class="brand-name">ZEXITAS</div><div class="brand-tag">TECHNOLOGY • INNOVATION • PEOPLE</div></div>
    </div>
    """, unsafe_allow_html=True)

def footer():
    st.markdown("""
    <div class="footer">
      <b>ZEXITAS PVT LTD</b> &nbsp; | &nbsp; Building practical technology for tomorrow.
      <div style="float:right">Home&nbsp; • &nbsp;About&nbsp; • &nbsp;Careers&nbsp; • &nbsp;Contact</div>
      <br><small>© 2026 Zexitas Pvt Ltd. Sample website template. Replace demo details before publishing.</small>
    </div>
    """, unsafe_allow_html=True)

def save_row(filename, row):
    path = DATA_DIR / filename
    df = pd.DataFrame([row])
    if path.exists():
        df.to_csv(path, mode="a", header=False, index=False)
    else:
        df.to_csv(path, index=False)

# Demo credentials. Change before deployment; this is a demonstration login, not production authentication.
DEMO_USER = st.secrets.get("DEMO_USERNAME", "admin") if hasattr(st, "secrets") else "admin"
DEMO_PASS = st.secrets.get("DEMO_PASSWORD", "Zexitas@123") if hasattr(st, "secrets") else "Zexitas@123"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "page" not in st.session_state:
    st.session_state.page = "Home"

logo_header()

# Navigation bar
nav_items = ["Home", "About Us", "Careers", "Contact Us", "Login"]
current = st.session_state.page if st.session_state.page in nav_items else "Home"
selected = st.radio("Main navigation", nav_items, index=nav_items.index(current), horizontal=True, label_visibility="collapsed")
st.session_state.page = selected

if st.session_state.logged_in:
    st.caption(f"Signed in as {st.session_state.username}")
    if st.button("Logout", key="logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.page = "Home"
        st.rerun()

st.divider()

# ---------- Pages ----------
if selected == "Home":
    st.markdown("""
    <div class="hero">
      <span class="pill">WELCOME TO ZEXITAS</span>
      <h1>Technology that moves<br>your business forward.</h1>
      <p>We bring people, ideas, and technology together to build reliable digital experiences and smarter solutions.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="section-title">What we do</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="info-card"><h3>💻 Digital Solutions</h3><p>Modern applications and software solutions designed around business needs.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-card"><h3>☁️ Cloud & Infrastructure</h3><p>Practical infrastructure, automation, and cloud enablement services.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="info-card"><h3>🤝 Consulting</h3><p>Technology guidance that helps teams improve operations and delivery.</p></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Why work with us?</div>', unsafe_allow_html=True)
    st.write("We focus on clear communication, dependable delivery, and solutions that can grow with your organization.")
    a, b = st.columns(2)
    with a:
        if st.button("Explore our company", use_container_width=True):
            st.session_state.page = "About Us"; st.rerun()
    with b:
        if st.button("View career opportunities", use_container_width=True):
            st.session_state.page = "Careers"; st.rerun()

elif selected == "About Us":
    st.markdown('<div class="section-title">About Zexitas</div>', unsafe_allow_html=True)
    st.write("Zexitas is a sample technology company website. Our mission is to make technology useful, accessible, and dependable for businesses.")
    st.subheader("Our mission")
    st.write("Help organizations solve real-world problems through thoughtful engineering, automation, and customer-focused service.")
    st.subheader("Our values")
    v1, v2, v3 = st.columns(3)
    v1.markdown('<div class="info-card"><h3>Integrity</h3><p>Be transparent and do what we say.</p></div>', unsafe_allow_html=True)
    v2.markdown('<div class="info-card"><h3>Innovation</h3><p>Keep learning and improve continuously.</p></div>', unsafe_allow_html=True)
    v3.markdown('<div class="info-card"><h3>People</h3><p>Build respectful, collaborative relationships.</p></div>', unsafe_allow_html=True)
    st.info("Replace this sample company profile with your registered business details, services, leadership information, and office/contact details.")

elif selected == "Careers":
    st.markdown('<div class="section-title">Build your future with us</div>', unsafe_allow_html=True)
    st.write("Explore sample openings and submit your interest. These are demonstration roles, not confirmed vacancies.")
    jobs = [
        ("Python Developer", "Engineering", "Python, APIs, SQL, and problem-solving"),
        ("Cloud / DevOps Engineer", "Infrastructure", "Linux, cloud platforms, CI/CD, and automation"),
        ("IT Support Engineer", "Technology Operations", "Windows/Linux troubleshooting and customer support")
    ]
    for title, team, skills in jobs:
        with st.container(border=True):
            left, right = st.columns([4,1])
            with left:
                st.subheader(title)
                st.caption(team)
                st.write(skills)
            with right:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown('<span class="pill">Sample role</span>', unsafe_allow_html=True)
    st.subheader("Apply / Register your interest")
    with st.form("career_form"):
        name = st.text_input("Full name")
        email = st.text_input("Email address")
        phone = st.text_input("Phone number (10 digits)")
        role = st.selectbox("Interested role", [j[0] for j in jobs])
        resume_link = st.text_input("Resume link (optional)", placeholder="https://...")
        message = st.text_area("Short introduction")
        submitted = st.form_submit_button("Submit application", type="primary")
        if submitted:
            if not name.strip() or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
                st.error("Enter your name and a valid email address.")
            elif not re.fullmatch(r"\d{10}", phone.strip()):
                st.error("Enter exactly 10 digits for the phone number.")
            else:
                save_row("career_applications.csv", {"submitted_at":datetime.now().isoformat(timespec="seconds"),"name":name,"email":email,"phone":phone,"role":role,"resume_link":resume_link,"message":message})
                st.success("Thank you. Your sample application has been submitted.")

elif selected == "Contact Us":
    st.markdown('<div class="section-title">Contact us</div>', unsafe_allow_html=True)
    st.write("Have a question or want to discuss a project? Send us a message.")
    left, right = st.columns([1,1])
    with left:
        st.markdown('<div class="info-card"><h3>Get in touch</h3><p>✉️ hello@zexitas.example</p><p>☎️ +1 (000) 000-0000</p><p>📍 Add your business address here</p><small>Replace these sample details before publishing.</small></div>', unsafe_allow_html=True)
    with right:
        with st.form("contact_form"):
            name = st.text_input("Your name")
            email = st.text_input("Email address")
            subject = st.selectbox("Topic", ["General enquiry", "Services", "Partnership", "Careers", "Other"])
            message = st.text_area("Message")
            submitted = st.form_submit_button("Send message", type="primary")
            if submitted:
                if not name.strip() or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()) or not message.strip():
                    st.error("Please provide your name, a valid email, and a message.")
                else:
                    save_row("contact_messages.csv", {"submitted_at":datetime.now().isoformat(timespec="seconds"),"name":name,"email":email,"subject":subject,"message":message})
                    st.success("Your message has been recorded. Thank you.")

elif selected == "Login":
    st.markdown('<div class="section-title">Employee / Admin Login</div>', unsafe_allow_html=True)
    st.write("Sign in to access the sample protected welcome page.")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", type="primary")
        if submitted:
            if hmac.compare_digest(username, DEMO_USER) and hmac.compare_digest(password, DEMO_PASS):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("Login successful.")
                st.rerun()
            else:
                st.error("Invalid username or password.")
    st.caption("Demo login: username `admin` | password `Zexitas@123`")
    if st.session_state.logged_in:
        st.success(f"Welcome, {st.session_state.username}! You are signed in.")

if st.session_state.logged_in and selected != "Login":
    st.divider()
    st.success(f"Private welcome area: Hello {st.session_state.username}. You are logged in.")

footer()
