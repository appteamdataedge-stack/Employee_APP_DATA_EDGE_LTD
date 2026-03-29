"""
Notifications — view announcements, mark as read, show unread badge.
Notifications — enterprise design with unread badges, glassmorphism cards, mark-as-read.
"""
 
import sys

Expand 3 hidden lines
import streamlit as st
from utils.auth import require_login, current_user, clear_session
from utils.helpers import (
    get_notifications,
    mark_notification_read,
    get_unread_count,
    format_date,
    get_notifications, mark_notification_read,
    get_unread_count, format_date,
)
from utils.styles import (
    ENTERPRISE_CSS, get_logo_html, page_hero,
    sidebar_user_card, section_title, stat_card_html,
)
from database.db_config import execute_query
 
st.set_page_config(
    page_title="Notifications — Data Edge",
    page_icon="🔔",
    layout="wide",
)
st.markdown(ENTERPRISE_CSS, unsafe_allow_html=True)
require_login()
 
user = current_user()
user   = current_user()
unread = get_unread_count(user["employee_id"])
 
# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"**{user['name']}**")
    st.caption(f"ID: {user['employee_id']}")
    if unread:
        st.warning(f"🔔 {unread} unread")
    st.divider()
    if st.button("🚪 Logout"):
    st.markdown(get_logo_html("sidebar"), unsafe_allow_html=True)
    st.markdown(
        sidebar_user_card(user["name"], user["employee_id"], user["role"], unread),
        unsafe_allow_html=True,
    )
    st.markdown("---")
    if st.button("🚪 Logout", key="notif_logout"):
        clear_session()
        st.switch_page("app.py")
 
# ── Page header ────────────────────────────────────────────────────────────
title_col, badge_col = st.columns([4, 1])
with title_col:
    st.title("🔔 Notifications")
with badge_col:
    if unread:
        st.markdown(
            f"""
            <div style="background:#DC3545;color:#fff;border-radius:50%;
                        width:44px;height:44px;display:flex;align-items:center;
                        justify-content:center;font-size:1.2rem;font-weight:700;
                        margin-top:18px;">
                {unread}
            </div>
            """,
            unsafe_allow_html=True,
        )
# ── Page hero ────────────────────────────────────────────────────────────────
notifications = get_notifications()
total = len(notifications)
 
st.markdown("---")
st.markdown(
    page_hero("🔔 Notifications",
              "Stay up to date with company announcements.", icon=""),
    unsafe_allow_html=True,
)
 
notifications = get_notifications()
# ── Summary cards ─────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        stat_card_html("📢", "Total Announcements", total,
                       color="#3182CE", sub="All company posts"),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        stat_card_html("🔔", "Unread", unread,
                       color="#EF4444" if unread else "#10B981",
                       sub="Unseen by you"),
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        stat_card_html("✅", "Read", total - unread,
                       color="#059669", sub="Already seen"),
        unsafe_allow_html=True,
    )
 
st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)
 
# ── Notification list ─────────────────────────────────────────────────────────
st.markdown(
    section_title("📋 Announcements", "Latest company news and updates"),
    unsafe_allow_html=True,
)
 
