# UI/UX Layout Plan — Patient Record Sharing App Dashboard

## 1. Design Direction & Healthcare Theme

The dashboard uses a **clean white and blue healthcare theme** designed to feel trustworthy, calm, clinical-grade, and accessible for both patients and authorized clinicians.

### Color Palette

| Token | Hex | Usage |
| :--- | :--- | :--- |
| **Background (Canvas)** | `#F8FAFC` | Subtle cool off-white page background |
| **Surface (Cards / Panels)** | `#FFFFFF` | Primary card, modal, and sidebar surface |
| **Border / Divider** | `#E2E8F0` | Hairline borders separating cards and table rows |
| **Primary Blue** | `#2563EB` | Primary CTAs, active navigation highlight, key icons |
| **Primary Blue Hover** | `#1D4ED8` | Hover/active state for primary buttons |
| **Soft Blue Tint** | `#EFF6FF` | Active nav background, upload dropzone tint, info banners |
| **Deep Navy Text** | `#0F172A` | Headings, primary metrics, high-contrast labels |
| **Secondary Slate Text** | `#475569` | Descriptions, metadata, table subtitles |
| **Muted Text** | `#94A3B8` | Placeholders, timestamps, secondary hints |
| **Success Green** | `#16A34A` / `#DCFCE7` | Verified badge, active QR status, OCR complete pill |
| **Warning Amber** | `#D97706` / `#FEF3C7` | Expiring QR timer, non-diagnostic AI notice |
| **Danger Red** | `#DC2626` / `#FEE2E2` | Revoke access action, validation errors |

### Typography & Spacing
- **Font Family:** `Inter` (fallback: `system-ui, -apple-system, sans-serif`) for crisp legibility on medical data and numbers.
- **Border Radius:** `12px` for cards and panels, `8px` for buttons and inputs, `9999px` for status pills.
- **Spacing & Elevation:** Consistent `24px` grid gap on desktop (`16px` on mobile), subtle `0 1px 3px rgba(15, 23, 42, 0.06)` card shadows, and generous whitespace to prevent visual fatigue.

---

## 2. Overall Dashboard Layout Blueprint

```text
+--------------------+--------------------------------------------------------------+
|  SIDEBAR (260px)   |  TOP HEADER: Welcome & Patient Profile Bar                   |
|                    +--------------------------------------------------------------+
|  [Logo] HealthVault|  HEALTH STATISTICS CARDS (4-Column KPI Row)                  |
|                    |  [Total Records] [AI Summaries] [Active QR Shares] [Last Sync]|
|  - Dashboard (act) +-----------------------------------+--------------------------+
|  - Medical History |  MEDICAL REPORT UPLOAD SECTION    |  QR CODE SHARING SECTION |
|  - Upload Report   |  - Drag & drop PDF / Image zone   |  - Select records & TTL  |
|  - QR Sharing      |  - Category & date metadata       |  - Live QR preview card  |
|  - Access Logs     |  - OCR + AI summary preview state |  - Copy / Revoke actions |
|  - Profile         +-----------------------------------+--------------------------+
|                    |  RECENT MEDICAL RECORDS (Full-Width Interactive List/Table)  |
|  ----------------  |  - Filter by category / search bar                           |
|  [Patient Mini-ID] |  - Report name, category, date, status, View Summary & Share |
|  [Sign Out]        |  - Non-diagnostic AI disclaimer banner                       |
+--------------------+--------------------------------------------------------------+
```

### Responsive Behavior
- **Desktop (`>= 1024px`):** Persistent `260px` left sidebar + 12-column fluid main workspace (`max-width: 1440px`).
- **Tablet (`768px - 1023px`):** Collapsible sidebar drawer; 2x2 grid for health statistics cards; Upload and QR sections stack vertically.
- **Mobile (`< 768px`):** Slide-over navigation drawer triggered by a top-left menu button; single-column stacked layout with compact card padding.

---

## 3. Component Structure

```mermaid
flowchart TD
    App["Dashboard Shell"] --> Sidebar["1. Sidebar Navigation"]
    App --> Main["Main Workspace"]
    Main --> Profile["2. Patient Profile Header"]
    Main --> Stats["3. Health Statistics Cards"]
    Main --> MidRow["Two-Column Action Grid"]
    MidRow --> Upload["4. Medical Report Upload Section"]
    MidRow --> QR["6. QR Code Sharing Section"]
    Main --> Records["5. Recent Medical Records"]
```

