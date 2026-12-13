"""Page view renderers for each sidebar navigation section."""

from __future__ import annotations

import html
import streamlit as st

from components import (
    build_mock_qr_svg,
    render_health_statistics_section,
    render_non_diagnostic_notice,
    render_patient_profile_card,
    render_recent_reports_card,
    render_stat_card,
    render_welcome_banner,
)
from upload_section import render_upload_reports_section


def render_dashboard_page(
    profile: dict,
    stats: list[dict],
    reports: list[dict],
    health_stats: dict,
) -> None:
    """Render the primary healthcare dashboard overview."""
    render_welcome_banner(profile["name"])

    # Patient profile card + dedicated Total Reports highlight card
    top_left, top_right = st.columns([2.1, 1])
    with top_left:
        render_patient_profile_card(profile)
    with top_right:
        total_stat = (
            stats[0]
            if stats
            else {"label": "Total Reports", "value": "0", "note": "", "icon": "📄"}
        )
        render_stat_card(total_stat)

    # Secondary KPI metrics row
    secondary_stats = stats[1:]
    if secondary_stats:
        kpi_cols = st.columns(len(secondary_stats))
        for col, stat in zip(kpi_cols, secondary_stats):
            with col:
                render_stat_card(stat)

    # Recent medical reports + Health statistics section
    bottom_left, bottom_right = st.columns([1.25, 1])
    with bottom_left:
        render_recent_reports_card(reports, limit=4)
    with bottom_right:
        render_health_statistics_section(health_stats)

    render_non_diagnostic_notice()


