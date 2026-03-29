"""General-purpose helper functions for the Employee Management Portal."""
 
from __future__ import annotations
 
import re
from datetime import date, timedelta
from typing import Optional
 
import streamlit as st
 
from database.db_config import execute_query, execute_insert
 
 
# ---------------------------------------------------------------------------
# Employee helpers
# ---------------------------------------------------------------------------
 
def get_employee(employee_id: str) -> Optional[dict]:
    rows = execute_query(
        "SELECT * FROM employees WHERE employee_id = %s", (employee_id,)
    )
    return dict(rows[0]) if rows else None
 
 
def update_employee_profile(
    employee_id: str,
    name: str,
    email: str,
    designation: str,
    department: str,
    phone: str,
) -> bool:
    execute_query(
        """
        UPDATE employees
        SET name=%s, email=%s, designation=%s, department=%s, phone=%s
        WHERE employee_id=%s
        """,
        (name, email, designation, department, phone, employee_id),
        fetch=False,
    )
    return True
 
 
def get_all_employees() -> list[dict]:
    rows = execute_query(
        """
        SELECT id, employee_id, name, email, designation, department,
               join_date, phone, vacation_balance, role, created_at
        FROM employees
        ORDER BY created_at DESC
        """
    )
    return [dict(r) for r in rows] if rows else []
 
 
# ---------------------------------------------------------------------------
# Vacation helpers
# ---------------------------------------------------------------------------
 
def submit_vacation_request(
    employee_id: str,
    from_date: date,
    to_date: date,
    reason: str,
) -> dict:
    if from_date > to_date:
        raise ValueError("Start date must be before or equal to end date.")
 
    # Count working days (Mon-Fri)
    days = sum(
        1
        for n in range((to_date - from_date).days + 1)
        if (from_date + timedelta(n)).weekday() < 5
    )
    if days == 0:
        raise ValueError("Selected range contains no working days.")
 
    # Check balance
    emp = get_employee(employee_id)
    if emp and emp["vacation_balance"] < days:
        raise ValueError(
            f"Insufficient vacation balance. Available: {emp['vacation_balance']} days, Requested: {days} days."
        )
 
    row = execute_insert(
        """
        INSERT INTO vacation_requests
            (employee_id, from_date, to_date, days_count, reason, status)
        VALUES (%s, %s, %s, %s, %s, 'pending')
        RETURNING *
        """,
        (employee_id, from_date, to_date, days, reason),
    )
    return dict(row)
 
 
def get_vacation_requests(employee_id: str | None = None) -> list[dict]:
    """Return vacation requests — all if employee_id is None, else filtered."""
    if employee_id:
        rows = execute_query(
            """
            SELECT vr.*, e.name AS employee_name
            FROM vacation_requests vr
            JOIN employees e ON e.employee_id = vr.employee_id
            WHERE vr.employee_id = %s
            ORDER BY vr.created_at DESC
            """,
            (employee_id,),
        )
    else:
        rows = execute_query(
            """
            SELECT vr.*, e.name AS employee_name
            FROM vacation_requests vr
            JOIN employees e ON e.employee_id = vr.employee_id
            ORDER BY vr.created_at DESC
            """
        )
    return [dict(r) for r in rows] if rows else []
 
 
def review_vacation_request(
    request_id: int,
    action: str,        # 'approved' | 'rejected'
    reviewed_by: str,
) -> None:
    if action not in ("approved", "rejected"):
        raise ValueError("Action must be 'approved' or 'rejected'.")
 
    # Fetch request first to update balance on approval
    rows = execute_query(
        "SELECT * FROM vacation_requests WHERE id = %s", (request_id,)
    )
    if not rows:
        raise ValueError("Vacation request not found.")
    req = dict(rows[0])
 
    execute_query(
        """
        UPDATE vacation_requests
        SET status=%s, reviewed_by=%s, reviewed_at=NOW()
        WHERE id=%s
        """,
        (action, reviewed_by, request_id),
        fetch=False,
    )
 
    if action == "approved" and req["status"] == "pending":
        execute_query(
            """
            UPDATE employees
            SET vacation_balance = vacation_balance - %s
            WHERE employee_id = %s
            """,
            (req["days_count"], req["employee_id"]),
            fetch=False,
        )
 
 
# ---------------------------------------------------------------------------
# Notification helpers
# ---------------------------------------------------------------------------
 
def get_notifications(include_inactive: bool = False) -> list[dict]:
    if include_inactive:
        rows = execute_query(
            "SELECT * FROM notifications ORDER BY posted_at DESC"
        )
    else:
        rows = execute_query(
            "SELECT * FROM notifications WHERE is_active = TRUE ORDER BY posted_at DESC"
        )
    return [dict(r) for r in rows] if rows else []
 
 
def post_notification(title: str, message: str, posted_by: str) -> dict:
    row = execute_insert(
        """
        INSERT INTO notifications (title, message, posted_by)
        VALUES (%s, %s, %s)
        RETURNING *
        """,
        (title, message, posted_by),
    )
    return dict(row)
 
 
def mark_notification_read(notification_id: int, employee_id: str) -> None:
    execute_query(
        """
        INSERT INTO notification_reads (notification_id, employee_id)
        VALUES (%s, %s)
        ON CONFLICT (notification_id, employee_id) DO NOTHING
        """,
        (notification_id, employee_id),
        fetch=False,
    )
 
 
def get_unread_count(employee_id: str) -> int:
    rows = execute_query(
        """
        SELECT COUNT(*) AS cnt
        FROM notifications n
        WHERE n.is_active = TRUE
          AND NOT EXISTS (
              SELECT 1 FROM notification_reads nr
              WHERE nr.notification_id = n.id
                AND nr.employee_id = %s
          )
        """,
        (employee_id,),
    )
    return int(rows[0]["cnt"]) if rows else 0
 
 
def toggle_notification(notification_id: int, is_active: bool) -> None:
    execute_query(
        "UPDATE notifications SET is_active = %s WHERE id = %s",
        (is_active, notification_id),
        fetch=False,
    )
 
 
# ---------------------------------------------------------------------------
# UI helpers
# ---------------------------------------------------------------------------
 
STATUS_COLORS = {
    "pending":  "#FFA500",
    "approved": "#28A745",
    "rejected": "#DC3545",
}
 
STATUS_ICONS = {
    "pending":  "⏳",
    "approved": "✅",
    "rejected": "❌",
}
 
 
def status_badge(status: str) -> str:
    color = STATUS_COLORS.get(status, "#666")
    icon  = STATUS_ICONS.get(status, "")
    label = status.capitalize()
    return (
        f'<span style="background:{color};color:#fff;padding:2px 10px;'
        f'border-radius:12px;font-size:0.82rem;font-weight:600;">'
        f"{icon} {label}</span>"
    )
 
 
def validate_email(email: str) -> bool:
    return bool(re.match(r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$", email))
 
 
def format_date(d) -> str:
    if d is None:
        return "—"
    return d.strftime("%d %b %Y") if hasattr(d, "strftime") else str(d)