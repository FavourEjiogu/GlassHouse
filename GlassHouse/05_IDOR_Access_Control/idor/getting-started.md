<!-- commit: docs(idor): add getting started guide for idor lab -->
# Getting Started: Insecure Direct Object References (IDOR)

This guide outlines setup instructions, objectives, and remediation steps for the **IDOR Access Control** lab.

---

## Objectives
- Identify missing authorization checks on object identifier lookups (`/api/user/:id`).
- Access unauthorized records belonging to another tenant/user by modifying URL parameters.
- Remediate the flaw by implementing session-based identity verification before returning object state.

---

## Setup
1. **Environment Variables**: None required.
2. **Run Locally or Container**:
   ```bash
   docker build -t idor-lab .
   docker run -p 5009:5009 idor-lab
   ```
   - Target URL: `http://localhost:5009`

---

## Immediate Tasks
1. Access `http://localhost:5009/api/user/1` (Alice's record).
2. Modify the identifier to `http://localhost:5009/api/user/2` (Bob's record).
3. Observe that Bob's confidential secret is exposed without authorization.
