<!-- commit: docs(rce): add command injection lab documentation -->
# Remote Code Execution / Command Injection (RCE)

## What it is
RCE allows an attacker to execute arbitrary commands or code on the host operating system.

## Learning objectives
- Unsafe eval/exec
- Command injections

## How to run the vulnerable app (Docker)
```bash
docker build -t rce-demo .
docker run -p 5008:5008 rce-demo
```

## PoC steps (manual + script)
Manual: `/?ip=127.0.0.1; cat /etc/passwd`

## How it’s fixed (code diff + explanation)
```diff
- os.system(f"ping -c 1 {ip}")
+ subprocess.run(["ping", "-c", "1", ip])
```
Explanation: Avoid shell=True and pass arguments as a list.

## Detection & tools
Static analysis for `os.system` or `eval` with user input.

## References / further reading
[OWASP Command Injection](https://owasp.org/www-community/attacks/Command_Injection)
