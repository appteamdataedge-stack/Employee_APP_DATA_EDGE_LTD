"""
Dashboard — view & edit profile, vacation balance, recent activity.
Dashboard — enterprise design with hero banner, stat cards, profile & activity.
"""
 
import sys

Expand 3 hidden lines
import streamlit as st
from utils.auth import require_login, current_user, set_session, clear_session
from utils.helpers import (
    get_employee,
    update_employee_profile,
    get_vacation_requests,
    get_unread_count,
    validate_email,
    format_date,
    status_badge,
    get_employee, update_employee_profile,
    get_vacation_requests, get_unread_count,
    validate_email, format_date, status_badge,
)
from utils.styles import (
    ENTERPRISE_CSS, get_logo_html, page_hero,
    stat_card_html, status_badge as style_badge,
    sidebar_user_card, section_title, card_wrap,
)
 
st.set_page_config(page_title="Dashboard — Data Edge", page_icon="🏠", layout="wide")
st.set_page_config(
    page_title="Dashboard — Data Edge",
    page_icon="🏠",
    layout="wide",
)
st.markdown(ENTERPRISE_CSS, unsafe_allow_html=True)
require_login()
 
# ── Sidebar logout ─────────────────────────────────────────────────────────
user = current_user()
unread = get_unread_count(user["employee_id"])
 
# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"**{current_user()['name']}**")
    st.caption(f"ID: {current_user()['employee_id']}  |  {current_user()['role'].title()}")
    unread = get_unread_count(current_user()["employee_id"])
    if unread:
        st.warning(f"🔔 {unread} unread notification(s)")
    st.divider()
    if st.button("🚪 Logout"):
    st.markdown(get_logo_html("sidebar"), unsafe_allow_html=True)
    st.markdown(
        sidebar_user_card(user["name"], user["employee_id"], user["role"], unread),
        unsafe_allow_html=True,
    )
    st.markdown("---")
    if st.button("🚪 Logout", key="dash_logout"):
        clear_session()
        st.switch_page("app.py")
 
# ── Refresh employee data ──────────────────────────────────────────────────
employee = get_employee(current_user()["employee_id"])
# ── Refresh employee data ─────────────────────────────────────────────────────
employee = get_employee(user["employee_id"])
if employee:
    set_session(employee)
 
user = current_user()
 
st.title("🏠 Dashboard")
st.markdown("---")
 
# ── Metric cards ──────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("🌴 Vacation Balance", f"{user['vacation_balance']} days")
with col2:
    requests = get_vacation_requests(user["employee_id"])
    pending  = [r for r in requests if r["status"] == "pending"]
    st.metric("⏳ Pending Requests", len(pending))
with col3:
    approved = [r for r in requests if r["status"] == "approved"]
    st.metric("✅ Approved Requests", len(approved))
with col4:
    st.metric("🔔 Unread Notifications", get_unread_count(user["employee_id"]))
 
st.markdown("---")
 
# ── Profile section ───────────────────────────────────────────────────────
# ── Page hero ────────────────────────────────────────────────────────────────
st.markdown(
    page_hero(
        f"Welcome back, {user['name'].split()[0]} 👋",
        "Here's your personal dashboard overview.",
        icon="",
    ),
    unsafe_allow_html=True,
)
 
# ── KPI stat cards ────────────────────────────────────────────────────────────
requests  = get_vacation_requests(user["employee_id"])
pending   = [r for r in requests if r["status"] == "pending"]
approved  = [r for r in requests if r["status"] == "approved"]
 
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(
        stat_card_html("🌴", "Vacation Balance",
                       f"{user['vacation_balance']} days",
                       color="#059669",
                       sub="Available remaining days"),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        stat_card_html("⏳", "Pending Requests", len(pending),
                       color="#F59E0B",
                       sub="Awaiting admin review"),
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        stat_card_html("✅", "Approved Requests", len(approved),
                       color="#3182CE",
                       sub="Approved this year"),
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        stat_card_html("🔔", "Unread Notifications", unread,
                       color="#6D28D9",
                       sub="New announcements"),
        unsafe_allow_html=True,
    )
 
st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)
 
# ── Two-column layout ─────────────────────────────────────────────────────────
col_profile, col_activity = st.columns([1, 1], gap="large")
 
