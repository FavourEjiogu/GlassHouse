<!-- commit: docs(config): add debug mode lab documentation -->
# Security Misconfiguration & Cloud/Container Basics

## What it is
Insecure default settings, incomplete configurations, open cloud storage, misconfigured HTTP headers, and verbose error messages containing sensitive information.

## Learning objectives
- Default creds, open ports
- Docker container privilege issues

## How to run the vulnerable app (Docker)
```bash
docker build -t misconfig-demo .
docker run -p 5014:5014 misconfig-demo
```

## PoC steps (manual + script)
Manual: Access an exposed admin panel or trigger an error to read stack trace with secrets.

## How it’s fixed (code diff + explanation)
Harden configurations, remove default credentials, apply principle of least privilege.

## Detection & tools
Use scanners like Nmap, Checkov, or Trivy.

## References / further reading
[OWASP Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)
