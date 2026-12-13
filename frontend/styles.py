"""CSS styling for the white-and-blue Patient Record Sharing App UI."""


def get_theme_css() -> str:
    """Return custom CSS implementing a responsive white and blue healthcare theme."""
    return """
    <style>
        /* Global app surface and typography */
        .stApp {
            background-color: #F8FAFC;
            color: #0F172A;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
            max-width: 1380px;
        }

        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
        }

        section[data-testid="stSidebar"] .stRadio > label {
            display: none;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] {
            gap: 0.35rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label {
            background-color: transparent;
            border: 1px solid transparent;
            border-radius: 10px;
            padding: 0.6rem 0.85rem;
            transition: all 0.15s ease-in-out;
            cursor: pointer;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
            background-color: #F1F5F9;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"],
        section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
            background-color: #EFF6FF;
            border-color: #BFDBFE;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
            color: #1D4ED8;
            font-weight: 600;
        }

        /* Sidebar brand header */
        .sidebar-brand {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.25rem 0 1rem 0;
            border-bottom: 1px solid #E2E8F0;
            margin-bottom: 1rem;
        }

        .brand-icon {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: linear-gradient(135deg, #2563EB, #1D4ED8);
            color: #FFFFFF;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 1.15rem;
            flex-shrink: 0;
        }

        .brand-title {
            font-size: 1.05rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.2;
        }

        .brand-subtitle {
            font-size: 0.75rem;
            color: #64748B;
        }

        /* Reusable card containers */
        .healthcare-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1.25rem 1.4rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
            margin-bottom: 1rem;
        }

        /* Welcome banner */
        .welcome-banner {
            background: linear-gradient(135deg, #2563EB 0%, #1E40AF 100%);
            color: #FFFFFF;
            border-radius: 16px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 6px 18px rgba(37, 99, 235, 0.16);
        }

        .welcome-banner h1 {
            margin: 0 0 0.35rem 0;
            font-size: 1.55rem;
            font-weight: 700;
            color: #FFFFFF;
        }

        .welcome-banner p {
            margin: 0;
            font-size: 0.95rem;
            color: #DBEAFE;
            line-height: 1.45;
        }

        /* Patient profile card */
        .profile-header {
            display: flex;
            align-items: center;
            gap: 1rem;
            flex-wrap: wrap;
        }

        .avatar-circle {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            background-color: #EFF6FF;
            border: 2px solid #BFDBFE;
            color: #1D4ED8;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 1.2rem;
            flex-shrink: 0;
        }

        .profile-name {
            font-size: 1.1rem;
            font-weight: 700;
            color: #0F172A;
            margin-bottom: 0.15rem;
        }

        .profile-meta {
            font-size: 0.85rem;
            color: #475569;
        }

        .profile-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
            gap: 0.75rem;
            margin-top: 1rem;
            padding-top: 0.9rem;
            border-top: 1px solid #F1F5F9;
        }

        .profile-kv-label {
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #64748B;
            margin-bottom: 0.15rem;
        }

        .profile-kv-value {
            font-size: 0.92rem;
            font-weight: 600;
            color: #0F172A;
        }

        /* Stat KPI cards */
        .stat-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1.15rem 1.25rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
            height: 100%;
            margin-bottom: 0.75rem;
        }

        .stat-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.65rem;
        }

        .stat-label {
            font-size: 0.84rem;
            font-weight: 600;
            color: #475569;
        }

        .stat-icon {
            width: 34px;
            height: 34px;
            border-radius: 9px;
            background-color: #EFF6FF;
            color: #2563EB;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.95rem;
            font-weight: 700;
        }

        .stat-value {
            font-size: 1.75rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.15;
            margin-bottom: 0.25rem;
        }

        .stat-note {
            font-size: 0.78rem;
            color: #64748B;
        }

        /* Status pills */
        .status-pill {
            display: inline-block;
            padding: 0.2rem 0.6rem;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 600;
            line-height: 1.2;
        }

        .pill-blue {
            background-color: #EFF6FF;
            color: #1D4ED8;
        }

        .pill-green {
            background-color: #DCFCE7;
            color: #15803D;
        }

        .pill-amber {
            background-color: #FEF3C7;
            color: #B45309;
        }

        .pill-slate {
            background-color: #F1F5F9;
            color: #475569;
        }

        /* Report rows */
        .report-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 1rem;
            padding: 0.85rem 0;
            border-bottom: 1px solid #F1F5F9;
            flex-wrap: wrap;
        }

        .report-item:last-child {
            border-bottom: none;
            padding-bottom: 0.15rem;
        }

        .report-title {
            font-weight: 600;
            font-size: 0.95rem;
            color: #0F172A;
        }

        .report-sub {
            font-size: 0.8rem;
            color: #64748B;
            margin-top: 0.15rem;
        }

        /* Horizontal progress bars for health statistics */
        .bar-row {
            margin-bottom: 0.8rem;
        }

        .bar-row:last-child {
            margin-bottom: 0;
        }

        .bar-header {
            display: flex;
            justify-content: space-between;
            font-size: 0.83rem;
            margin-bottom: 0.3rem;
            color: #334155;
            font-weight: 500;
        }

        .bar-track {
            width: 100%;
            height: 8px;
            border-radius: 9999px;
            background-color: #EFF6FF;
            overflow: hidden;
        }

        .bar-fill {
            height: 100%;
            border-radius: 9999px;
            background: linear-gradient(90deg, #3B82F6, #1D4ED8);
        }

        /* Informational disclaimer banner */
        .disclaimer-banner {
            background-color: #EFF6FF;
            border: 1px solid #BFDBFE;
            border-left: 4px solid #2563EB;
            border-radius: 10px;
            padding: 0.8rem 1rem;
            font-size: 0.84rem;
            color: #1E3A8A;
            margin-top: 0.75rem;
        }

        /* QR Preview card */
        .qr-box {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1.25rem;
            text-align: center;
        }

        /* Primary button accent */
        .stButton > button[kind="primary"] {
            background-color: #2563EB;
            border-color: #2563EB;
            color: #FFFFFF;
            border-radius: 8px;
            font-weight: 600;
        }

        .stButton > button[kind="primary"]:hover {
            background-color: #1D4ED8;
            border-color: #1D4ED8;
        }

        .stButton > button {
            border-radius: 8px;
        }

        /* Responsive adjustments */
        @media (max-width: 768px) {
            .block-container {
                padding-top: 1rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .welcome-banner {
                padding: 1.15rem 1.2rem;
            }
            .welcome-banner h1 {
                font-size: 1.25rem;
            }
            .healthcare-card {
                padding: 1rem;
            }
        }
    </style>
    """
