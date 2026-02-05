<!-- commit: docs(xss): add getting started guide for reflected xss lab -->
# Getting Started: Reflected Cross-Site Scripting (XSS)

This guide outlines setup instructions, exploitation objectives, and defense implementation for the **Reflected XSS** lab.

---

## Objectives
- Understand how unsanitized query parameters reflect directly into HTTP responses.
- Construct an XSS payload executing JavaScript in the context of the user session.
- Remediate the vulnerability using HTML entity encoding with `html.escape`.

---

## Setup
1. **Environment Variables**: None required.
2. **Start Containers**:
   ```bash
   docker compose up -d
   ```
   - Vulnerable app: `http://localhost:5011`
   - Remediated app: `http://localhost:5012`

---

## Immediate Tasks
1. Visit the search endpoint: `http://localhost:5011/?q=security`.
2. Inject a test script payload: `/?q=<script>alert('XSS')</script>`.
3. Execute the automated verification test:
   ```bash
   cd tests/
   pip install -r requirements.txt
   pytest test_exploit.py
   ```

---

## Code Review
Inspect `app.py` line 9 for the direct reflection flaw:
```python
return f"<h1>Search results for: {query}</h1>"
```
Inspect `app_fixed.py` for the remediation:
```python
safe_query = html.escape(query)
return f"<h1>Search results for: {safe_query}</h1>"
```
