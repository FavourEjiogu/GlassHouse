<!-- commit: docs(ssrf): add ssrf lab documentation -->
# Server-Side Request Forgery (SSRF)

## What it is
SSRF allows an attacker to induce the server-side application to make HTTP requests to an arbitrary domain of the attacker's choosing.

## Learning objectives
- Internal network access
- S3 metadata abuse

## How to run the vulnerable app (Docker)
```bash
docker build -t ssrf-demo .
docker run -p 5012:5012 ssrf-demo
```

## PoC steps (manual + script)
Manual: `/?url=http://169.254.169.254/latest/meta-data/` to read AWS metadata.

## How it’s fixed (code diff + explanation)
Validate URLs against an allowlist, disable following redirects, and block internal IP ranges.

## Detection & tools
Use tools like SSRFmap or Burp Collaborator.

## References / further reading
[OWASP SSRF](https://owasp.org/www-community/attacks/Server_Side_Request_Forgery)
