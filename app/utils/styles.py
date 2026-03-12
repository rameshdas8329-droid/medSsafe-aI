"""
Custom CSS Styles and UI Components
"""

import streamlit as st

def apply_custom_styles():
    """Apply custom CSS styles"""
    st.markdown("""
    <style>
        /* Main Theme */
        :root {
            --primary: #0ea5e9;
            --secondary: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --dark: #0f172a;
            --light: #f8fafc;
        }

        .stApp {
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        }

        /* Header */
        .main-header {
            background: linear-gradient(135deg, #0284c7 0%, #0ea5e9 100%);
            padding: 2rem;
            border-radius: 20px;
            color: white;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 10px 40px rgba(14, 165, 233, 0.3);
        }

        .main-header h1 {
            font-size: 3rem;
            font-weight: 800;
            margin: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }

        /* Cards */
        .metric-card {
            background: white;
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 0 4px 20px rgba(0,0,0,0.08);
            border-left: 5px solid var(--primary);
            transition: transform 0.3s ease;
        }

        .metric-card:hover {
            transform: translateY(-5px);
        }

        /* Status Badges */
        .status-badge {
            display: inline-block;
            padding: 0.5rem 1rem;
            border-radius: 50px;
            font-weight: 700;
            font-size: 0.9rem;
            text-transform: uppercase;
        }

        .status-low {
            background: #dcfce7;
            color: #166534;
        }

        .status-medium {
            background: #fef3c7;
            color: #92400e;
        }

        .status-high {
            background: #fee2e2;
            color: #991b1b;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }

        /* Alerts */
        .alert-box {
            padding: 1rem 1.5rem;
            border-radius: 12px;
            margin: 0.5rem 0;
            font-weight: 500;
        }

        .alert-danger {
            background: #fee2e2;
            border: 2px solid #ef4444;
            color: #991b1b;
        }

        .alert-warning {
            background: #fef3c7;
            border: 2px solid #f59e0b;
            color: #92400e;
        }

        .alert-success {
            background: #dcfce7;
            border: 2px solid #10b981;
            color: #166534;
        }

        /* Sidebar */
        .css-1d391kg {
            background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        }
    </style>
    """, unsafe_allow_html=True)

def metric_card(title, value, icon, status="normal"):
    """Render metric card"""
    border_color = {
        "normal": "#0ea5e9",
        "success": "#10b981",
        "warning": "#f59e0b",
        "danger": "#ef4444"
    }.get(status, "#0ea5e9")

    st.markdown(f"""
    <div class="metric-card" style="border-left-color: {border_color};">
        <h4 style="color: #64748b; margin: 0;">{icon} {title}</h4>
        <div style="font-size: 2rem; font-weight: 700; color: #0f172a; margin-top: 0.5rem;">
            {value}
        </div>
    </div>
    """, unsafe_allow_html=True)

def status_badge(severity):
    """Generate status badge HTML"""
    status_class = f"status-{severity.lower()}"
    return f'<span class="status-badge {status_class}">{severity}</span>'