if not notifications:
    st.info("No announcements at the moment. Check back later!")
    st.markdown(
        """
        <div style="background:#fff;border:1px solid #E2E8F0;border-radius:12px;
                    padding:3rem 2rem;text-align:center;color:#718096;
                    box-shadow:0 4px 20px rgba(13,27,42,0.06);">
            <div style="font-size:3rem;margin-bottom:0.75rem;">📭</div>
            <p style="font-weight:700;color:#0D1B2A;margin:0;">No announcements yet</p>
            <p style="margin:0.3rem 0 0;font-size:0.88rem;">
                Check back later for company updates.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    # Fetch already-read IDs for this employee
    from database.db_config import execute_query
    # Fetch read IDs
    read_rows = execute_query(
        "SELECT notification_id FROM notification_reads WHERE employee_id = %s",
        (user["employee_id"],),
    )
    read_ids = {r["notification_id"] for r in read_rows} if read_rows else set()
 
    # "Mark all as read" button
    unread_notifs = [n for n in notifications if n["id"] not in read_ids]
 
    # Mark all as read button
    if unread_notifs:
        if st.button("✅ Mark All as Read"):
            for n in unread_notifs:
                mark_notification_read(n["id"], user["employee_id"])
            st.success("All notifications marked as read.")
            st.rerun()
        col_btn, _ = st.columns([1, 4])
        with col_btn:
            if st.button("✅ Mark All as Read"):
                for n in unread_notifs:
                    mark_notification_read(n["id"], user["employee_id"])
                st.success("All notifications marked as read.")
                st.rerun()
 
    st.markdown("")
    st.markdown("<div style='margin-top:0.5rem;'></div>", unsafe_allow_html=True)
 
    for notif in notifications:
        is_read  = notif["id"] in read_ids
        bg_color = "#f0f8ff" if not is_read else "#f9f9f9"
        border   = "#1A3C5E"  if not is_read else "#ccc"
        dot      = "🔵" if not is_read else "⚪"
 
        with st.container():
            st.markdown(
                f"""
                <div style="background:{bg_color};border-left:4px solid {border};
                            padding:12px 18px;border-radius:6px;margin-bottom:12px;">
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                        <span style="font-weight:700;font-size:1.05rem;">{dot} {notif['title']}</span>
                        <small style="color:#888;">{format_date(notif['posted_at'])}</small>
        bg_color = "#FFFFFF"      if not is_read else "#F7FAFC"
        border   = "#3182CE"      if not is_read else "#E2E8F0"
        lborder  = "#3182CE"      if not is_read else "#CBD5E0"
        dot      = "🔵"           if not is_read else "⚪"
        unread_tag = (
            '<span style="background:#3182CE;color:#fff;padding:2px 10px;'
            'border-radius:20px;font-size:0.68rem;font-weight:700;'
            'margin-left:0.5rem;">NEW</span>'
        ) if not is_read else ""
 
        st.markdown(
            f"""
            <div style="background:{bg_color};border:1.5px solid {border};
                        border-left:5px solid {lborder};border-radius:12px;
                        padding:1.1rem 1.4rem;margin-bottom:0.85rem;
                        box-shadow:0 {'4px 20px rgba(49,130,206,0.10)' if not is_read else '2px 8px rgba(13,27,42,0.05)'};">
                <div style="display:flex;justify-content:space-between;
                            align-items:flex-start;flex-wrap:wrap;gap:0.5rem;">
                    <div style="flex:1;min-width:0;">
                        <div style="font-weight:800;font-size:0.97rem;color:#0D1B2A;
                                    display:flex;align-items:center;flex-wrap:wrap;gap:0.4rem;">
                            {dot} {notif['title']} {unread_tag}
                        </div>
                        <p style="margin:0.5rem 0 0.4rem;color:#2D3748;
                                  font-size:0.88rem;line-height:1.55;">
                            {notif['message']}
                        </p>
                        <div style="color:#A0AEC0;font-size:0.75rem;">
                            Posted by <strong>{notif.get('posted_by') or 'Admin'}</strong>
                            · {format_date(notif['posted_at'])}
                        </div>
                    </div>
                    <p style="margin:8px 0 4px;color:#333;">{notif['message']}</p>
                    <small style="color:#aaa;">Posted by: {notif.get('posted_by') or 'Admin'}</small>
                </div>
                """,
                unsafe_allow_html=True,
            )
            </div>
            """,
            unsafe_allow_html=True,
        )
 
            if not is_read:
        if not is_read:
            col_mark, _ = st.columns([1, 6])
            with col_mark:
                if st.button("Mark as read", key=f"read_{notif['id']}"):
                    mark_notification_read(notif["id"], user["employee_id"])
                    st.rerun()