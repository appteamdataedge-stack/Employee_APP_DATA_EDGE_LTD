"""Global design system & UI components for Data Edge Employee Portal."""

ENTERPRISE_CSS = """
<style>
/* ────────────────────────────────────────────────────────────────────
   Data Edge Ltd — Global Design System
   ──────────────────────────────────────────────────────────────────── */

/* Color variables */
:root {
    --primary: #0D1B2A;
    --secondary: #1E3A5F;
    --accent: #3182CE;
    --success: #28A745;
    --warning: #FFA500;
    --danger: #DC3545;
    --bg-light: #F7FAFC;
    --text-primary: #2D3748;
    --text-secondary: #718096;
}

/* Hide default Streamlit elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Page background */
.stApp {
    background: linear-gradient(135deg, #F7FAFC 0%, #EDF2F7 100%);
}

/* Main container */
.main .block-container {
    padding: 2rem 3rem 3rem !important;
    max-width: 1400px !important;
}

/* Typography */
h1, h2, h3 {
    color: var(--primary) !important;
    font-weight: 800 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.5rem !important;
    font-weight: 600 !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, var(--secondary) 0%, var(--accent) 100%) !important;
    box-shadow: 0 6px 20px rgba(49,130,206,0.4) !important;
    transform: translateY(-2px) !important;
}

/* Cards */
.card {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.08);
    margin-bottom: 1rem;
}

/* Input fields */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stDateInput > div > div > input,
.stSelectbox > div > div > div {
    border: 1.5px solid #E2E8F0 !important;
    border-radius: 8px !important;
    padding: 0.6rem !important;
    font-size: 0.95rem !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(49,130,206,0.1) !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: transparent;
    border-bottom: 2px solid #E2E8F0;
}

.stTabs [data-baseweb="tab"] {
    height: 50px;
    padding: 0 24px;
    border-radius: 8px 8px 0 0;
    color: var(--text-secondary);
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: white;
    color: var(--primary);
    border-top: 3px solid var(--accent);
}

/* Sidebar */
.css-1d391kg, [data-testid="stSidebar"] {
    background: linear-gradient(180deg, var(--primary) 0%, var(--secondary) 100%) !important;
}

.css-1d391kg h1, [data-testid="stSidebar"] h1,
.css-1d391kg h2, [data-testid="stSidebar"] h2,
.css-1d391kg h3, [data-testid="stSidebar"] h3,
.css-1d391kg p, [data-testid="stSidebar"] p,
.css-1d391kg label, [data-testid="stSidebar"] label {
    color: rgba(255,255,255,0.95) !important;
}

/* Metrics */
.stMetric {
    background: white;
    padding: 1rem;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

/* DataFrames */
.dataframe {
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 2px 12px rgba(0,0,0,0.08);
}

/* Forms */
.stForm {
    background: white;
    padding: 1.5rem;
    border-radius: 12px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.08);
}

/* Alerts */
.stSuccess, .stError, .stWarning, .stInfo {
    border-radius: 8px;
    padding: 1rem 1.25rem;
}
</style>
"""


def get_logo_html(size: str = "medium") -> str:
    """
    Returns the company logo/icon as HTML.
    Size: 'small', 'medium', 'large'
    """
    sizes = {
        "small": "40px",
        "medium": "60px",
        "large": "80px"
    }
    dimension = sizes.get(size, "60px")
    
    return f"""
    <div style="
        width: {dimension};
        height: {dimension};
        background: linear-gradient(135deg, #0D1B2A 0%, #3182CE 100%);
        border-radius: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: calc({dimension} * 0.5);
        margin: 0 auto;
        box-shadow: 0 8px 24px rgba(13,27,42,0.3);
    ">
        🏢
    </div>
    """


def status_badge(status: str) -> str:
    """Returns an HTML badge for vacation request status."""
    colors = {
        "pending":  "#FFA500",
        "approved": "#28A745",
        "rejected": "#DC3545",
    }
    icons = {
        "pending":  "⏳",
        "approved": "✅",
        "rejected": "❌",
    }
    color = colors.get(status, "#666")
    icon = icons.get(status, "")
    label = status.capitalize()
    
    return (
        f'<span style="background:{color};color:#fff;padding:4px 12px;'
        f'border-radius:12px;font-size:0.82rem;font-weight:600;'
        f'display:inline-block;">'
        f"{icon} {label}</span>"
    )
