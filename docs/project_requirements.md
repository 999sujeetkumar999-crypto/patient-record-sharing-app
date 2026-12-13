# Project Requirements — Patient Record Sharing App

## 1. Project Objective

The objective of the **Patient Record Sharing App** is to provide a secure, patient-centric platform for storing, organizing, and sharing electronic medical records (EMRs) between patients and authorized healthcare providers. The platform aims to eliminate fragmented health histories, give patients granular control over who can access their medical data and for how long, and leverage AI capabilities to summarize complex clinical documents into clear, actionable insights.

---

## 2. Core Features

### Patient & Provider Management
- **User Registration & Profiles:** Separate onboarding and profile workflows for patients and verified healthcare providers.
- **Role-Based Access:** Clear separation of capabilities between patients (record owners), doctors/clinicians (authorized viewers/contributors), and system administrators.

### Medical Record Management
- **Record Upload & Storage:** Support for uploading and categorizing medical documents (lab results, prescriptions, imaging reports, discharge summaries, and clinical notes).
- **Structured Health Timeline:** Chronological view of patient visits, diagnoses, medications, and diagnostic reports.
- **Version Tracking:** Maintain historical record versions and metadata when documents are updated or annotated.

### Secure Record Sharing & Consent
- **Granular Consent Controls:** Patients can grant, restrict, or revoke access to specific records or categories for individual providers.
- **Time-Limited Share Links / Access Grants:** Support expiring access tokens or scheduled permission windows for consultations and referrals.
- **Emergency Access Protocol:** Optional controlled break-glass access workflow with mandatory justification and immediate audit notifications.

### AI Engine Capabilities
- **Record Summarization:** Generate concise, human-readable summaries of lengthy clinical reports and multi-visit histories.
- **Key Information Extraction:** Identify and tag structured clinical entities (medications, dosages, allergies, lab values, and diagnoses) to aid search and review.
- **Patient-Friendly Explanations:** Translate medical terminology into accessible language while preserving original clinical documents.

### Auditing & Notifications
- **Immutable Access Logs:** Track every view, download, upload, share grant, and revocation with timestamps and actor identities.
- **Real-Time Alerts:** Notify patients whenever their records are accessed, shared, or modified.

---

## 3. Technology Stack

> **Note:** The stack below reflects the planned architecture aligned with the repository layout (`frontend/`, `backend/`, `ai_engine/`, `database/`, `tests/`).

| Layer | Planned Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend** | React / TypeScript (or Next.js) | Responsive web interface for patients and healthcare providers |
| **Backend** | Python (FastAPI) | RESTful API services, authentication, consent enforcement, and orchestration |
| **AI Engine** | Python (NLP / LLM SDKs & document parsers) | Medical document summarization, entity extraction, and text processing |
| **Database** | PostgreSQL + Encrypted Object Storage | Relational metadata, consent policies, audit logs, and encrypted document storage |
| **Testing** | Pytest, Integration & E2E Test Suites | Automated unit, API, security, and workflow verification |

---

## 4. Security Requirements

Because the application handles sensitive Protected Health Information (PHI), security and privacy must be enforced across every layer:

### Authentication & Access Control
- **Strong Authentication:** Secure password hashing (e.g., Argon2 or bcrypt), short-lived signed access tokens (JWT) with refresh token rotation, and Multi-Factor Authentication (MFA).
- **Least-Privilege RBAC & ABAC:** Enforce both role-based and consent/attribute-based authorization checks on every API endpoint before returning any patient data.
- **Session Management:** Automatic session timeouts, token revocation on logout or password change, and rate limiting on authentication endpoints.

### Data Protection & Encryption
- **Encryption in Transit:** Mandatory TLS 1.2+ (HTTPS) for all client-server and service-to-service communication.
- **Encryption at Rest:** AES-256 encryption for stored medical files and database-level encryption for sensitive patient identifiers and health records.
- **Key & Secret Management:** Store API keys, database credentials, and encryption keys outside source control via environment variables or a dedicated secrets manager.

### Privacy, Compliance & Auditability
- **Audit Trail Integrity:** Maintain tamper-evident, append-only audit logs capturing who accessed what record, when, from where, and under which consent grant.
- **Data Minimization & Redaction:** Strip or mask unnecessary personally identifiable information (PII/PHI) before sending text to external or internal AI processing pipelines, and avoid logging sensitive health data in application logs.
- **Compliance Alignment:** Design data retention, export, and deletion workflows to align with healthcare privacy regulations such as HIPAA and GDPR.

### Application & Infrastructure Security
- **Input Validation & File Safety:** Strict schema validation, file-type/size verification, and malware scanning for uploaded medical documents.
- **Secure Coding Practices:** Protection against OWASP Top 10 risks (SQL injection, XSS, CSRF, broken object-level authorization / BOLA).
