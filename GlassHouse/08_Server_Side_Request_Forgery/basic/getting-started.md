<!-- commit: docs(ssrf): add getting started guide for basic ssrf lab -->
# Getting Started: Server-Side Request Forgery (SSRF)

This guide outlines setup instructions, exploitation objectives, and network validation defenses for the **Basic SSRF** lab.

---

## Objectives
- Understand how backend HTTP clients can be induced to query arbitrary internal services.
- Leverage the fetch endpoint to query local network loopback addresses (`127.0.0.1`, `localhost`) and cloud metadata endpoints (`169.254.169.254`).
- Implement IP allowlisting and network segmentation to prevent internal pivoting.

---

## Setup
1. **Environment Variables**: None required.
2. **Run Locally or Container**:
   ```bash
   docker build -t ssrf-lab .
   docker run -p 5012:5012 ssrf-lab
   ```
   - Target URL: `http://localhost:5012`

---

## Immediate Tasks
1. Verify normal fetch behavior: `http://localhost:5012/?url=http://example.com`.
2. Attempt internal loopback query: `http://localhost:5012/?url=http://127.0.0.1:5012`.
3. Review mitigation strategies using URL parsing and strict IP subnet validation.
