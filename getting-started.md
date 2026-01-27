<!-- commit: docs(setup): initialize root getting-started setup guide -->
# Getting Started with GlassHouse

GlassHouse is a standardized, containerized laboratory suite for learning and demonstrating web application security vulnerabilities, exploitation methodologies, and defensive remediations.

---

## 1. Environment & Prerequisites

Ensure the following tools are installed on your workstation:
- **Docker Engine & Docker Compose**: Version 20.10+ and Compose v2+.
- **Python 3.10+**: For running local verification tests (`pytest`, `requests`).
- **Node.js 18+ (Optional)**: For inspecting Express/Node-based labs (`03_CSRF`, `05_IDOR`, `06_Auth`).
- **Git**: For version control and tracking your solutions.

---

## 2. Port Allocation Reference

The modules use the following local ports. **Note**: Some modules share the same ports, so ensure you tear down (`docker compose down -v`) the previous lab before starting a new one to avoid `Address already in use` errors.

| Vulnerability Lab | Vulnerable Service Port | Fixed / Remediated Port | Description |
| :--- | :--- | :--- | :--- |
| **01. SQLi (In-band)** | `http://localhost:5001` | `http://localhost:5002` | Classic UNION SQL Injection |
| **01. SQLi (Blind)** | `http://localhost:5011` | `http://localhost:5012` | Boolean Inference SQL Injection |
| **01. SQLi (Time-based)** | `http://localhost:5021` | `http://localhost:5022` | Side-channel Timing SQL Injection |
| **02. XSS (Reflected)** | `http://localhost:5031` | `http://localhost:5032` | Immediate Script Reflection |
| **02. XSS (Stored)** | `http://localhost:5041` | `http://localhost:5042` | Persistent Script Execution |
| **02. XSS (DOM)** | `http://localhost:5051` | `http://localhost:5052` | Client-side Sink Execution |
| **03. CSRF (Basic)** | `http://localhost:5007` | `http://localhost:5008` | Cross-Site State Manipulation |
| **04. RCE** | `http://localhost:5008` | N/A (Sandboxed) | Command Injection |
| **05. IDOR** | `http://localhost:5009` | N/A | Insecure Direct Object References |
| **06. Broken Auth** | `http://localhost:5010` | N/A | Weak JWT Signing Secret |
| **07. Sensitive Exposure** | `http://localhost:5011` | N/A | Plaintext Credential Exposure |
| **08. SSRF** | `http://localhost:5012` | N/A | Internal Service Interaction |
| **09. Deserialization** | `http://localhost:5013` | N/A | Python Pickle Deserialization |
| **10. Misconfiguration** | `http://localhost:5014` | N/A | Exposed Debug / Console Interface |

---

## 3. Quick Start: Launching a Lab

1. Navigate to the target module directory:
   ```bash
   cd GlassHouse/01_SQL_Injection/inband
   ```

2. Spin up the isolated container environment:
   ```bash
   docker compose up -d --build
   ```

3. Validate the container status:
   ```bash
   docker compose ps
   ```

4. Verify vulnerability behavior using the test harness:
   ```bash
   pytest tests/test_exploit.py
   ```

5. Tear down containers when finished:
   ```bash
   docker compose down -v
   ```

---

## 4. Safety & Legal Compliance

All labs must be executed locally within private Docker networks. Never expose these ports to public networks or production infrastructure. Review [LEGAL.md](file:///home/mello/GlassHouse/LEGAL.md) before conducting security testing.
