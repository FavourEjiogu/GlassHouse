<!-- commit: docs(auth): add getting started guide for jwt weak secret lab -->
# Getting Started: Broken Authentication (JWT Weak Secret)

This guide outlines setup instructions, token forgery objectives, and remediation steps for the **JWT Weak Secret** lab.

---

## Objectives
- Analyze a JSON Web Token (JWT) signed with HMAC-SHA256.
- Crack the weak signing secret (`SECRET_KEY = '12345'`) using wordlist attacks or brute-force tools (such as `jwt_tool` or `hashcat`).
- Forge a forged admin token (`{ "user": "guest", "role": "admin" }`) and access `/admin`.
- Implement high-entropy secret management and cryptographic key rotation.

---

## Setup
1. **Environment Variables**: None required.
2. **Run Locally or Container**:
   ```bash
   docker build -t jwt-lab .
   docker run -p 5010:5010 jwt-lab
   ```
   - Target URL: `http://localhost:5010`

---

## Immediate Tasks
1. Visit `http://localhost:5010/login` to receive a guest JWT token.
2. Decode the header and payload on `jwt.io`.
3. Re-sign the payload with role `admin` using the cracked secret `12345`.
4. Submit the forged token to `http://localhost:5010/admin?token=<FORGED_TOKEN>`.
