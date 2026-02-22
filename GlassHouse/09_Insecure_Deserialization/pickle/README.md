<!-- commit: docs(deserialization): add pickle deserialization lab documentation -->
# Insecure Deserialization

## What it is
Insecure deserialization often leads to remote code execution when untrusted data is used to abuse the logic of an application.

## Learning objectives
- Unsafe formats (pickle, PHP serialize)
- RCE via deserialization

## How to run the vulnerable app (Docker)
```bash
docker build -t deserialization-demo .
docker run -p 5013:5013 deserialization-demo
```

## PoC steps (manual + script)
Manual: Send a malicious serialized payload (e.g., Python pickle) that executes commands on unpickling.

## How it’s fixed (code diff + explanation)
```diff
- import pickle
- data = pickle.loads(user_input)
+ import json
+ data = json.loads(user_input)
```
Explanation: Use safe data formats like JSON instead of unsafe serialization formats.

## Detection & tools
Look for magic bytes of serialized formats in traffic (e.g., `80 04 95` for pickle).

## References / further reading
[OWASP Insecure Deserialization](https://owasp.org/www-community/vulnerabilities/Deserialization_of_untrusted_data)
