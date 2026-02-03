<!-- commit: docs(sqli): add getting started guide for time-based sqli lab -->
# Getting Started: Time-based SQL Injection

This guide outlines setup instructions, objectives, and execution steps for the **Time-based Blind SQL Injection** lab.

---

## Objectives
- Detect time delay inference vulnerabilities using SQLite `randomblob` delay techniques.
- Reconstruct hidden table data by evaluating character responses based on latency.
- Remediate the SQL injection flaw using parameterized queries.

---

## Setup
1. **Environment Variables**: None required.
2. **Start Containers**:
   ```bash
   docker compose up -d
   ```
   - Vulnerable app: `http://localhost:5005`
   - Remediated app: `http://localhost:5006`

---

## Immediate Tasks
1. Access the test endpoint: `http://localhost:5005/?id=1`.
2. Test a basic payload: `/?id=1 AND 1=1`.
3. Run the automated timing verification test:
   ```bash
   cd tests/
   pip install -r requirements.txt
   pytest test_exploit.py
   ```

---

## Code Review
Inspect `app.py` to observe the string formatting vulnerability:
```python
query = f"SELECT username FROM users WHERE id = {user_id}"
```
Review `app_fixed.py` to see the parameterized query defense:
```python
c.execute("SELECT username FROM users WHERE id = ?", (user_id,))
```
