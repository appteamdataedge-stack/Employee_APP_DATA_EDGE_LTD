"""
Vacation Requests — apply for leave, view history with colour-coded status.
Vacation Requests — enterprise design with balance banner, form, and history grid.
"""
 
import sys

Expand 5 hidden lines
import streamlit as st
from utils.auth import require_login, current_user, clear_session
from utils.helpers import (
    submit_vacation_request,
    get_vacation_requests,
    get_employee,
    format_date,
    status_badge,
    STATUS_COLORS,
    submit_vacation_request, get_vacation_requests,
    get_employee, format_date, status_badge, STATUS_COLORS,
)
from utils.styles import (
    ENTERPRISE_CSS, get_logo_html, page_hero,
    status_badge as style_badge, sidebar_user_card,
    section_title, card_wrap, stat_card_html,
)
from utils.helpers import get_unread_count
 
st.set_page_config(
    page_title="Vacation Requests — Data Edge",
    page_icon="✈️",
    layout="wide",
)
st.markdown(ENTERPRISE_CSS, unsafe_allow_html=True)
require_login()
 
user   = current_user()
unread = get_unread_count(user["employee_id"])
 
# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"**{current_user()['name']}**")
    st.caption(f"ID: {current_user()['employee_id']}")
    st.divider()
    if st.button("🚪 Logout"):
    st.markdown(get_logo_html("sidebar"), unsafe_allow_html=True)
    st.markdown(
        sidebar_user_card(user["name"], user["employee_id"], user["role"], unread),
        unsafe_allow_html=True,
    )
    st.markdown("---")
    if st.button("🚪 Logout", key="vac_logout"):
        clear_session()
        st.switch_page("app.py")
 
user = current_user()
emp  = get_employee(user["employee_id"])
emp     = get_employee(user["employee_id"])
balance = emp["vacation_balance"] if emp else user["vacation_balance"]
requests = get_vacation_requests(user["employee_id"])
 
st.title("✈️ Vacation Requests")
st.markdown("---")
# ── Page hero ────────────────────────────────────────────────────────────────
st.markdown(
    page_hero("✈️ Vacation Requests",
              "Manage your leave requests and track their status.", icon=""),
    unsafe_allow_html=True,
)
 
# ── Balance banner ─────────────────────────────────────────────────────────
balance = emp["vacation_balance"] if emp else user["vacation_balance"]
col_bal, _ = st.columns([1, 3])
with col_bal:
    color = "#28A745" if balance >= 5 else "#DC3545"
# ── Balance + summary cards ───────────────────────────────────────────────────
bal_color = "#059669" if balance >= 5 else "#EF4444"
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(
        f"""
        <div style="background:{color};color:#fff;padding:12px 20px;
                    border-radius:10px;text-align:center;">
            <span style="font-size:1.6rem;font-weight:700;">{balance}</span><br>
            <span style="font-size:0.85rem;">days remaining</span>
        </div>
        """,
        stat_card_html("🌴", "Available Balance", f"{balance} days",
                       color=bal_color, sub="Remaining this year"),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        stat_card_html("⏳", "Pending", sum(1 for r in requests if r["status"] == "pending"),
                       color="#F59E0B", sub="Awaiting review"),
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        stat_card_html("✅", "Approved", sum(1 for r in requests if r["status"] == "approved"),
                       color="#059669", sub="Confirmed leaves"),
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        stat_card_html("❌", "Rejected", sum(1 for r in requests if r["status"] == "rejected"),
                       color="#EF4444", sub="Declined requests"),
        unsafe_allow_html=True,
    )
 
st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)
 
# ── Two-column layout ─────────────────────────────────────────────────────────
col_form, col_hist = st.columns([1, 1.4], gap="large")
 
st.markdown("---")
# ── New request form ──────────────────────────────────────────────────────────
with col_form:
    st.markdown(section_title("➕ Apply for Leave", "Submit a new vacation request"),
                unsafe_allow_html=True)
 
# ── New request form ───────────────────────────────────────────────────────
with st.expander("➕ Apply for Vacation", expanded=True):
    with st.form("vacation_form"):
        col1, col2 = st.columns(2)
        with col1:
    with st.expander("📝 New Vacation Request", expanded=True):
        with st.form("vacation_form"):
            from_date = st.date_input(
                "From Date", value=date.today(), min_value=date.today()
                "Start Date", value=date.today(), min_value=date.today()
            )
        with col2:
            to_date = st.date_input(
                "To Date",
                "End Date",
                value=date.today() + timedelta(days=1),
                min_value=date.today(),
            )
        reason = st.text_area("Reason (optional)", height=80)
        submit = st.form_submit_button("📨 Submit Request")
 
    if submit:
        try:
            req = submit_vacation_request(
                employee_id=user["employee_id"],
                from_date=from_date,
                to_date=to_date,
                reason=reason,
            )
            st.success(
                f"✅ Vacation request submitted! "
                f"({req['days_count']} working day(s) — awaiting approval)"
            )
            st.rerun()
        except ValueError as ve:
            st.error(str(ve))
        except Exception as exc:
            st.error(f"Submission failed: {exc}")
 
st.markdown("---")
 
# ── Request history ────────────────────────────────────────────────────────
st.subheader("📋 My Request History")
 
requests = get_vacation_requests(user["employee_id"])
 
if not requests:
    st.info("You have not made any vacation requests yet.")
