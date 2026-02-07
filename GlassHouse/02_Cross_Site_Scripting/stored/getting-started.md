<!-- commit: docs(xss): add getting started guide for stored xss lab -->
# Getting Started: Stored Cross-Site Scripting (XSS)

This guide outlines setup instructions, persistent attack verification, and defense implementation for the **Stored XSS** lab.

---

## Objectives
- Understand how unvalidated inputs persist in a database and execute in secondary user sessions.
- Submit a stored script payload through the comment submission endpoint.
- Remediate the persistence vulnerability by sanitizing inputs on rendering or ingestion.

---

## Setup
1. **Environment Variables**: None required.
2. **Start Containers**:
   ```bash
   docker compose up -d
   ```
   - Vulnerable app: `http://localhost:5013`
   - Remediated app: `http://localhost:5014`

---

## Immediate Tasks
1. Access the comments feed: `http://localhost:5013/`.
2. Post a comment containing a script payload via POST `/comment`.
3. Run the automated verification test:
   ```bash
   cd tests/
   pip install -r requirements.txt
   pytest test_exploit.py
   ```

---

## Code Review
Inspect `app.py` for raw string rendering:
```python
comments_html = "".join([f"<li>{c[0]}</li>" for c in comments])
```
Inspect `app_fixed.py` for the remediation:
```python
comments_html = "".join([f"<li>{html.escape(c[0])}</li>" for c in comments])
```
