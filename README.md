# Enterprise Penetration Testing & Vulnerability Assessment (VAPT) – Capstone Project

**Organization:** SecureTech Solutions Pvt. Ltd.  
**Prepared by:** Bharath S S — Cybersecurity Intern  
**Classification:** Confidential – Internal Assessment  

---

## Project Overview

This repository contains the complete, reproducible **Enterprise Penetration Testing & Vulnerability Assessment (VAPT) – Capstone Project**, including:
- A **professional 15–20 page PDF assessment report** ([REPORT/Enterprise_VAPT_Report.pdf](REPORT/Enterprise_VAPT_Report.pdf)) styled in a Navy Blue, Dark Charcoal, and Cyan corporate security theme.
- **Reproducible Python cryptography verification scripts** (AES-256-GCM, RSA-2048 OAEP/PSS, HMAC-SHA256, and bcrypt work-factor benchmarking) with real observed execution evidence.
- **Structured templates, command references, and evidence checklists** for Nmap, Wireshark, DVWA (SQL Injection, Reflected & Stored XSS, Authentication), and BOLA / IDOR testing.
- **Practical developer remediation guides** mapped to **OWASP Top 10:2025** and **CVSS 3.1**.

> **Evidence Integrity Policy:** Only verified test runs are marked `Verified`. Activities without an attached live lab target or packet capture in this workspace are strictly marked `Not Tested` or `Pending Validation` with screenshot placeholders — zero scan outputs or CVSS scores have been fabricated.

---

## Repository Structure

```text
Enterprise-VAPT-Capstone/
│
├── README.md
├── LICENSE
├── .gitignore
├── main.py
├── requirements.txt
│
├── gui/
│   ├── __init__.py
│   ├── app.py
│   ├── backend.py
│   ├── pdf_generator.py
│   └── theme.py
│
├── REPORT/
│   └── Enterprise_VAPT_Report.pdf
│
├── network-assessment/
│   ├── nmap/
│   │   ├── README.md
│   │   └── nmap_xml_summary.py
│   └── wireshark/
│       └── README.md
│
├── web-application-assessment/
│   ├── sqli/README.md
│   ├── xss/README.md
│   ├── authentication/README.md
│   └── access-control/README.md
│
├── cryptography-assessment/
│   ├── run_all_crypto_checks.py
│   ├── aes/
│   │   ├── README.md
│   │   └── aes_gcm_verify.py
│   ├── rsa/
│   │   ├── README.md
│   │   └── rsa_2048_verify.py
│   ├── hmac/
│   │   ├── README.md
│   │   └── hmac_sha256_verify.py
│   └── bcrypt/
│       ├── README.md
│       └── bcrypt_verify.py
│
├── evidence/
│   ├── README.md
│   └── crypto_verification_results.json
│
└── remediation/
    └── remediation-guide.md
```

---

## Assessment Status Summary

| Domain | Tool / Focus | Status | Notes |
|---|---|---|---|
| Cryptography Reference Suite | AES-256-GCM, RSA-2048, HMAC-SHA256, bcrypt | **Verified (Pass)** | Executed locally via Python; saved to `evidence/crypto_verification_results.json` |
| Network Port Scanning | Nmap | **Not Tested** | Helper parser & command guide ready; awaiting authorized target scan |
| Network Traffic Analysis | Wireshark | **Not Tested** | Display filter guide ready; awaiting `.pcap`/`.pcapng` capture |
| Web App: SQL Injection | DVWA / Web App | **Pending Validation** | Test cases documented; awaiting live DVWA instance |
| Web App: Reflected & Stored XSS | DVWA / Web App | **Pending Validation** | Test cases documented; awaiting live DVWA instance |
| Web App: Authentication | Login / Session / MFA | **Pending Validation** | Checklist ready; awaiting live target |
| Web App: Access Control | BOLA / IDOR | **Pending Validation** | Two-account test methodology documented |
| Target Crypto Configuration | Production TLS / KMS | **Pending Validation** | Awaiting target endpoint/config inspection |

---

## Quick Start (Running Scripts Locally)

### 1. Set Up Python Environment
```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Launch the Desktop GUI Application (Recommended)
```bash
python main.py
```
All cryptography checks, Nmap XML parsing, evidence validation, module checklists, JSON/CSV/PDF report exports, and live execution logs can be run directly from the CustomTkinter dashboard.

### 3. CLI Alternative (Optional)
```bash
python cryptography-assessment/run_all_crypto_checks.py
python network-assessment/nmap/nmap_xml_summary.py path/to/nmap_scan.xml
```

---

## Uploading to GitHub

```bash
cd Enterprise-VAPT-Capstone
git init
git add .
git commit -m "Initial commit: Enterprise VAPT Capstone Project"
git branch -M main
git remote add origin https://github.com/<your-username>/Enterprise-VAPT-Capstone.git
git push -u origin main
```

> **Reminder:** `.gitignore` blocks `*.key`, `*.pem`, `*.pcap`, `*.pcapng`, and `.env` files so sensitive captures or secrets are never accidentally pushed.
