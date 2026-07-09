# SentinelWall: Server Resource Monitor & Firewall Controller

SentinelWall is an interactive, lightweight terminal utility built for server administrators to simultaneously keep an eye on hardware consumption metrics and execute live firewall rules to mitigate infrastructure network attacks.

## ✨ Core Features
- **Real-Time Performance Dashboard:** Renders visual CPU, RAM, Disk utilization, and total network bandwidth usage directly in the terminal interface.
- **Active Connection Auditing:** Identifies live inbound network handshakes (`ESTABLISHED` states) to track unauthorized traffic footprints.
- **Easy Firewall Rules Orchestration:** Simplifies native Linux `iptables` rulesets. You can completely drop malicious incoming source traffic or revoke blocks directly through a numeric user interface.

## 🛠️ Architecture & Requirements
- **Language:** Python 3.x
- **OS Dependency:** Linux environment natively leveraging `iptables` kernel firewall.
- **Python Libraries Used:** `psutil` (hardware polling abstraction).

### Installation
```bash
# Clone the architecture
git clone [https://github.com/YOUR_USERNAME/SentinelWall.git](https://github.com/YOUR_USERNAME/SentinelWall.git)
cd SentinelWall

# Install runtime dependencies
pip3 install -r requirements.txt
