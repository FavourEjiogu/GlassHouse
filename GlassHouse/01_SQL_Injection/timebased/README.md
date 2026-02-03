<!-- commit: docs(sqli): add time-based sqli documentation -->
# Time-based SQL Injection

## What it is
Time-based SQLi relies on the database pausing for a specified amount of time (e.g., using sleep()) to infer whether a condition is true or false.

## Learning objectives
- Understand time-based blind SQLi
- Learn parameterized queries

## How to run the vulnerable app (Docker)
```bash
docker build -t sqli-timebased .
docker run -p 5003:5003 sqli-timebased
```

## PoC steps (manual + script)
Manual: `/?id=1 AND (SELECT randomblob(1000000000))` (SQLite sleep hack)
Script: Measure response time to extract data.

## How it’s fixed (code diff + explanation)
```diff
- query = f"SELECT * FROM users WHERE id = '{id}'"
+ query = "SELECT * FROM users WHERE id = ?"
+ cursor.execute(query, (id,))
```
Explanation: Use prepared statements.

## Detection & tools
Use sqlmap with `--technique=T`.

## References / further reading
[OWASP Blind SQLi](https://owasp.org/www-community/attacks/Blind_SQL_Injection)
