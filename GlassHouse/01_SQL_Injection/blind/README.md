<!-- commit: docs(sqli): add blind boolean sqli notes and defense tips -->
# Blind SQL Injection

## What it is
Blind SQLi occurs when the application is vulnerable to SQL injection, but its HTTP responses do not contain the results of the relevant SQL query or the details of any database errors.

## Learning objectives
- Understand boolean-based blind SQLi
- Learn parameterized queries

## How to run the vulnerable app (Docker)
```bash
docker build -t sqli-blind .
docker run -p 5002:5002 sqli-blind
```

## PoC steps (manual + script)
Manual: `/?id=1 AND 1=1` (True) vs `/?id=1 AND 1=0` (False)
Script: Use binary search script to extract data bit by bit.

## How it’s fixed (code diff + explanation)
```diff
- query = f"SELECT * FROM users WHERE id = '{id}'"
+ query = "SELECT * FROM users WHERE id = ?"
+ cursor.execute(query, (id,))
```
Explanation: Use prepared statements.

## Detection & tools
Use sqlmap with `--technique=B`.

## References / further reading
[OWASP Blind SQLi](https://owasp.org/www-community/attacks/Blind_SQL_Injection)