else:
    # Summary counts
    c1, c2, c3 = st.columns(3)
    c1.metric("⏳ Pending",  sum(1 for r in requests if r["status"] == "pending"))
    c2.metric("✅ Approved", sum(1 for r in requests if r["status"] == "approved"))
    c3.metric("❌ Rejected", sum(1 for r in requests if r["status"] == "rejected"))
 
    st.markdown("")
 
    # Filter
    status_filter = st.selectbox(
        "Filter by status",
        ["All", "Pending", "Approved", "Rejected"],
        index=0,
            reason = st.text_area("Reason (optional)", height=90,
                                  placeholder="Brief description of your leave…")
            submit = st.form_submit_button("📨 Submit Request")
 
        if submit:
            try:
                req = submit_vacation_request(
                    employee_id=user["employee_id"],
                    from_date=from_date,
                    to_date=to_date,
                    reason=reason,
                )
                st.success(
                    f"✅ Request submitted! "
                    f"**{req['days_count']} working day(s)** — awaiting approval."
                )
                st.rerun()
            except ValueError as ve:
                st.error(str(ve))
            except Exception as exc:
                st.error(f"Submission failed: {exc}")
 
    # Balance indicator card
    bar_pct = min(100, int(balance / 30 * 100))
    bar_color = "#059669" if balance >= 10 else ("#F59E0B" if balance >= 5 else "#EF4444")
    st.markdown(
        card_wrap(f"""
        <div style="font-size:0.78rem;font-weight:700;text-transform:uppercase;
                    letter-spacing:0.07em;color:#4A5568;margin-bottom:0.5rem;">
            Balance Usage
        </div>
        <div style="display:flex;justify-content:space-between;
                    font-size:0.82rem;color:#718096;margin-bottom:0.35rem;">
            <span>Used: <strong style="color:#0D1B2A;">{30-balance} / 30 days</strong></span>
            <span style="color:{bar_color};font-weight:700;">{balance} remaining</span>
        </div>
        <div style="background:#EDF2F7;border-radius:6px;height:8px;overflow:hidden;">
            <div style="width:{bar_pct}%;height:100%;background:{bar_color};
                        border-radius:6px;transition:width 0.4s;"></div>
        </div>
        """),
        unsafe_allow_html=True,
    )
 
    filtered = requests
    if status_filter != "All":
        filtered = [r for r in requests if r["status"] == status_filter.lower()]
 
    for req in filtered:
        status   = req["status"]
        border   = STATUS_COLORS.get(status, "#ccc")
        badge_html = status_badge(status)
# ── Request history ────────────────────────────────────────────────────────────
with col_hist:
    st.markdown(section_title("📋 My Request History", "Filter and track all your requests"),
                unsafe_allow_html=True)
 
    if not requests:
        st.markdown(
            f"""
            <div style="border-left:4px solid {border};padding:10px 16px;
                        margin-bottom:10px;border-radius:4px;background:#f9f9f9;">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span style="font-weight:600;font-size:1rem;">
                        📅 {format_date(req['from_date'])} → {format_date(req['to_date'])}
                        &nbsp;<span style="color:#555;font-weight:400;">({req['days_count']} days)</span>
                    </span>
                    {badge_html}
                </div>
                {"<p style='margin:6px 0 2px;color:#444;'>📝 " + req['reason'] + "</p>" if req.get('reason') else ""}
                <small style="color:#888;">Submitted: {format_date(req['created_at'])}</small>
                {"<br><small style='color:#888;'>Reviewed: " + format_date(req.get('reviewed_at')) + "</small>" if req.get('reviewed_at') else ""}
            </div>
            """,
            card_wrap(
                '<div style="text-align:center;padding:2.5rem 1rem;color:#718096;">'
                '<div style="font-size:2.5rem;margin-bottom:0.5rem;">✈️</div>'
                '<p style="margin:0;font-weight:700;color:#0D1B2A;">No requests yet</p>'
                '<p style="margin:0.25rem 0 0;font-size:0.85rem;">Submit your first vacation request</p>'
                '</div>'
            ),
            unsafe_allow_html=True,
        )
    else:
        status_filter = st.selectbox(
            "Filter by status",
            ["All", "Pending", "Approved", "Rejected"],
            index=0,
        )
 
        filtered = requests
        if status_filter != "All":
            filtered = [r for r in requests if r["status"] == status_filter.lower()]
 
        for req in filtered:
            badge_html = style_badge(req["status"])
            bc = {"pending": "#F59E0B", "approved": "#10B981", "rejected": "#EF4444"}.get(
                req["status"], "#CBD5E0"
            )
            reviewed_html = ""
            if req.get("reviewed_at"):
                reviewed_html = (
                    f'<span style="margin-left:0.75rem;color:#A0AEC0;">· '
                    f'Reviewed {format_date(req["reviewed_at"])}</span>'
                )
            st.markdown(
                f"""
                <div style="background:#fff;border:1px solid #E2E8F0;
                            border-left:4px solid {bc};border-radius:10px;
                            padding:1rem 1.2rem;margin-bottom:0.75rem;
                            box-shadow:0 2px 10px rgba(13,27,42,0.06);">
                    <div style="display:flex;justify-content:space-between;
                                align-items:flex-start;flex-wrap:wrap;gap:0.5rem;">
                        <div>
                            <div style="font-weight:800;color:#0D1B2A;font-size:0.93rem;">
                                📅 {format_date(req['from_date'])} → {format_date(req['to_date'])}
                            </div>
                            <div style="color:#4A5568;font-size:0.82rem;margin-top:3px;">
                                <strong>{req['days_count']}</strong> working day(s)
                                {' · <em>' + req['reason'][:60] + ('…' if len(req.get('reason','')) > 60 else '') + '</em>' if req.get('reason') else ''}
                            </div>
                            <div style="color:#A0AEC0;font-size:0.75rem;margin-top:4px;">
                                Submitted {format_date(req['created_at'])}
                                {reviewed_html}
                            </div>
                        </div>
                        <div>{badge_html}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )