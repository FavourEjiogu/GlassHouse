<!-- commit: docs(idor): add idor lab documentation -->
# Insecure Direct Object Reference (IDOR)

## What it is
IDOR occurs when an application provides direct access to objects based on user-supplied input without authorization checks.

## Learning objectives
- Broken access control
- Authorization checks

## How to run the vulnerable app (Docker)
```bash
docker build -t idor-demo .
docker run -p 5009:5009 idor-demo
```

## PoC steps (manual + script)
Manual: Change `/api/user/1` to `/api/user/2` to view another user's data.

## How it’s fixed (code diff + explanation)
```diff
+ if current_user.id != requested_user_id and not current_user.is_admin:
+     return "Unauthorized", 403
```
Explanation: Implement proper access control checks before returning data.

## Detection & tools
Automated tools like Autorize (Burp Suite extension).

## References / further reading
[OWASP IDOR](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/05-Authorization_Testing/04-Testing_for_Insecure_Direct_Object_References)
