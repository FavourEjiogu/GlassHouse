<!-- commit: docs(csrf): add getting started guide for csrf lab -->
# Lab: Cross-Site Request Forgery (The One-Click Hijack)

This lab demonstrates how an attacker can leverage a victim's active browser session to perform unauthorized state-changing actions on a target application.

## Lab Readiness

- **Estimated Time**: 20 minutes
- **Difficulty**: Intermediate
- **Day**: 8 (Jan 22, 2026)

## Setup Instructions

1.  **Navigate to directory**:
    ```bash
    cd GlassHouse/03_Cross_Site_Request_Forgery/basic
    ```

2.  **Start the environment**:
    ```bash
    docker-compose up -d
    ```

3.  **Active Hostnames**:
    - Vulnerable App: `http://localhost:5007`
    - Secure App: `http://localhost:5008`

## Immediate Tasks

1.  **Exploit Identification**:
    Verify that the POST request to `http://localhost:5007/update-email` lacks an anti-CSRF token in the body.
2.  **Manual Verification**:
    Observe the `app.js` logic to see how it trusts session cookies for email updates.
3.  **Cross-Platform Study**:
    Review the platform-specific documentation (`substack.md`, `reddit.md`) for technical deep-dives into CSRF remediation.

## Legal Reminder
Refer to [LEGAL.md](../../../LEGAL.md) for jurisdictional impact under Nigeria's Cybercrimes Act 2015.