# ── Profile card ──────────────────────────────────────────────────────────────
with col_profile:
    st.subheader("👤 My Profile")
    with st.expander("✏️ Edit Profile", expanded=False):
        with st.form("edit_profile"):
            p_name  = st.text_input("Full Name",   value=user.get("name", ""))
            p_email = st.text_input("Email",        value=user.get("email", ""))
            p_desig = st.text_input("Designation",  value=user.get("designation") or "")
            p_dept  = st.text_input("Department",   value=user.get("department") or "")
            p_phone = st.text_input("Phone",        value=user.get("phone") or "")
    st.markdown(section_title("👤 My Profile", "View and update your information"),
                unsafe_allow_html=True)
 
    # Role badge
    role_badge = style_badge(user["role"])
    st.markdown(
        card_wrap(
            f"""
            <div style="display:flex;align-items:center;gap:1rem;margin-bottom:1rem;">
                <div style="width:52px;height:52px;border-radius:50%;
                            background:linear-gradient(135deg,#6D28D9,#3182CE);
                            display:flex;align-items:center;justify-content:center;
                            font-size:1.4rem;font-weight:700;color:#fff;flex-shrink:0;">
                    {user['name'][0].upper()}
                </div>
                <div>
                    <div style="font-weight:800;font-size:1.05rem;color:#0D1B2A;">
                        {user['name']}
                    </div>
                    <div style="color:#718096;font-size:0.82rem;margin:2px 0 4px;">
                        {user.get('designation') or 'Employee'} ·
                        {user.get('department') or 'N/A'}
                    </div>
                    {role_badge}
                </div>
            </div>
            <table style="width:100%;border-collapse:collapse;font-size:0.87rem;">
                <tr style="border-bottom:1px solid #EDF2F7;">
                    <td style="padding:6px 0;color:#718096;font-weight:600;width:40%;">Employee ID</td>
                    <td style="padding:6px 0;color:#0D1B2A;font-weight:700;font-family:monospace;">
                        {user['employee_id']}
                    </td>
                </tr>
                <tr style="border-bottom:1px solid #EDF2F7;">
                    <td style="padding:6px 0;color:#718096;font-weight:600;">Email</td>
                    <td style="padding:6px 0;color:#0D1B2A;">{user['email']}</td>
                </tr>
                <tr style="border-bottom:1px solid #EDF2F7;">
                    <td style="padding:6px 0;color:#718096;font-weight:600;">Phone</td>
                    <td style="padding:6px 0;color:#0D1B2A;">{user.get('phone') or '—'}</td>
                </tr>
                <tr>
                    <td style="padding:6px 0;color:#718096;font-weight:600;">Join Date</td>
                    <td style="padding:6px 0;color:#0D1B2A;">{format_date(user.get('join_date'))}</td>
                </tr>
            </table>
            """,
        ),
        unsafe_allow_html=True,
    )
 
    st.markdown("<div style='margin-top:0.75rem;'></div>", unsafe_allow_html=True)
 
    with st.expander("✏️ Edit Profile"):
        with st.form("edit_profile_form"):
            p_name  = st.text_input("Full Name",  value=user.get("name", ""))
            p_email = st.text_input("Email",       value=user.get("email", ""))
            p_desig = st.text_input("Designation", value=user.get("designation") or "")
            p_dept  = st.text_input("Department",  value=user.get("department") or "")
            p_phone = st.text_input("Phone",       value=user.get("phone") or "")
            save = st.form_submit_button("💾 Save Changes")
 
        if save:

Expand 13 hidden lines
                    )
                    refreshed = get_employee(user["employee_id"])
                    set_session(refreshed)
                    st.success("Profile updated successfully!")
                    st.success("✅ Profile updated successfully!")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Update failed: {exc}")
 
    # Display current profile
    info_md = f"""
| Field | Value |
|---|---|
| **Employee ID** | `{user['employee_id']}` |
| **Name** | {user['name']} |
| **Email** | {user['email']} |
| **Designation** | {user.get('designation') or '—'} |
| **Department** | {user.get('department') or '—'} |
| **Phone** | {user.get('phone') or '—'} |
| **Join Date** | {format_date(user.get('join_date'))} |
| **Role** | {user['role'].title()} |
"""
    st.markdown(info_md)
 
# ── Recent vacation activity ──────────────────────────────────────────────
# ── Recent vacation activity ───────────────────────────────────────────────────
with col_activity:
    st.subheader("📋 Recent Vacation Requests")
    st.markdown(section_title("📋 Recent Vacation Requests",
                              "Your last 5 leave requests"),
                unsafe_allow_html=True)
 
    if not requests:
        st.info("No vacation requests yet.")
        st.markdown(
            card_wrap(
                '<div style="text-align:center;padding:2rem 1rem;color:#718096;">'
                '<div style="font-size:2rem;margin-bottom:0.5rem;">✈️</div>'
                '<p style="margin:0;font-weight:600;">No vacation requests yet</p>'
                '<p style="margin:0.25rem 0 0;font-size:0.85rem;">Submit your first request from the Vacation page</p>'
                '</div>'
            ),
            unsafe_allow_html=True,
        )
    else:
        for req in requests[:5]:
            with st.container():
                badge = status_badge(req["status"])
                st.markdown(
                    f"{badge} &nbsp; **{format_date(req['from_date'])}** → "
                    f"**{format_date(req['to_date'])}** &nbsp; ({req['days_count']} days)",
                    unsafe_allow_html=True,
                )
                if req.get("reason"):
                    st.caption(f"Reason: {req['reason']}")
                st.markdown("---")
            badge_html = style_badge(req["status"])
            border_colors = {
                "pending": "#F59E0B",
                "approved": "#10B981",
                "rejected": "#EF4444",
            }
            bc = border_colors.get(req["status"], "#CBD5E0")
            st.markdown(
                f"""
                <div style="background:#fff;border:1px solid #E2E8F0;border-left:4px solid {bc};
                            border-radius:10px;padding:0.9rem 1.1rem;margin-bottom:0.65rem;
                            box-shadow:0 2px 8px rgba(13,27,42,0.06);">
                    <div style="display:flex;justify-content:space-between;align-items:center;">
                        <div>
                            <div style="font-weight:700;color:#0D1B2A;font-size:0.9rem;">
                                📅 {format_date(req['from_date'])} → {format_date(req['to_date'])}
                            </div>
                            <div style="color:#718096;font-size:0.78rem;margin-top:2px;">
                                {req['days_count']} working day(s)
                                {' · ' + req['reason'][:40] + '…' if req.get('reason') and len(req.get('reason','')) > 40 else (' · ' + req['reason'] if req.get('reason') else '')}
                            </div>
                        </div>
                        {badge_html}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )