"""
Data Edge Ltd — Employee Management Portal
Entry point: Login / Registration page with enterprise design.
"""
 
import sys
import os
 
# Ensure project root is on the path so sub-modules resolve correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
 
import streamlit as st
from utils.auth import (
    init_session,
    login,
    register_employee,
    set_session,
    is_logged_in,
    clear_session,
)
from utils.helpers import validate_email
from utils.styles import ENTERPRISE_CSS, get_logo_html, status_badge
 
# ── Page config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Data Edge Ltd — Employee Portal",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="collapsed",
)
 
# ── Inject design system ─────────────────────────────────────────────────────
st.markdown(ENTERPRISE_CSS, unsafe_allow_html=True)
 
# ── Extra login-page styles (split hero + glass card) ────────────────────────
st.markdown("""
<style>
/* Full-viewport hero behind the login card */
.stApp {
    background:
        linear-gradient(135deg,
            rgba(13,27,42,0.96) 0%,
            rgba(26,43,74,0.92) 45%,
            rgba(30,58,95,0.88) 100%),
        repeating-linear-gradient(
            60deg,
            rgba(255,255,255,0.02) 0px,
            rgba(255,255,255,0.02) 1px,
            transparent 1px,
            transparent 18px
        ) !important;
    min-height: 100vh !important;
}
 
/* Override the main container for login */
.main .block-container {
    padding: 2rem 1rem 2rem !important;
    max-width: 480px !important;
}
 
/* Glassmorphism login card */
.glass-card {
    background: rgba(255, 255, 255, 0.97);
    border-radius: 18px;
    padding: 2.25rem 2rem;
    box-shadow: 0 24px 64px rgba(0,0,0,0.35), 0 0 0 1px rgba(255,255,255,0.08);
    backdrop-filter: blur(20px);
}
 
/* Login/register tab overrides */
.stTabs [data-baseweb="tab-list"] {
    background: #EDF2F7 !important;
    border-radius: 10px !important;
    padding: 4px !important;
    border-bottom: none !important;
    gap: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    color: #4A5568 !important;
    padding: 0.5rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
}
.stTabs [aria-selected="true"] {
    background: #0D1B2A !important;
    color: #fff !important;
    border-bottom: none !important;
    box-shadow: 0 2px 8px rgba(13,27,42,0.3) !important;
}
 
/* Submit / action buttons inside login */
.stButton > button {
    width: 100% !important;
    padding: 0.7rem 1.4rem !important;
    font-size: 0.95rem !important;
    border-radius: 10px !important;
    background: linear-gradient(135deg, #0D1B2A 0%, #1E3A5F 100%) !important;
    color: #fff !important;
    border: none !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #1E3A5F 0%, #3182CE 100%) !important;
    box-shadow: 0 6px 20px rgba(49,130,206,0.45) !important;
    transform: translateY(-2px) !important;
}
 
/* Feature bullets on the left hero panel */
.feature-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.65rem 0;
    color: rgba(255,255,255,0.88);
    font-size: 0.95rem;
}
.feature-dot {
    width: 8px; height: 8px;
    background: #00C853;
    border-radius: 50%;
    flex-shrink: 0;
    box-shadow: 0 0 8px #00C853;
}
</style>
""", unsafe_allow_html=True)
 
# ── Session ──────────────────────────────────────────────────────────────────
init_session()
 
# ── Already logged in ────────────────────────────────────────────────────────
if is_logged_in():
    st.markdown(f"""
    <div class="glass-card" style="text-align:center;">
        {get_logo_html("large")}
        <h2 style="color:#0D1B2A;margin:1.25rem 0 0.25rem;font-weight:800;">
            Welcome back!
        </h2>
        <p style="color:#4A5568;margin-bottom:1rem;">
            You are signed in as
            <strong>{st.session_state['employee']['name']}</strong>.
        </p>
        <p style="color:#718096;font-size:0.9rem;">
            👈 Use the sidebar to navigate the portal.
        </p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🚪 Logout"):
        clear_session()
        st.rerun()
    st.stop()

# ── Hero header ──────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="text-align:center;padding:1.5rem 0 1rem;">
    <div style="display:inline-block;">{get_logo_html("large")}</div>
    <p style="color:rgba(255,255,255,0.65);font-size:0.95rem;margin-top:0.5rem;">
        Employee Management Portal
    </p>
</div>
""", unsafe_allow_html=True)
 
# ── Feature tagline strip ─────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex;justify-content:center;gap:2rem;
            margin-bottom:1.5rem;flex-wrap:wrap;">
    <div class="feature-item"><div class="feature-dot"></div>Vacation Management</div>
    <div class="feature-item"><div class="feature-dot"></div>Team Notifications</div>
    <div class="feature-item"><div class="feature-dot"></div>Admin Controls</div>
</div>
""", unsafe_allow_html=True)
 
# ── Glass card wrapper open ───────────────────────────────────────────────────
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
 
tab_login, tab_register = st.tabs(["🔐  Sign In", "📝  Register"])
 
# ── Login tab ────────────────────────────────────────────────────────────────
with tab_login:
    st.markdown("""
    <h3 style="color:#0D1B2A;font-weight:800;margin:0.75rem 0 1rem;font-size:1.2rem;">
        Sign in to your account
    </h3>
    """, unsafe_allow_html=True)
 
    with st.form("login_form"):
        emp_id   = st.text_input("Employee ID", placeholder="e.g. EMP001")
        password = st.text_input("Password", type="password", placeholder="••••••••")
        submitted = st.form_submit_button("🔐  Sign In")
 
    if submitted:
        if not emp_id or not password:
            st.error("Both Employee ID and Password are required.")
        else:
            employee = login(emp_id, password)
            if employee:
                set_session(employee)
                st.success(f"Welcome back, {employee['name']}!")
                st.rerun()
            else:
                st.error("Invalid Employee ID or Password.")

# ── Register tab ─────────────────────────────────────────────────────────────
with tab_register:
    st.markdown("""
    <h3 style="color:#0D1B2A;font-weight:800;margin:0.75rem 0 1rem;font-size:1.2rem;">
        Create a new account
    </h3>
    """, unsafe_allow_html=True)
 
    with st.form("register_form"):
        col1, col2 = st.columns(2)
        with col1:
            r_emp_id    = st.text_input("Employee ID *", placeholder="e.g. EMP002")
            r_name      = st.text_input("Full Name *")
            r_email     = st.text_input("Email Address *")
            r_password  = st.text_input("Password *", type="password")
        with col2:
            r_confirm   = st.text_input("Confirm Password *", type="password")
            r_desig     = st.text_input("Designation")
            r_dept      = st.text_input("Department")
            r_phone     = st.text_input("Phone Number")
 
        r_join = st.date_input("Join Date")
        reg_submitted = st.form_submit_button("📝  Create Account")
 
    if reg_submitted:
        errors = []
        
        if not r_emp_id:
            errors.append("Employee ID is required.")
        if not r_name:
            errors.append("Full Name is required.")
        if not r_email:
            errors.append("Email is required.")
        elif not validate_email(r_email):
            errors.append("Invalid email format.")
        if not r_password:
            errors.append("Password is required.")
        elif len(r_password) < 6:
            errors.append("Password must be at least 6 characters.")
        if r_password != r_confirm:
            errors.append("Passwords do not match.")
        
        if errors:
            for err in errors:
                st.error(err)
        else:
            try:
                employee = register_employee(
                    employee_id=r_emp_id,
                    name=r_name,
                    email=r_email,
                    password=r_password,
                    designation=r_desig,
                    department=r_dept,
                    phone=r_phone,
                    join_date=r_join,
                )
                st.success(
                    f"✅ Account created for **{employee['name']}**! "
                    "You can now sign in."
                )
            except ValueError as ve:
                st.error(str(ve))
            except Exception as exc:
                st.error(f"Registration failed: {exc}")
 
# ── Glass card wrapper close ─────────────────────────────────────────────────
st.markdown('</div>', unsafe_allow_html=True)
 
# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<p style="text-align:center;color:rgba(255,255,255,0.35);
           font-size:0.78rem;margin-top:1.5rem;">
    © 2026 Data Edge Ltd · All rights reserved
</p>
""", unsafe_allow_html=True)
