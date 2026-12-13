# User Workflow — Patient Record Sharing App

## Overview

This document describes the end-to-end user journey for a patient onboarding onto the **Patient Record Sharing App**, uploading a medical report for OCR and non-diagnostic AI summarization, reviewing their medical history, and securely sharing records with an authorized recipient via a temporary QR code.

---

## Workflow Diagram

```mermaid
flowchart TD
    A["1. Patient Registration"] --> B["2. Patient Login"]
    B --> C["3. Upload Medical Report"]
    C --> D["4. OCR Extracts Report Text"]
    D --> E["5. AI Generates Non-Diagnostic Summary"]
    E --> F["6. Patient Views Medical History"]
    F --> G["7. Patient Generates Temporary QR Sharing Access"]
    G --> H["8. Authorized Person Views Shared Records"]
```

---

## Step-by-Step User Journey

### 1. Patient Registration
- A new patient creates an account by providing basic profile information (such as name, contact details, and date of birth) and setting up secure login credentials.
- Identity/contact verification (e.g., email or phone verification) is completed before activating the account.

### 2. Patient Login
- The registered patient signs in using their credentials (and Multi-Factor Authentication, if enabled).
- Upon successful verification, an authenticated session is established, granting access to the patient's personal health dashboard.

### 3. Upload Medical Report
- From the dashboard, the patient selects a medical document (e.g., lab result, prescription, discharge summary, or imaging report in PDF or image format) to upload.
- The patient may add optional metadata such as report type, date, or provider name.
- The file is validated for supported format and size, encrypted, and stored securely.

### 4. OCR Extracts Report Text
- Once the report is uploaded, the system passes scanned images or PDF pages through an Optical Character Recognition (OCR) pipeline.
- The OCR step converts visual document contents into structured, machine-readable text while preserving the original uploaded file unchanged.

### 5. AI Generates a Non-Diagnostic Summary
- The extracted text is sent to the AI engine (with unnecessary personal identifiers minimized or masked where applicable).
- The AI generates a concise, plain-language **non-diagnostic summary** highlighting key observations, listed medications, or test sections to help the patient understand the document.
- The summary includes a clear notice stating that it is informational only and does not constitute medical advice or a clinical diagnosis.

### 6. Patient Views Medical History
- The patient navigates to their medical history timeline to browse uploaded records chronologically.
- For each entry, the patient can inspect the original medical report, review the OCR-extracted text, and read the AI-generated non-diagnostic summary.

### 7. Patient Generates Temporary QR Sharing Access
- When preparing to share records with a doctor, caregiver, or specialist, the patient selects the specific record(s) or categories to share and sets an expiration window (e.g., 15 minutes, 24 hours).
- The system creates a scoped, time-limited access token and renders it as a temporary QR code (alongside an optional one-time verification code).
- The patient can view active share grants and revoke access manually at any time before expiration.

### 8. Authorized Person Views Shared Records
- The authorized recipient (such as a treating clinician) scans the temporary QR code.
- The system verifies that the sharing token is valid, unexpired, and not revoked (and prompts for any required verification step).
- Within the permitted scope and time window, the authorized person can view the shared medical reports and summaries, while the system records the access event in the patient's audit log.
