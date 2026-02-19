<!-- commit: docs(crypto): add plaintext storage lab documentation -->
# Sensitive Data Exposure / Cryptography Basics

## What it is
Failure to properly protect sensitive data, such as passwords, credit card numbers, or personal info.

## Learning objectives
- Proper use of TLS
- Encrypting data at rest

## How to run the vulnerable app (Docker)
```bash
docker build -t crypto-demo .
docker run -p 5011:5011 crypto-demo
```

## PoC steps (manual + script)
Manual: Intercept unencrypted HTTP traffic or read cleartext data from the DB.

## How it’s fixed (code diff + explanation)
Enforce HTTPS, use strong encryption for data at rest.

## Detection & tools
Network sniffing (Wireshark), DB inspection.

## References / further reading
[OWASP Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)
