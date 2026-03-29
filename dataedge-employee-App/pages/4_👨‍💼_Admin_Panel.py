"""
Admin Panel — approve/reject vacation requests, post notifications,
manage employee list.
Admin Panel — enterprise design with data grid, vacation review, and notifications.
"""
 
import sys

Expand 5 hidden lines
 
from utils.auth import require_admin, current_user, clear_session
from utils.helpers import (
    get_all_employees,
    get_vacation_requests,
    review_vacation_request,
    post_notification,
    get_notifications,
    toggle_notification,
    format_date,
    status_badge,
    get_all_employees, get_vacation_requests,
    review_vacation_request, post_notification,
    get_notifications, toggle_notification,
    format_date, status_badge,
)
from utils.styles import (
    ENTERPRISE_CSS, get_logo_html, page_hero,
    status_badge as style_badge, sidebar_user_card,
    section_title, card_wrap, stat_card_html,
)
 
st.set_page_config(

Expand 1 hidden line
    page_icon="👨‍💼",
    layout="wide",
)
st.markdown(ENTERPRISE_CSS, unsafe_allow_html=True)
require_admin()
 
admin = current_user()
 
# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"**{admin['name']}**")
    st.caption("Administrator")
    st.divider()
    if st.button("🚪 Logout"):
    st.markdown(get_logo_html("sidebar"), unsafe_allow_html=True)
    st.markdown(
        sidebar_user_card(admin["name"], admin["employee_id"], admin["role"]),
        unsafe_allow_html=True,
    )
    st.markdown("---")
    if st.button("🚪 Logout", key="admin_logout"):
        clear_session()
        st.switch_page("app.py")
 
st.title("👨‍💼 Admin Panel")
st.markdown("---")
# ── Page hero ────────────────────────────────────────────────────────────────
all_requests = get_vacation_requests()
employees    = get_all_employees()
 
tab_requests, tab_employees, tab_notifications = st.tabs(
    ["📋 Vacation Requests", "👥 Employees", "🔔 Notifications"]
st.markdown(
    page_hero("👨‍💼 Admin Panel",
              "Manage vacation requests, employees, and company notifications.", icon=""),
    unsafe_allow_html=True,
)
 
# ══════════════════════════════════════════════════════════════════════════
# ── Top KPI strip ─────────────────────────────────────────────────────────────
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(
        stat_card_html("👥", "Total Employees", len(employees),
                       color="#3182CE", sub="Registered accounts"),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        stat_card_html("📋", "Total Requests", len(all_requests),
                       color="#6D28D9", sub="All time"),
        unsafe_allow_html=True,
    )
with c3:
    pending_cnt = sum(1 for r in all_requests if r["status"] == "pending")
    st.markdown(
        stat_card_html("⏳", "Pending Review", pending_cnt,
                       color="#F59E0B", sub="Needs action"),
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        stat_card_html("✅", "Approved", sum(1 for r in all_requests if r["status"] == "approved"),
                       color="#059669", sub="Leaves confirmed"),
        unsafe_allow_html=True,
    )
with c5:
    st.markdown(
        stat_card_html("❌", "Rejected", sum(1 for r in all_requests if r["status"] == "rejected"),
                       color="#EF4444", sub="Declined"),
        unsafe_allow_html=True,
    )
 
st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)
 
# ── Tabs ─────────────────────────────────────────────────────────────────────
tab_requests, tab_employees, tab_notifs = st.tabs([
    "📋 Vacation Requests",
    "👥 Employee Directory",
    "🔔 Notifications",
])
 
# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — Vacation Requests
# ══════════════════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════════════════════
with tab_requests:
    st.subheader("Vacation Requests")
    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)
    st.markdown(section_title("📋 Vacation Requests",
                              "Review and act on employee leave requests"),
                unsafe_allow_html=True)
 
    filter_col, _ = st.columns([1, 3])
    filter_col, spacer = st.columns([1, 4])
    with filter_col:
        status_filter = st.selectbox(
            "Filter",
            "Filter by status",
            ["All", "Pending", "Approved", "Rejected"],
            key="req_filter",
        )
 
    all_requests = get_vacation_requests()
    filtered = (
        all_requests
        if status_filter == "All"
        else [r for r in all_requests if r["status"] == status_filter.lower()]
    )
 
    # Summary metrics
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total",    len(all_requests))
    m2.metric("⏳ Pending",  sum(1 for r in all_requests if r["status"] == "pending"))
    m3.metric("✅ Approved", sum(1 for r in all_requests if r["status"] == "approved"))
    m4.metric("❌ Rejected", sum(1 for r in all_requests if r["status"] == "rejected"))
    st.markdown("")
 
    if not filtered:
        st.info("No requests match the current filter.")
        st.markdown(
            card_wrap(
                '<div style="text-align:center;padding:2rem;color:#718096;">'
                '<p style="font-size:1.5rem;margin:0;">📭</p>'
                '<p style="margin:0.3rem 0 0;font-weight:600;">No requests match the filter</p>'
                '</div>'
            ),
            unsafe_allow_html=True,
        )
    else:
        for req in filtered:
            badge_html = status_badge(req["status"])
            badge_html = style_badge(req["status"])
            bc = {"pending": "#F59E0B", "approved": "#10B981", "rejected": "#EF4444"}.get(
                req["status"], "#CBD5E0"
            )
            with st.container():
                header_col, action_col = st.columns([3, 1])
                with header_col:
                    st.markdown(
                        f"""
                        **{req.get('employee_name', req['employee_id'])}**
                        &nbsp;(`{req['employee_id']}`) — &nbsp;
                        {format_date(req['from_date'])} → {format_date(req['to_date'])}
                        &nbsp;({req['days_count']} days) &nbsp; {badge_html}
                        """,
                        unsafe_allow_html=True,
                    )
                    if req.get("reason"):
                        st.caption(f"Reason: {req['reason']}")
                    st.caption(f"Submitted: {format_date(req['created_at'])}")
 
                with action_col:
                    if req["status"] == "pending":
                        approve_key = f"approve_{req['id']}"
                        reject_key  = f"reject_{req['id']}"
                        if st.button("✅ Approve", key=approve_key):
                st.markdown(
                    f"""
                    <div style="background:#fff;border:1px solid #E2E8F0;
                                border-left:5px solid {bc};border-radius:12px;
                                padding:1rem 1.3rem;margin-bottom:0.5rem;
                                box-shadow:0 2px 10px rgba(13,27,42,0.06);">
                        <div style="display:flex;justify-content:space-between;
                                    align-items:flex-start;flex-wrap:wrap;gap:0.5rem;">
                            <div>
                                <div style="font-weight:800;color:#0D1B2A;font-size:0.93rem;">
                                    {req.get('employee_name', req['employee_id'])}
                                    <span style="color:#718096;font-weight:500;font-size:0.8rem;
                                                 margin-left:0.4rem;">({req['employee_id']})</span>
                                </div>
                                <div style="color:#4A5568;font-size:0.85rem;margin-top:3px;">
                                    📅 {format_date(req['from_date'])} → {format_date(req['to_date'])}
                                    &nbsp;·&nbsp; <strong>{req['days_count']}</strong> day(s)
                                    {' &nbsp;·&nbsp; <em>' + req['reason'][:50] + '</em>' if req.get('reason') else ''}
                                </div>
                                <div style="color:#A0AEC0;font-size:0.74rem;margin-top:3px;">
                                    Submitted {format_date(req['created_at'])}
                                </div>
                            </div>
                            <div>{badge_html}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
 
                if req["status"] == "pending":
                    col_approve, col_reject, _ = st.columns([1, 1, 5])
                    with col_approve:
                        if st.button("✅ Approve", key=f"app_{req['id']}"):
                            try:
                                review_vacation_request(req["id"], "approved", admin["employee_id"])
                                st.success("Request approved.")
                                st.rerun()
                            except Exception as exc:
                                st.error(str(exc))
                        if st.button("❌ Reject", key=reject_key):
                    with col_reject:
                        if st.button("❌ Reject", key=f"rej_{req['id']}"):
                            try:
                                review_vacation_request(req["id"], "rejected", admin["employee_id"])
                                st.warning("Request rejected.")
                                st.rerun()
                            except Exception as exc:
                                st.error(str(exc))
                    st.markdown("<div style='margin-bottom:0.25rem;'></div>",
                                unsafe_allow_html=True)
 
                st.markdown("---")
 
# ══════════════════════════════════════════════════════════════════════════
# TAB 2 — Employees
# ══════════════════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — Employee Directory
# ══════════════════════════════════════════════════════════════════════════════
with tab_employees:
    st.subheader("All Employees")
 
    employees = get_all_employees()
    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)
    st.markdown(section_title("👥 Employee Directory",
                              "Full list of registered employees"),
                unsafe_allow_html=True)
 
    if not employees:
        st.info("No employees found.")
    else:
        # Search box
        search = st.text_input("🔍 Search by name, ID, or department", key="emp_search")
        search_col, _ = st.columns([2, 3])
        with search_col:
            search = st.text_input(
                "🔍 Search", placeholder="Name, ID, department…", key="emp_search"
            )
 
        if search:
            s = search.lower()
            employees = [

Expand 1 hidden line
                if s in (e.get("name") or "").lower()
                or s in (e.get("employee_id") or "").lower()
                or s in (e.get("department") or "").lower()
                or s in (e.get("designation") or "").lower()
            ]
 
        # Convert to DataFrame for clean table display
        df = pd.DataFrame(
            [
                {
                    "Employee ID":   e["employee_id"],
                    "Name":          e["name"],
                    "Email":         e["email"],
                    "Designation":   e.get("designation") or "—",
                    "Department":    e.get("department") or "—",
                    "Join Date":     format_date(e.get("join_date")),
                    "Balance (days)": e["vacation_balance"],
                    "Role":          e["role"].title(),
                }
                for e in employees
            ]
        df = pd.DataFrame([
            {
                "Employee ID":    e["employee_id"],
                "Name":           e["name"],
                "Email":          e["email"],
                "Designation":    e.get("designation") or "—",
                "Department":     e.get("department") or "—",
                "Join Date":      format_date(e.get("join_date")),
                "Balance (days)": e["vacation_balance"],
                "Role":           e["role"].title(),
            }
            for e in employees
        ])
 
        # Styled dataframe
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Employee ID": st.column_config.TextColumn("Employee ID", width="small"),
                "Name": st.column_config.TextColumn("Name", width="medium"),
                "Email": st.column_config.TextColumn("Email", width="medium"),
                "Designation": st.column_config.TextColumn("Designation", width="medium"),
                "Department": st.column_config.TextColumn("Department", width="small"),
                "Join Date": st.column_config.TextColumn("Join Date", width="small"),
                "Balance (days)": st.column_config.NumberColumn(
                    "Balance", format="%d days", width="small"
                ),
                "Role": st.column_config.TextColumn("Role", width="small"),
            },
        )
 
        st.markdown(
            f'<p style="color:#718096;font-size:0.82rem;margin-top:0.5rem;">'
            f'Showing <strong>{len(employees)}</strong> employee(s)</p>',
            unsafe_allow_html=True,
        )
 
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption(f"Showing {len(employees)} employee(s)")
        # Cards for top employees by balance
        st.markdown("<div style='margin-top:1.25rem;'></div>", unsafe_allow_html=True)
        st.markdown(section_title("🏆 Top Balances", "Employees with highest remaining leave"),
                    unsafe_allow_html=True)
        top = sorted(employees, key=lambda e: e["vacation_balance"], reverse=True)[:4]
        cols = st.columns(len(top)) if top else []
        for i, emp in enumerate(top):
            with cols[i]:
                pct = min(100, int(emp["vacation_balance"] / 30 * 100))
                color = "#059669" if emp["vacation_balance"] >= 15 else (
                    "#F59E0B" if emp["vacation_balance"] >= 7 else "#EF4444"
                )
                st.markdown(
                    card_wrap(
                        f"""
                        <div style="text-align:center;">
                            <div style="width:44px;height:44px;border-radius:50%;
                                        background:linear-gradient(135deg,#6D28D9,#3182CE);
                                        display:flex;align-items:center;justify-content:center;
                                        font-size:1.2rem;color:#fff;font-weight:800;
                                        margin:0 auto 0.5rem;">
                                {emp['name'][0].upper()}
                            </div>
                            <div style="font-weight:700;color:#0D1B2A;font-size:0.88rem;
                                        white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                                {emp['name']}
                            </div>
                            <div style="color:#718096;font-size:0.75rem;">{emp['employee_id']}</div>
                            <div style="font-size:1.4rem;font-weight:800;color:{color};
                                        margin:0.4rem 0 0.25rem;">
                                {emp['vacation_balance']}
                                <span style="font-size:0.75rem;color:#718096;font-weight:400;">days</span>
                            </div>
                            <div style="background:#EDF2F7;border-radius:4px;height:5px;">
                                <div style="width:{pct}%;height:100%;background:{color};
                                            border-radius:4px;"></div>
                            </div>
                        </div>
                        """
                    ),
                    unsafe_allow_html=True,
                )
 
# ══════════════════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — Notifications
# ══════════════════════════════════════════════════════════════════════════
with tab_notifications:
    st.subheader("Post Announcement")
 
    with st.form("post_notification_form"):
        n_title   = st.text_input("Title *")
        n_message = st.text_area("Message *", height=120)
        post_btn  = st.form_submit_button("📢 Post Announcement")
 
    if post_btn:
        if not n_title or not n_message:
            st.error("Both title and message are required.")
        else:
            try:
                post_notification(n_title, n_message, admin["employee_id"])
                st.success("✅ Announcement posted successfully!")
                st.rerun()
            except Exception as exc:
                st.error(f"Failed to post: {exc}")
# ══════════════════════════════════════════════════════════════════════════════
with tab_notifs:
    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)
 
    st.markdown("---")
    st.subheader("All Notifications")
    col_post, col_list = st.columns([1, 1.2], gap="large")
 
    notifs = get_notifications(include_inactive=True)
    if not notifs:
        st.info("No notifications yet.")
    else:
        for notif in notifs:
            with st.container():
                head_col, toggle_col = st.columns([4, 1])
                with head_col:
                    status_label = "🟢 Active" if notif["is_active"] else "🔴 Inactive"
    with col_post:
        st.markdown(section_title("📢 Post Announcement",
                                  "Broadcast a message to all employees"),
                    unsafe_allow_html=True)
        with st.form("post_notification_form"):
            n_title   = st.text_input("Title *", placeholder="Announcement title…")
            n_message = st.text_area("Message *", height=140,
                                     placeholder="Write your announcement here…")
            post_btn  = st.form_submit_button("📢 Post Announcement")
 
        if post_btn:
            if not n_title or not n_message:
                st.error("Both title and message are required.")
            else:
                try:
                    post_notification(n_title, n_message, admin["employee_id"])
                    st.success("✅ Announcement posted successfully!")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Failed to post: {exc}")
 
    with col_list:
        notifs = get_notifications(include_inactive=True)
        st.markdown(section_title("📋 All Notifications",
                                  f"{len(notifs)} total announcement(s)"),
                    unsafe_allow_html=True)
 
        if not notifs:
            st.info("No notifications yet.")
        else:
            for notif in notifs:
                active_badge = (
                    '<span style="background:#D1FAE5;color:#065F46;border:1px solid #10B981;'
                    'padding:2px 10px;border-radius:20px;font-size:0.7rem;font-weight:700;">'
                    '🟢 Active</span>'
                ) if notif["is_active"] else (
                    '<span style="background:#FEE2E2;color:#991B1B;border:1px solid #EF4444;'
                    'padding:2px 10px;border-radius:20px;font-size:0.7rem;font-weight:700;">'
                    '🔴 Inactive</span>'
                )
                bg = "#fff" if notif["is_active"] else "#F7FAFC"
                with st.container():
                    st.markdown(
                        f"**{notif['title']}** &nbsp; {status_label}",
                        f"""
                        <div style="background:{bg};border:1px solid #E2E8F0;
                                    border-radius:10px;padding:0.85rem 1.1rem;
                                    margin-bottom:0.5rem;
                                    box-shadow:0 2px 8px rgba(13,27,42,0.05);">
                            <div style="display:flex;justify-content:space-between;
                                        align-items:flex-start;gap:0.5rem;">
                                <div style="flex:1;min-width:0;">
                                    <div style="font-weight:800;color:#0D1B2A;font-size:0.9rem;
                                                display:flex;align-items:center;gap:0.5rem;
                                                flex-wrap:wrap;">
                                        {notif['title']} {active_badge}
                                    </div>
                                    <p style="margin:0.4rem 0 0.3rem;color:#4A5568;
                                              font-size:0.82rem;line-height:1.45;">
                                        {notif['message'][:120]}{'…' if len(notif['message']) > 120 else ''}
                                    </p>
                                    <div style="color:#A0AEC0;font-size:0.73rem;">
                                        {format_date(notif['posted_at'])}
                                        · by {notif.get('posted_by') or 'Admin'}
                                    </div>
                                </div>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.caption(
                        f"Posted by {notif.get('posted_by') or 'Admin'} "
                        f"on {format_date(notif['posted_at'])}"
                    )
                    st.write(notif["message"])
 
                with toggle_col:
                    if notif["is_active"]:
                        if st.button("Deactivate", key=f"deact_{notif['id']}"):
                            toggle_notification(notif["id"], False)
                            st.rerun()
                    else:
                        if st.button("Activate", key=f"act_{notif['id']}"):
                            toggle_notification(notif["id"], True)
                            st.rerun()
 
                st.markdown("---")
                    btn_col, _ = st.columns([1, 4])
                    with btn_col:
                        if notif["is_active"]:
                            if st.button("Deactivate", key=f"deact_{notif['id']}"):
                                toggle_notification(notif["id"], False)
                                st.rerun()
                        else:
                            if st.button("Activate", key=f"act_{notif['id']}"):
                                toggle_notification(notif["id"], True)
                                st.rerun()