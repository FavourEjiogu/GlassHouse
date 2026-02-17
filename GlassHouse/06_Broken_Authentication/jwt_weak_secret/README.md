<!-- commit: docs(auth): add jwt weak secret lab documentation -->
# Broken Authentication & Session Management

## What it is
Vulnerabilities in authentication and session management allow attackers to compromise passwords, keys, or session tokens.

## Learning objectives
- Password storage (bcrypt)
- Session fixation, JWT pitfalls

## How to run the vulnerable app (Docker)
```bash
docker build -t broken-auth .
docker run -p 5010:5010 broken-auth
```

## PoC steps (manual + script)
Manual: Login as admin without password because of logic flaw or weak JWT secret.

## How it’s fixed (code diff + explanation)
Use strong hashing (bcrypt/argon2), implement MFA, and use secure session libraries.

## Detection & tools
Test password policies, check cookie flags (Secure, HttpOnly).

## References / further reading
[OWASP Broken Auth](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)
