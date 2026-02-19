<!-- commit: docs(crypto): add getting started guide for plaintext storage lab -->
# Getting Started: Sensitive Data Exposure (Plaintext Storage)

This guide outlines setup instructions, security risks, and encryption remediations for the **Plaintext Storage** lab.

---

## Objectives
- Identify unencrypted storage of high-value sensitive data (Credit Card Primary Account Numbers).
- Understand exposure risks in transit (plaintext HTTP) and at rest (unencrypted database tables).
- Implement authenticated encryption at rest (AES-256-GCM / Fernet) and transport layer security (HTTPS/TLS).

---

## Setup
1. **Environment Variables**: None required.
2. **Run Locally or Container**:
   ```bash
   docker build -t data-exposure-lab .
   docker run -p 5011:5011 data-exposure-lab
   ```
   - Target URL: `http://localhost:5011`

---

## Immediate Tasks
1. Query the database dump endpoint: `http://localhost:5011/dump`.
2. Inspect the JSON payload to confirm raw credit card number leakage.
3. Review cryptographic remediation patterns using Python's `cryptography` library.