def render_profile_page(profile: dict) -> None:
    """Render the patient profile details page (dummy data)."""
    st.subheader("My Profile")
    render_patient_profile_card(profile)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f"""
            <div class="healthcare-card">
                <div style="font-weight: 700; color: #0F172A; margin-bottom: 0.75rem;">Contact Information</div>
                <div class="profile-kv-label">Email Address</div>
                <div class="profile-kv-value" style="margin-bottom: 0.65rem;">{html.escape(profile["email"])}</div>
                <div class="profile-kv-label">Phone Number</div>
                <div class="profile-kv-value" style="margin-bottom: 0.65rem;">{html.escape(profile["phone"])}</div>
                <div class="profile-kv-label">Home Address</div>
                <div class="profile-kv-value">{html.escape(profile["address"])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
            <div class="healthcare-card">
                <div style="font-weight: 700; color: #0F172A; margin-bottom: 0.75rem;">Care & Emergency Details</div>
                <div class="profile-kv-label">Date of Birth</div>
                <div class="profile-kv-value" style="margin-bottom: 0.65rem;">{html.escape(profile["dob"])}</div>
                <div class="profile-kv-label">Primary Clinic</div>
                <div class="profile-kv-value" style="margin-bottom: 0.65rem;">{html.escape(profile["clinic"])}</div>
                <div class="profile-kv-label">Emergency Contact</div>
                <div class="profile-kv-value">{html.escape(profile["emergency_contact"])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.info("Profile editing is disabled in this frontend-only prototype (dummy data).")


def render_medical_reports_page(reports: list[dict]) -> None:
    """Render searchable list of dummy medical reports with non-diagnostic summaries."""
    st.subheader("Medical Reports")

    filter_col1, filter_col2 = st.columns([2, 1])
    with filter_col1:
        search_query = st.text_input("Search reports by title or provider", placeholder="e.g., CBC, Clearview")
    with filter_col2:
        categories = ["All"] + sorted({r["category"] for r in reports})
        selected_category = st.selectbox("Filter by category", categories)

    filtered = [
        r
        for r in reports
        if (selected_category == "All" or r["category"] == selected_category)
        and (
            not search_query
            or search_query.lower() in r["title"].lower()
            or search_query.lower() in r["provider"].lower()
        )
    ]

    if not filtered:
        st.warning("No dummy reports match your current filter.")
        return

    for report in filtered:
        with st.expander(f'{report["title"]}  —  {report["date"]} ({report["category"]})'):
            meta_cols = st.columns(3)
            meta_cols[0].markdown(f'**Provider:** {report["provider"]}')
            meta_cols[1].markdown(f'**File:** {report["file_type"]} ({report["file_size"]})')
            meta_cols[2].markdown(f'**Status:** {report["status"]}')

            st.markdown("**Extracted Text Preview (Mock OCR):**")
            st.code(report["ocr_excerpt"], language=None)
            st.markdown("**Non-Diagnostic AI Summary (Dummy Preview):**")
            st.write(report["summary"])

    render_non_diagnostic_notice()


def render_upload_reports_page() -> None:
    """Render the modular Medical Report Upload section."""
    render_upload_reports_section()


def render_share_records_page(reports: list[dict], share_history: list[dict]) -> None:
    """Render temporary QR sharing UI and dummy share history."""
    st.subheader("Share Records")
    st.caption("Generate a temporary QR access preview using dummy patient records.")

    left_col, right_col = st.columns([1.2, 1])

    with left_col:
        report_titles = [r["title"] for r in reports]
        selected_reports = st.multiselect(
            "Select reports to include",
            options=report_titles,
            default=report_titles[:2],
        )
        expiry_window = st.selectbox(
            "Access expiration window",
            ["15 Minutes", "1 Hour", "24 Hours"],
            index=1,
        )
        recipient_note = st.text_input(
            "Authorized recipient (optional)",
            placeholder="e.g., Dr. Elena Vance",
        )

        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button("Generate Temporary QR", type="primary", use_container_width=True):
                if not selected_reports:
                    st.warning("Select at least one report to generate a share preview.")
                else:
                    st.session_state["active_qr_share"] = {
                        "reports": selected_reports,
                        "expiry": expiry_window,
                        "recipient": recipient_note.strip() or "Authorized Viewer",
                        "token": f"DEMO-{len(selected_reports)}-{expiry_window.replace(' ', '')}",
                    }
        with btn_col2:
            if st.button("Revoke Active QR", use_container_width=True):
                st.session_state.pop("active_qr_share", None)

    with right_col:
        active_share = st.session_state.get("active_qr_share")
        if active_share:
            qr_svg = build_mock_qr_svg(
                f'{active_share["token"]}|{",".join(active_share["reports"])}'
            )
            st.markdown(
                f"""
                <div class="qr-box">
                    <div style="margin-bottom: 0.75rem;">
                        <span class="status-pill pill-green">Temporary QR Ready</span>
                        <span class="status-pill pill-amber">Expires in {html.escape(active_share["expiry"])}</span>
                    </div>
                    {qr_svg}
                    <div style="font-size: 0.85rem; font-weight: 600; color: #0F172A; margin-top: 0.75rem;">
                        Recipient: {html.escape(active_share["recipient"])}
                    </div>
                    <div style="font-size: 0.78rem; color: #64748B; margin-top: 0.2rem;">
                        Scope: {len(active_share["reports"])} selected report(s) &bull; Mock Token {html.escape(active_share["token"])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="qr-box">
                    <div style="font-weight: 600; color: #0F172A; margin-bottom: 0.35rem;">No Active QR Preview</div>
                    <div style="font-size: 0.85rem; color: #64748B;">
                        Choose reports and click <strong>Generate Temporary QR</strong> to preview a temporary access pass.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("### Recent Share Activity (Dummy Data)")
    for entry in share_history:
        pill_cls = "pill-green" if entry["status"] == "Active" else "pill-slate"
        st.markdown(
            f"""
            <div class="healthcare-card" style="padding: 0.9rem 1.1rem; margin-bottom: 0.65rem;">
                <div style="display: flex; justify-content: space-between; align-items: center; gap: 0.75rem; flex-wrap: wrap;">
                    <div>
                        <div class="report-title">{html.escape(entry["recipient"])}</div>
                        <div class="report-sub">
                            Scope: {html.escape(entry["scope"])} &bull; Created {html.escape(entry["created"])}
                        </div>
                    </div>
                    <span class="status-pill {pill_cls}">{html.escape(entry["expires"])}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
