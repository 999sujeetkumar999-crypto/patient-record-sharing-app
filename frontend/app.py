"""Streamlit entry point for the Patient Record Sharing App frontend."""

from pathlib import Path
import sys

import streamlit as st

# Ensure sibling frontend modules resolve regardless of working directory.
FRONTEND_DIR = Path(__file__).resolve().parent
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from components import render_sidebar_brand
from mock_data import (
    DASHBOARD_STATS,
    HEALTH_STATISTICS,
    MEDICAL_REPORTS,
    MOCK_SHARE_HISTORY,
    PATIENT_PROFILE,
)
from styles import get_theme_css
from views import (
    render_dashboard_page,
    render_medical_reports_page,
    render_profile_page,
    render_share_records_page,
    render_upload_reports_page,
)

NAV_OPTIONS = (
    "Dashboard",
    "My Profile",
    "Medical Reports",
    "Upload Reports",
    "Share Records",
)


def main() -> None:
    """Configure the Streamlit app, sidebar navigation, and active page view."""
    st.set_page_config(
        page_title="CareVault | Patient Record Sharing App",
        page_icon="🩺",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.markdown(get_theme_css(), unsafe_allow_html=True)

    with st.sidebar:
        render_sidebar_brand()
        selected_page = st.radio(
            "Navigation",
            options=NAV_OPTIONS,
            index=0,
            key="sidebar_navigation",
        )
        st.markdown("---")
        st.caption(
            f"Signed in as **{PATIENT_PROFILE['name']}** "
            f"({PATIENT_PROFILE['patient_id']})"
        )
        st.caption("UI Prototype • Dummy Data Only")

    page_handlers = {
        "Dashboard": lambda: render_dashboard_page(
            PATIENT_PROFILE,
            DASHBOARD_STATS,
            MEDICAL_REPORTS,
            HEALTH_STATISTICS,
        ),
        "My Profile": lambda: render_profile_page(PATIENT_PROFILE),
        "Medical Reports": lambda: render_medical_reports_page(MEDICAL_REPORTS),
        "Upload Reports": render_upload_reports_page,
        "Share Records": lambda: render_share_records_page(
            MEDICAL_REPORTS,
            MOCK_SHARE_HISTORY,
        ),
    }

    page_handlers[selected_page]()


if __name__ == "__main__":
    main()
