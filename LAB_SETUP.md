<!-- commit: docs(setup): add local docker and environment setup guide -->
# Lab Setup Guide

To ensure a safe and reproducible experience, follow these instructions to set up your laboratory environment.

## 1. Prerequisites
Ensure you have the following installed on your host machine:
- **Docker Desktop** or **Docker Engine** (Linux)
- **Docker Compose**
- **Python 3.10+** (For automated testing)
- **Vagrant** (Optional, for advanced OS-level labs)

## 2. Docker Setup (Recommended)
Most GlassHouse labs are containerized for isolation.

### Network Isolation
Each lab uses a dedicated Docker network. To further isolate the labs from your host network, we recommend using the `internal: true` flag in your `docker-compose.yml` (already provided in standardized labs).

### Running a Lab
1. Navigate to a lab directory: `cd GlassHouse/01_SQL_Injection/inband`
2. Start the lab: `docker-compose up -d`
3. Access the lab via `http://localhost:5001` (or the specified port in the lab's README).

## 3. High-Security Isolation (Advanced)
If you are performing advanced exploitation or testing potential malware-like scenarios, use a dedicated Virtual Machine.

### Using Vagrant
1. Install Vagrant and a provider (e.g., VirtualBox).
2. Use the provided `Vagrantfile` in the module directory (if available).
3. Run `vagrant up` to provision a clean, isolated Linux VM.

### Isolated VLANs
For physical lab setups, we recommend placing your laboratory machine in a dedicated VLAN with strict firewall rules:
- **Drop All Incoming** from the internet.
- **Drop All Outgoing** to your main production network.
- **Allow Only Necessary** traffic between the lab machine and your testing workstation.

## 4. Verification
After starting a lab, run the provided automated test to ensure the environment is correctly configured:
```bash
cd tests/
pip install -r requirements.txt
pytest test_exploit.py
```

## 5. Cleaning Up
Always stop and remove the containers when you are finished to free up resources:
```bash
docker-compose down
```

---

> [!CAUTION]
> Never run these labs on a production server or any machine exposed directly to the internet via port forwarding.
