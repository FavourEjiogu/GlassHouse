<!-- commit: docs(sqli): add getting started guide for inband sqli lab -->
# Getting Started: In-band SQL Injection

Welcome to the **In-band SQL Injection** lab. This guide will help you set up your local environment and begin the module.

## Objectives
- Exploit a vulnerable query using `UNION SELECT`.
- Extract sensitive data (`secret`) from the `users` table.
- Implement a fix using parameterized queries.

## Setup
1.  **Environment Variables**: No extra environment variables are required for this lab.
2.  **Start the Containers**:
    ```bash
    docker-compose up -d
    ```
    - Vulnerable app: `http://localhost:5001`
    - Fixed app: `http://localhost:5002`

## Immediate Tasks
1.  Verify the app is running by visiting `http://localhost:5001/?id=1`.
2.  Try a basic truth payload: `/?id=1 OR 1=1`.
3.  Execute the automated test to see it "prove" the vulnerability:
    ```bash
    cd tests/
    pip install -r requirements.txt
    pytest test_exploit.py
    ```

## Code Review
Check `app.py` line 22 to see the exact point of failure:
```python
query = f"SELECT username FROM users WHERE id = {user_id}"
```

---

**Next Step**: Read the [README.md](file:///home/mello/GlassHouse/GlassHouse/01_SQL_Injection/inband/README.md) for deeper technical context.
