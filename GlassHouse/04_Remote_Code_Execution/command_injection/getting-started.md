<!-- commit: docs(rce): add getting started guide for command injection lab -->
# Getting Started: Command Injection

This guide outlines setup instructions, objectives, and remediation for the **Command Injection** lab.

---

## Objectives
- Identify unvalidated user input concatenation into shell execution routines (`os.popen`).
- Exploit command chaining operators (`&&`, `;`, `|`) to execute arbitrary shell commands.
- Implement defense using safe argument arrays via Python's `subprocess.run` with `shell=False`.

---

## Setup
1. **Environment Variables**: None required.
2. **Run Locally or Container**:
   ```bash
   docker build -t rce-lab .
   docker run -p 5008:5008 rce-lab
   ```
   - Target URL: `http://localhost:5008`

---

## Immediate Tasks
1. Visit `http://localhost:5008/?ip=127.0.0.1`.
2. Append a command: `/?ip=127.0.0.1; whoami`.
3. Verify arbitrary command execution in the response output.
