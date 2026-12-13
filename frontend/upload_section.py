"""Modular Medical Report Upload section for the Streamlit frontend.

Handles UI-only file selection, metadata entry, file detail display, and
image previews in session memory without persisting or exposing files publicly.
"""

from __future__ import annotations

from datetime import date
import html
from pathlib import Path

import streamlit as st

REPORT_CATEGORIES = (
    "Blood Test",
    "Diabetes",
    "Blood Pressure",
    "Other",
)

ALLOWED_EXTENSIONS = ["pdf", "png", "jpg", "jpeg"]
SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}
SUPPORTED_IMAGE_MIMES = {"image/png", "image/jpeg", "image/jpg"}


def _format_file_size(size_bytes: int) -> str:
    """Format byte size into a human-readable string."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    return f"{size_bytes / (1024 * 1024):.2f} MB"


def _is_image_file(filename: str, mime_type: str) -> bool:
    """Return True when the uploaded file is a supported PNG or JPG image."""
    ext = Path(filename).suffix.lower()
    return ext in SUPPORTED_IMAGE_EXTENSIONS or mime_type.lower() in SUPPORTED_IMAGE_MIMES


def _build_upload_record(
    uploaded_file: object,
    category: str,
    report_date: date,
    report_title: str,
    provider_name: str,
) -> dict:
    """Create a session-only metadata dictionary for an uploaded report."""
    filename = getattr(uploaded_file, "name", "unknown_file")
    size_bytes = int(getattr(uploaded_file, "size", 0))
    mime_type = getattr(uploaded_file, "type", "") or "application/octet-stream"
    ext = Path(filename).suffix.upper().lstrip(".") or "FILE"
    is_image = _is_image_file(filename, mime_type)

    return {
        "filename": filename,
        "title": report_title.strip() or Path(filename).stem,
        "category": category,
        "report_date": report_date.isoformat(),
        "provider": provider_name.strip() or "Sample Clinic (Dummy)",
        "file_type": ext,
        "mime_type": mime_type,
        "size_bytes": size_bytes,
        "size_label": _format_file_size(size_bytes),
        "is_image": is_image,
        "image_bytes": uploaded_file.getvalue() if is_image else None,
    }


def _render_file_details_card(record: dict) -> None:
    """Render file metadata in a white-and-blue healthcare card."""
    st.markdown(
        f"""
        <div class="healthcare-card">
            <div style="display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 0.85rem;">
                <span style="font-size: 1.02rem; font-weight: 700; color: #0F172A;">Uploaded File Details</span>
                <span class="status-pill pill-green">Private Session Only</span>
            </div>
            <div class="profile-grid" style="margin-top: 0; padding-top: 0; border-top: none;">
                <div>
                    <div class="profile-kv-label">Filename</div>
                    <div class="profile-kv-value">{html.escape(record["filename"])}</div>
                </div>
                <div>
                    <div class="profile-kv-label">File Type</div>
                    <div class="profile-kv-value">{html.escape(record["file_type"])} ({html.escape(record["mime_type"])})</div>
                </div>
                <div>
                    <div class="profile-kv-label">File Size</div>
                    <div class="profile-kv-value">{html.escape(record["size_label"])}</div>
                </div>
                <div>
                    <div class="profile-kv-label">Category</div>
                    <div class="profile-kv-value">{html.escape(record["category"])}</div>
                </div>
                <div>
                    <div class="profile-kv-label">Report Date</div>
                    <div class="profile-kv-value">{html.escape(record["report_date"])}</div>
                </div>
                <div>
                    <div class="profile-kv-label">Source / Lab</div>
                    <div class="profile-kv-value">{html.escape(record["provider"])}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_file_preview(record: dict) -> None:
    """Render an image preview for PNG/JPG uploads or a safe placeholder for PDFs."""
    st.markdown(
        """
        <div class="healthcare-card" style="margin-bottom: 0.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="font-size: 1.02rem; font-weight: 700; color: #0F172A;">Document Preview</span>
                <span class="status-pill pill-blue">No AI / OCR Applied</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if record["is_image"] and record["image_bytes"] is not None:
        st.image(
            record["image_bytes"],
            caption=f'{record["filename"]} ({record["category"]} • {record["report_date"]})',
            width="stretch",
        )
    else:
        st.info(
            f'PDF document "{record["filename"]}" ({record["size_label"]}) attached in private session memory. '
            "Inline PDF text extraction (OCR) and AI summarization are not enabled yet."
        )


def _render_session_history(uploads: list[dict]) -> None:
    """Render list of reports uploaded during the current private session."""
    if not uploads:
        return

    header_col, action_col = st.columns([3, 1])
    with header_col:
        st.markdown("### Uploaded Reports (Current Session • Dummy Data)")
    with action_col:
        if st.button("Clear Session List", use_container_width=True):
            st.session_state["uploaded_reports_session"] = []
            st.session_state.pop("last_uploaded_record", None)
            st.rerun()

    for item in reversed(uploads):
        st.markdown(
            f"""
            <div class="healthcare-card" style="padding: 0.9rem 1.1rem; margin-bottom: 0.6rem;">
                <div style="display: flex; justify-content: space-between; align-items: center; gap: 0.75rem; flex-wrap: wrap;">
                    <div>
                        <div class="report-title">{html.escape(item["title"])}</div>
                        <div class="report-sub">
                            File: {html.escape(item["filename"])} &bull; {html.escape(item["size_label"])} &bull;
                            Date: {html.escape(item["report_date"])}
                        </div>
                    </div>
                    <div style="display: flex; gap: 0.4rem; flex-wrap: wrap;">
                        <span class="status-pill pill-blue">{html.escape(item["category"])}</span>
                        <span class="status-pill pill-slate">{html.escape(item["file_type"])}</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_upload_reports_section() -> None:
    """Render the functional Medical Report Upload page (session-only, no backend/AI)."""
    st.subheader("Upload Medical Reports")
    st.caption(
        "Upload PDF, PNG, or JPG medical reports for private in-session preview. "
        "Files are kept in local session memory only and are never exposed publicly or sent to OCR/AI."
    )

    if "uploaded_reports_session" not in st.session_state:
        st.session_state["uploaded_reports_session"] = []

    form_col, preview_col = st.columns([1.1, 1])

    with form_col:
        uploaded_file = st.file_uploader(
            "Choose a medical report file (PDF, PNG, JPG)",
            type=ALLOWED_EXTENSIONS,
            help="Accepted formats: PDF, PNG, JPG. Stored only in your private session.",
        )

        report_title = st.text_input(
            "Report Title (optional)",
            placeholder="e.g., Fasting Blood Sugar Report",
        )

        meta_col1, meta_col2 = st.columns(2)
        with meta_col1:
            category = st.selectbox(
                "Report Category",
                options=REPORT_CATEGORIES,
                index=0,
            )
        with meta_col2:
            report_date = st.date_input(
                "Report Date",
                value=date.today(),
            )

        provider_name = st.text_input(
            "Clinic / Lab Name (optional dummy metadata)",
            placeholder="e.g., Clearview Diagnostics Lab",
        )

        submitted = st.button(
            "Upload Medical Report",
            type="primary",
            use_container_width=True,
        )

        if submitted:
            if uploaded_file is None:
                st.warning("Please select a PDF, PNG, or JPG file before uploading.")
            else:
                record = _build_upload_record(
                    uploaded_file=uploaded_file,
                    category=category,
                    report_date=report_date,
                    report_title=report_title,
                    provider_name=provider_name,
                )
                st.session_state["last_uploaded_record"] = record
                st.session_state["uploaded_reports_session"].append(record)
                st.success(
                    f'Report "{record["filename"]}" uploaded successfully under '
                    f'{record["category"]} ({record["report_date"]}).'
                )

    with preview_col:
        if uploaded_file is not None:
            active_record = _build_upload_record(
                uploaded_file=uploaded_file,
                category=category,
                report_date=report_date,
                report_title=report_title,
                provider_name=provider_name,
            )
        else:
            active_record = st.session_state.get("last_uploaded_record")

        if active_record is not None:
            _render_file_details_card(active_record)
            _render_file_preview(active_record)
        else:
            st.markdown(
                """
                <div class="healthcare-card" style="text-align: center; padding: 2rem 1.25rem;">
                    <div style="font-size: 1.05rem; font-weight: 700; color: #0F172A; margin-bottom: 0.4rem;">
                        No Report Selected Yet
                    </div>
                    <div style="font-size: 0.88rem; color: #64748B;">
                        Select a <strong>PDF</strong>, <strong>PNG</strong>, or <strong>JPG</strong> file on the left
                        to inspect file details and preview supported images.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    _render_session_history(st.session_state["uploaded_reports_session"])

    st.markdown(
        """
        <div class="disclaimer-banner">
            <strong>Privacy &amp; Prototype Notice:</strong> Uploaded files stay strictly inside your
            private local Streamlit session, are never written to public folders or GitHub, and do not
            trigger OCR or AI analysis yet.
        </div>
        """,
        unsafe_allow_html=True,
    )
