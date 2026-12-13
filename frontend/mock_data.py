"""Dummy patient data and mock medical records for the frontend prototype.

All entries are strictly fictional and used for UI demonstration only.
"""

PATIENT_PROFILE = {
    "name": "Jordan Taylor",
    "initials": "JT",
    "patient_id": "PT-2026-0418",
    "age": 34,
    "dob": "1992-05-14",
    "gender": "Female",
    "blood_group": "O+",
    "phone": "+1 (555) 014-8920",
    "email": "jordan.taylor@example.com",
    "address": "420 Maple Avenue, Suite 3B, Springfield",
    "allergies": ["Penicillin", "Seasonal Pollen"],
    "primary_physician": "Dr. Elena Vance, MD",
    "clinic": "Clearview General Clinic",
    "emergency_contact": "Alex Taylor (+1 555 019-3340)",
    "verified": True,
}

DASHBOARD_STATS = [
    {
        "label": "Total Reports",
        "value": "12",
        "note": "+2 added this month",
        "icon": "📄",
    },
    {
        "label": "Summarized Records",
        "value": "10",
        "note": "Non-diagnostic UI previews",
        "icon": "✨",
    },
    {
        "label": "Active QR Shares",
        "value": "1",
        "note": "Expires in 45 mins",
        "icon": "🔗",
    },
    {
        "label": "Last Activity",
        "value": "Dec 10",
        "note": "Complete Blood Count uploaded",
        "icon": "🕒",
    },
]

MEDICAL_REPORTS = [
    {
        "id": "RPT-101",
        "title": "Complete Blood Count (CBC)",
        "category": "Lab Report",
        "provider": "Clearview Diagnostics Lab",
        "date": "2026-12-10",
        "status": "Summary Ready",
        "file_type": "PDF",
        "file_size": "1.2 MB",
        "ocr_excerpt": (
            "Hemoglobin: 13.4 g/dL | WBC: 6.2 x10^3/uL | Platelets: 245 x10^3/uL. "
            "Sample collected 08:30 AM, fasting status noted."
        ),
        "summary": (
            "Non-diagnostic overview: Routine blood panel documenting hemoglobin, white blood cell, "
            "and platelet measurements. Values are presented as recorded in the laboratory sheet; "
            "consult your clinician for interpretation."
        ),
    },
    {
        "id": "RPT-102",
        "title": "Lipid Panel & Metabolic Screen",
        "category": "Lab Report",
        "provider": "Metro Health Pathology",
        "date": "2026-11-24",
        "status": "Summary Ready",
        "file_type": "PDF",
        "file_size": "940 KB",
        "ocr_excerpt": (
            "Total Cholesterol: 184 mg/dL | HDL: 58 mg/dL | LDL: 108 mg/dL | "
            "Fasting Glucose: 92 mg/dL."
        ),
        "summary": (
            "Non-diagnostic overview: Annual cholesterol and fasting blood glucose panel. "
            "Contains baseline lipid sub-fractions and metabolic electrolyte entries for physician review."
        ),
    },
    {
        "id": "RPT-103",
        "title": "Chest X-Ray (PA & Lateral)",
        "category": "Imaging",
        "provider": "Clearview Radiology Center",
        "date": "2026-11-05",
        "status": "Summary Ready",
        "file_type": "PNG",
        "file_size": "3.4 MB",
        "ocr_excerpt": (
            "Radiology report text: PA and lateral chest views obtained. Heart size and "
            "mediastinal contours documented; lung fields noted as clear."
        ),
        "summary": (
            "Non-diagnostic overview: Chest imaging study with two standard views. "
            "The attached radiologist note describes clear lung fields and unremarkable cardiac silhouette."
        ),
    },
    {
        "id": "RPT-104",
        "title": "Allergy & Antihistamine Prescription",
        "category": "Prescription",
        "provider": "Dr. Elena Vance, MD",
        "date": "2026-10-18",
        "status": "OCR Ready",
        "file_type": "PDF",
        "file_size": "480 KB",
        "ocr_excerpt": (
            "Rx: Cetirizine 10 mg once daily as needed for seasonal allergy symptoms. "
            "Quantity: 30 tablets. Refills: 2."
        ),
        "summary": (
            "Non-diagnostic overview: Outpatient prescription listing daily oral antihistamine dosage "
            "and refill count for seasonal allergy management."
        ),
    },
    {
        "id": "RPT-105",
        "title": "Annual Wellness Checkup Summary",
        "category": "Clinical Note",
        "provider": "Clearview General Clinic",
        "date": "2026-09-12",
        "status": "Summary Ready",
        "file_type": "PDF",
        "file_size": "760 KB",
        "ocr_excerpt": (
            "Annual preventive visit. BP: 118/76 mmHg | HR: 68 bpm | Temp: 98.4 F. "
            "Routine immunizations reviewed."
        ),
        "summary": (
            "Non-diagnostic overview: Preventive annual physical visit note documenting vital signs, "
            "immunization status, and follow-up lab recommendations."
        ),
    },
]

HEALTH_STATISTICS = {
    "category_counts": [
        {"category": "Lab Reports", "count": 5, "percent": 42},
        {"category": "Imaging", "count": 2, "percent": 17},
        {"category": "Prescriptions", "count": 3, "percent": 25},
        {"category": "Clinical Notes", "count": 2, "percent": 16},
    ],
    "monthly_uploads": {
        "Month": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "Reports": [1, 2, 1, 2, 4, 2],
    },
    "vitals_snapshot": [
        {"label": "Blood Pressure", "value": "118 / 76 mmHg", "tag": "Recorded Sep 12"},
        {"label": "Resting Heart Rate", "value": "68 bpm", "tag": "Recorded Sep 12"},
        {"label": "Fasting Glucose", "value": "92 mg/dL", "tag": "Recorded Nov 24"},
        {"label": "Total Cholesterol", "value": "184 mg/dL", "tag": "Recorded Nov 24"},
    ],
}

MOCK_SHARE_HISTORY = [
    {
        "recipient": "Dr. Elena Vance (Primary Care)",
        "scope": "Complete Blood Count (CBC), Lipid Panel",
        "created": "2026-12-13 10:30",
        "expires": "Active (45 mins left)",
        "status": "Active",
    },
    {
        "recipient": "Clearview Radiology Desk",
        "scope": "Chest X-Ray (PA & Lateral)",
        "created": "2026-11-05 14:15",
        "expires": "Expired",
        "status": "Expired",
    },
]
