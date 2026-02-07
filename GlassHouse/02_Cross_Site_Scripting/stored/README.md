<!-- commit: docs(xss): add stored xss lab documentation -->
# Stored XSS

## What it is
Stored XSS occurs when an application gathers input from a user and stores it in a database without sanitization, rendering it later to other users.

## Learning objectives
- Understand persistent XSS
- Sanitization vs Escaping

## How to run the vulnerable app (Docker)
```bash
docker build -t xss-stored .
docker run -p 5005:5005 xss-stored
```

## PoC steps (manual + script)
Manual: Submit `<script>alert(1)</script>` into a comment field.

## How it’s fixed (code diff + explanation)
Sanitize input on save or encode output on render.

## Detection & tools
Manual testing with common XSS polyglots.

## References / further reading
[OWASP XSS](https://owasp.org/www-community/attacks/xss/)
