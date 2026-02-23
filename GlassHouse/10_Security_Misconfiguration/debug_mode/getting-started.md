<!-- commit: docs(config): add getting started guide for debug mode lab -->
# Getting Started: Security Misconfiguration (Flask Debug Mode)

This guide outlines setup instructions, information leakage evaluation, and hardening steps for the **Debug Mode Misconfiguration** lab.

---

## Objectives
- Identify an exposed interactive debugger (Werkzeug) in a deployed web service.
- Understand how stack traces and debug consoles expose internal source code, stack frames, and environment variables (`AWS_SECRET_KEY`).
- Implement secure production configurations by disabling debug flags and enforcing generic error handlers.

---

## Setup
1. **Environment Variables**: None required.
2. **Run Locally or Container**:
   ```bash
   docker build -t misconfig-lab .
   docker run -p 5014:5014 misconfig-lab
   ```
   - Target URL: `http://localhost:5014`

---

## Immediate Tasks
1. Access the base URL: `http://localhost:5014/`.
2. Trigger an unhandled exception: `http://localhost:5014/error`.
3. Inspect the resulting Werkzeug interactive debugger and evaluate the exposed environment state.
