<!-- commit: docs(xss): add reflected xss lab documentation -->
# Reflected XSS

## What it is
Reflected XSS occurs when an application receives data in an HTTP request and includes that data within the immediate response in an unsafe way.

## Learning objectives
- Contexts (HTML, JS, attributes)
- Escaping & CSP

## How to run the vulnerable app (Docker)
```bash
docker build -t xss-reflected .
docker run -p 5004:5004 xss-reflected
```

## PoC steps (manual + script)
Manual: `/?name=<script>alert(1)</script>`

## How it’s fixed (code diff + explanation)
```diff
- return f"Hello {request.args.get('name')}"
+ from markupsafe import escape
+ return f"Hello {escape(request.args.get('name'))}"
```
Explanation: Output encoding prevents scripts from executing.

## Detection & tools
Use tools like XSStrike.

## References / further reading
[OWASP XSS](https://owasp.org/www-community/attacks/xss/)
