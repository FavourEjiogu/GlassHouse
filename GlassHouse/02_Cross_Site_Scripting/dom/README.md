<!-- commit: docs(xss): add dom xss lab documentation -->
# DOM-based XSS

## What it is
DOM XSS occurs when the vulnerability is in the client-side code rather than the server-side code.

## Learning objectives
- Sources and sinks in JS
- Safe DOM manipulation

## How to run the vulnerable app (Docker)
```bash
docker build -t xss-dom .
docker run -p 5006:5006 xss-dom
```

## PoC steps (manual + script)
Manual: `/#<img src=x onerror=alert(1)>`

## How it’s fixed (code diff + explanation)
```diff
- document.getElementById('output').innerHTML = hash;
+ document.getElementById('output').textContent = hash;
```
Explanation: Avoid using dangerous sinks like `innerHTML`.

## Detection & tools
Code review of client-side JS.

## References / further reading
[OWASP DOM XSS](https://owasp.org/www-community/attacks/DOM_Based_XSS)
