<!-- commit: docs(sqli): add overview and mitigation guide for inband sqli -->
# In-band SQL Injection

## What it is
In-band SQLi occurs when an attacker uses the same communication channel to both launch the attack and gather results.

## Learning objectives
- Understand in-band SQLi payloads
- Learn parameterized queries

## How to run the vulnerable app (Docker)
```bash
docker build -t sqli-inband .
docker run -p 5001:5001 sqli-inband
```

## PoC steps (manual + script)
Manual: `/?id=1' UNION SELECT 1, sqlite_version()--`
Script: Use `requests` to automate payload delivery.

## How it’s fixed (code diff + explanation)
```diff
- query = f"SELECT * FROM users WHERE id = '{id}'"
+ query = "SELECT * FROM users WHERE id = ?"
+ cursor.execute(query, (id,))
```
Explanation: Use parameterized queries to treat input as data, not executable code.

## Detection & tools
Use sqlmap: `sqlmap -u http://localhost:5001/?id=1 --dbs`

## References / further reading
[OWASP SQLi](https://owasp.org/www-community/attacks/SQL_Injection)
