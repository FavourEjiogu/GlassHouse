<!-- commit: docs(xss): add getting started guide for dom xss lab -->
# Lab: DOM-based XSS (The Hash Trap)

This lab demonstrates how client-side JavaScript can introduce vulnerabilities by unsafely handling data from the URL fragment (the `#` portion).

## Lab Readiness

- **Estimated Time**: 20 minutes
- **Difficulty**: Intermediate
- **Day**: 7 (Jan 21, 2026)

## Setup Instructions

1.  **Navigate to directory**:
    ```bash
    cd GlassHouse/02_Cross_Site_Scripting/dom
    ```

2.  **Start the environment**:
    ```bash
    docker-compose up -d
    ```

3.  **Active Hostnames**:
    - Vulnerable App: `http://localhost:5051`
    - Secure App: `http://localhost:5052`

## Immediate Tasks

1.  **Exploit Verification**:
    Visit `http://localhost:5051/#<img src=x onerror=alert('DOM_XSS')>` and verify the alert execution.
2.  **Code Review**:
    Inspect `app.py` to identify the `innerHTML` sink.
3.  **Automated Proof**:
    Run `pytest tests/test_exploit.py` to verify the security state of both containers.

## Legal Reminder
Refer to [LEGAL.md](../../../LEGAL.md) for jurisdictional impact under Nigeria's Cybercrimes Act 2015.
