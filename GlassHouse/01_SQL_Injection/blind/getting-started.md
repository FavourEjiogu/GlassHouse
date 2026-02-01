<!-- commit: docs(sqli): add getting started guide for blind sqli lab -->
# Getting Started: Blind SQL Injection

Welcome to the **Blind SQL Injection** lab. This lab will teach you how to extract data when you can't see the query results directly.

## Immediate Tasks

1.  **Spin up the environment**:
    ```bash
    docker-compose up -d
    ```
2.  **Verify access**:
    - Vulnerable App: `http://localhost:5011`
    - Fixed App: `http://localhost:5012`
3.  **Find the "Blink"**:
    - Try `?id=1` vs `?id=1 AND 1=1`.
    - Try `?id=1 AND 1=0`.
4.  **Extract the Secret**:
    - Read the [README.md](file:///home/mello/GlassHouse/GlassHouse/01_SQL_Injection/blind/README.md) for the full attack strategy.
5.  **Run automated tests**:
    ```bash
    pytest tests/test_exploit.py
    ```

## Files in this Lab

- `app.py`: The vulnerable application code.
- `app_fixed.py`: The secure, patched version.
- `README.md`: Deep-dive tutorial and mitigation notes.
- `tests/test_exploit.py`: Automated verification script.
