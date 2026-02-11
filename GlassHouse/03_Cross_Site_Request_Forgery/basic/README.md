<!-- commit: docs(csrf): add basic csrf lab documentation -->
# Cross-Site Request Forgery (CSRF) - Basic

## What it is
CSRF forces an end user to execute unwanted actions on a web application in which they're currently authenticated.

## Learning objectives
- Anti-CSRF tokens
- SameSite cookies

## How to run the vulnerable app (Docker)
```bash
docker build -t csrf-demo .
docker run -p 5007:5007 csrf-demo
```

## PoC steps (manual + script)
Manual: Create a malicious HTML page with an auto-submitting form targeting the vulnerable endpoint.

## How it’s fixed (code diff + explanation)
```diff
+ # Include CSRF token in forms
+ <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
```
Explanation: Use anti-CSRF tokens and configure `SameSite` attribute on cookies.

## Detection & tools
Check for absence of CSRF tokens in state-changing requests.

## References / further reading
[OWASP CSRF](https://owasp.org/www-community/attacks/csrf)