---

## 4. Detailed Section Specifications

### 1. Sidebar Navigation
- **Brand Header:** Clean medical cross/shield icon in Primary Blue (`#2563EB`) with app title.
- **Navigation Links:**
  - `Dashboard` (active state highlighted with `#EFF6FF` background and `#2563EB` text/indicator bar)
  - `Medical History`
  - `Upload Report`
  - `QR Sharing`
  - `Access Logs`
  - `Profile & Settings`
- **Footer Area:** Compact patient status indicator and `Sign Out` button.

### 2. Patient Profile
- **Placement:** Top header card spanning the main workspace.
- **Contents:**
  - Patient avatar/initials badge (`#EFF6FF` circle with `#2563EB` initials)
  - Full name, masked/formatted Patient ID (e.g., `PT-2026-0418`), and verified account pill
  - Quick clinical snapshot pills: `Age`, `Blood Group` (e.g., `O+`), and `Allergies` alert pill
  - Action button: `Edit Profile` (opens placeholder modal/view)

### 3. Health Statistics Cards
- **Layout:** 4 equal-width KPI cards across the top row.
- **Cards:**
  1. **Total Medical Records** — Count of uploaded reports + monthly trend note.
  2. **AI-Summarized Reports** — Count of documents processed with OCR & non-diagnostic summary.
  3. **Active QR Shares** — Number of currently active temporary share links + next expiry time.
  4. **Recent Activity / Last Upload** — Date of most recent upload or provider access event.
- **Design:** White card, light blue icon badge on top-right, bold `#0F172A` metric value, muted subtitle.

### 4. Medical Report Upload Section
- **Layout:** Left column (`~60%` width on desktop) of the middle action row.
- **Elements:**
  - **Drag-and-Drop Zone:** Dashed `#93C5FD` border on `#EFF6FF` tint, upload icon, file type hints (`PDF, PNG, JPG up to 10 MB`), and `Browse Files` button.
  - **Metadata Inputs:** Report Title, Category dropdown (`Lab Report`, `Prescription`, `Imaging`, `Discharge Summary`), and Report Date picker.
  - **Mock Processing Preview:** Visual step indicator showing `Upload -> OCR Text Extraction -> Non-Diagnostic AI Summary` (UI state only; no backend/AI integration).

### 5. Recent Medical Records
- **Layout:** Full-width card below the middle action row.
- **Header Controls:** Search input + category filter chips (`All`, `Lab Reports`, `Prescriptions`, `Imaging`).
- **Table / Card Rows:**
  - Document Name & Provider/Source
  - Category Badge (color-coded blue/slate pill)
  - Date Uploaded
  - Processing Status (`Summarized`, `OCR Ready`)
  - Row Actions: `View Non-Diagnostic Summary` (opens clean slide-over/modal preview with disclaimer) and `Share via QR`
- **Non-Diagnostic Notice:** Subtle `#FEF3C7` / `#EFF6FF` informational banner clarifying that AI summaries are informational only and do not replace medical advice.

### 6. QR Code Sharing Section
- **Layout:** Right column (`~40%` width on desktop) of the middle action row.
- **Controls:**
  - **Record Scope Selector:** Choose `All Recent Records` or `Selected Report(s)`.
  - **Expiry Window Selector:** `15 Minutes`, `1 Hour`, `24 Hours`.
  - **Primary Action:** `Generate Temporary QR` button (`#2563EB`).
- **QR Preview Card:**
  - Crisp placeholder/generated SVG QR code frame on pure white background.
  - Countdown/expiration status pill (e.g., `Active • Expires in 14:52`).
  - Secondary actions: `Copy Share Link`, `Download QR`, and `Revoke Access` (danger outline button).

---

## 5. Implementation Scope Note

- **Phase 1 (Current):** UI layout plan and visual/component specification only.
- **Phase 2 (Frontend UI):** Build the dashboard interface using static/mock patient data and interactive UI states (modals, filters, mock upload & QR preview) **without** backend APIs or live OCR/AI integration.
