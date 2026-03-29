"""Authentication utilities — login, registration, session helpers."""
 
import bcrypt
import streamlit as st
 
from database.db_config import execute_query, execute_insert
 
 
# ---------------------------------------------------------------------------
# Password helpers
# ---------------------------------------------------------------------------
 
def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()
 
 
def verify_password(plain: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(plain.encode(), hashed.encode())
    except Exception:
        return False
 
 
# ---------------------------------------------------------------------------
# Auth operations
# ---------------------------------------------------------------------------
 
def login(employee_id: str, password: str):
    """
    Attempt login.
    Returns employee dict on success, or None on failure.
    """
    rows = execute_query(
        "SELECT * FROM employees WHERE employee_id = %s", (employee_id.strip(),)
    )
    if not rows:
        return None
    employee = dict(rows[0])
    if not verify_password(password, employee["password_hash"]):
        return None
    return employee
 
 
def register_employee(
    employee_id: str,
    name: str,
    email: str,
    password: str,
    designation: str = "",
    department: str = "",
    phone: str = "",
    join_date=None,
) -> dict:
    """
    Register a new employee (role='employee').
    Returns the newly created employee row.
    Raises ValueError for duplicate employee_id / email.
    """
    # Duplicate checks
    if execute_query(
        "SELECT id FROM employees WHERE employee_id = %s", (employee_id.strip(),)
    ):
        raise ValueError(f"Employee ID '{employee_id}' is already registered.")
    if execute_query(
        "SELECT id FROM employees WHERE email = %s", (email.strip().lower(),)
    ):
        raise ValueError(f"Email '{email}' is already registered.")
 
    pw_hash = hash_password(password)
    row = execute_insert(
        """
        INSERT INTO employees
            (employee_id, name, email, password_hash, designation,
             department, phone, join_date, vacation_balance, role)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 20, 'employee')
        RETURNING *
        """,
        (
            employee_id.strip(),
            name.strip(),
            email.strip().lower(),
            pw_hash,
            designation.strip(),
            department.strip(),
            phone.strip(),
            join_date,
        ),
    )
    return dict(row)
 
 
# ---------------------------------------------------------------------------
# Session helpers
# ---------------------------------------------------------------------------
 
def init_session():
    """Ensure all required session keys exist."""
    defaults = {
        "logged_in": False,
        "employee": None,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val
 
 
def set_session(employee: dict):
    st.session_state["logged_in"] = True
    st.session_state["employee"] = employee
 
 
def clear_session():
    st.session_state["logged_in"] = False
    st.session_state["employee"] = None
 
 
def is_logged_in() -> bool:
    return st.session_state.get("logged_in", False)
 
 
def current_user() -> dict | None:
    return st.session_state.get("employee")
 
 
def is_admin() -> bool:
    user = current_user()
    return bool(user and user.get("role") == "admin")
 
 
def require_login():
    """
    Call at the top of every page.
    Redirects to the main app page if the user is not logged in.
    """
    init_session()
    if not is_logged_in():
        st.warning("Please log in to access this page.")
        st.stop()
 
 
def require_admin():
    """Call on admin-only pages."""
    require_login()
    if not is_admin():
        st.error("⛔ You do not have permission to access this page.")
        st.stop()