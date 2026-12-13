"""Reusable UI components for the Patient Record Sharing App frontend."""

from __future__ import annotations

import hashlib
import html
import streamlit as st


def _escape(value: object) -> str:
    """Safely escape text values before embedding in HTML templates."""
    return html.escape(str(value), quote=True)


def render_sidebar_brand() -> None:
    """Render the healthcare brand header at the top of the sidebar."""
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="brand-icon">+</div>
            <div>
                <div class="brand-title">CareVault</div>
                <div class="brand-subtitle">Patient Record Portal</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_welcome_banner(patient_name: str, subtitle: str | None = None) -> None:
    """Render the dashboard welcome header."""
    first_name = _escape(patient_name.split()[0] if patient_name else "Patient")
    text = _escape(
        subtitle
        or "Manage your medical reports, review informational summaries, and share records securely."
    )
    st.markdown(
        f"""
        <div class="welcome-banner">
            <h1>Welcome back, {first_name}</h1>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_patient_profile_card(profile: dict) -> None:
    """Render the patient summary profile card."""
    allergies = ", ".join(profile.get("allergies", [])) or "None reported"
    verified_pill = (
        '<span class="status-pill pill-green">Verified Patient</span>'
        if profile.get("verified")
        else '<span class="status-pill pill-slate">Unverified</span>'
    )

    st.markdown(
        f"""
        <div class="healthcare-card">
            <div class="profile-header">
                <div class="avatar-circle">{_escape(profile.get("initials", "PT"))}</div>
                <div style="flex: 1; min-width: 180px;">
                    <div class="profile-name">{_escape(profile.get("name", ""))}</div>
                    <div class="profile-meta">
                        ID: <strong>{_escape(profile.get("patient_id", ""))}</strong> &bull;
                        {_escape(profile.get("clinic", ""))}
                    </div>
                </div>
                <div>{verified_pill}</div>
            </div>
            <div class="profile-grid">
                <div>
                    <div class="profile-kv-label">Age / Gender</div>
                    <div class="profile-kv-value">{_escape(profile.get("age", ""))} yrs &bull; {_escape(profile.get("gender", ""))}</div>
                </div>
                <div>
                    <div class="profile-kv-label">Blood Group</div>
                    <div class="profile-kv-value">{_escape(profile.get("blood_group", ""))}</div>
                </div>
                <div>
                    <div class="profile-kv-label">Primary Physician</div>
                    <div class="profile-kv-value">{_escape(profile.get("primary_physician", ""))}</div>
                </div>
                <div>
                    <div class="profile-kv-label">Known Allergies</div>
                    <div class="profile-kv-value">{_escape(allergies)}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_stat_card(stat: dict) -> None:
    """Render a single KPI card (e.g., Total Reports)."""
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-top">
                <span class="stat-label">{_escape(stat.get("label", ""))}</span>
                <span class="stat-icon">{_escape(stat.get("icon", "•"))}</span>
            </div>
            <div class="stat-value">{_escape(stat.get("value", "0"))}</div>
            <div class="stat-note">{_escape(stat.get("note", ""))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _status_pill_class(status: str) -> str:
    """Map report or share status text to a badge CSS class."""
    lowered = status.lower()
    if "ready" in lowered or "active" in lowered:
        return "pill-green"
    if "pending" in lowered:
        return "pill-amber"
    return "pill-slate"


def render_recent_reports_card(reports: list[dict], limit: int = 4) -> None:
    """Render the recent medical reports summary card."""
    rows_html = []
    for report in reports[:limit]:
        pill_cls = _status_pill_class(report.get("status", ""))
        rows_html.append(
            f"""
            <div class="report-item">
                <div>
                    <div class="report-title">{_escape(report.get("title", ""))}</div>
                    <div class="report-sub">
                        {_escape(report.get("provider", ""))} &bull; {_escape(report.get("date", ""))}
                    </div>
                </div>
                <div style="display: flex; gap: 0.45rem; align-items: center; flex-wrap: wrap;">
                    <span class="status-pill pill-blue">{_escape(report.get("category", ""))}</span>
                    <span class="status-pill {pill_cls}">{_escape(report.get("status", ""))}</span>
                </div>
            </div>
            """
        )

    st.markdown(
        f"""
        <div class="healthcare-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.65rem;">
                <span style="font-size: 1.05rem; font-weight: 700; color: #0F172A;">Recent Medical Reports</span>
                <span class="status-pill pill-blue">Dummy Preview</span>
            </div>
            {''.join(rows_html)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_health_statistics_section(health_stats: dict) -> None:
    """Render record category breakdown, monthly upload bars, and dummy vitals snapshot."""
    category_bars = []
    for item in health_stats.get("category_counts", []):
        pct = max(0, min(100, int(item.get("percent", 0))))
        category_bars.append(
            f"""
            <div class="bar-row">
                <div class="bar-header">
                    <span>{_escape(item.get("category", ""))}</span>
                    <span>{_escape(item.get("count", 0))} reports ({pct}%)</span>
                </div>
                <div class="bar-track">
                    <div class="bar-fill" style="width: {pct}%;"></div>
                </div>
            </div>
            """
        )

    vitals_html = []
    for vital in health_stats.get("vitals_snapshot", []):
        vitals_html.append(
            f"""
            <div style="padding: 0.65rem 0.75rem; background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px;">
                <div class="profile-kv-label">{_escape(vital.get("label", ""))}</div>
                <div class="profile-kv-value" style="color: #1D4ED8;">{_escape(vital.get("value", ""))}</div>
                <div style="font-size: 0.72rem; color: #64748B; margin-top: 0.15rem;">{_escape(vital.get("tag", ""))}</div>
            </div>
            """
        )

    st.markdown(
        f"""
        <div class="healthcare-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.9rem;">
                <span style="font-size: 1.05rem; font-weight: 700; color: #0F172A;">Health Statistics</span>
                <span class="status-pill pill-slate">Sample Metrics</span>
            </div>
            <div style="font-size: 0.85rem; font-weight: 600; color: #475569; margin-bottom: 0.6rem;">
                Records by Category
            </div>
            {''.join(category_bars)}
            <div style="font-size: 0.85rem; font-weight: 600; color: #475569; margin: 1.1rem 0 0.6rem 0;">
                Latest Recorded Snapshot
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(145px, 1fr)); gap: 0.65rem;">
                {''.join(vitals_html)}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_non_diagnostic_notice() -> None:
    """Display an explicit informational disclaimer banner."""
    st.markdown(
        """
        <div class="disclaimer-banner">
            <strong>Informational UI Preview:</strong> Displayed summaries and metrics use dummy
            patient data only. Summaries are non-diagnostic and do not replace professional medical advice.
        </div>
        """,
        unsafe_allow_html=True,
    )


def build_mock_qr_svg(seed_text: str, size: int = 168) -> str:
    """Generate a deterministic, visual-only SVG QR code placeholder."""
    digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
    grid_size = 21
    cell = size // grid_size
    actual_size = cell * grid_size

    def is_finder(r: int, c: int) -> bool:
        corners = [(0, 0), (0, grid_size - 7), (grid_size - 7, 0)]
        for cr, cc in corners:
            if cr <= r < cr + 7 and cc <= c < cc + 7:
                dr, dc = r - cr, c - cc
                return (
                    dr in (0, 6)
                    or dc in (0, 6)
                    or (2 <= dr <= 4 and 2 <= dc <= 4)
                )
        return False

    def is_finder_zone(r: int, c: int) -> bool:
        return (
            (r < 8 and c < 8)
            or (r < 8 and c >= grid_size - 8)
            or (r >= grid_size - 8 and c < 8)
        )

    rects = []
    for row in range(grid_size):
        for col in range(grid_size):
            if is_finder_zone(row, col):
                filled = is_finder(row, col)
            else:
                idx = (row * grid_size + col) % len(digest)
                bit = (row + col) % 8
                filled = bool((digest[idx] >> bit) & 1)
            if filled:
                rects.append(
                    f'<rect x="{col * cell}" y="{row * cell}" '
                    f'width="{cell}" height="{cell}" fill="#0F172A"/>'
                )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{actual_size}" height="{actual_size}" '
        f'viewBox="0 0 {actual_size} {actual_size}" '
        f'style="background:#FFFFFF; padding:10px; border:1px solid #E2E8F0; border-radius:12px;">'
        f'{"".join(rects)}</svg>'
    )
