# Session Tracker

A lightweight system for tracking and controlling user sessions across multiple Linux PCs (clients) from a single Windows server.

## 📦 Components
- **Server (Windows)** — Displays connected clients and session times via a simple web dashboard.
- **Client (Linux Mint)** — Reports session data and listens for start/stop commands.

---

## 🚀 Installation

### 1️⃣ On the Server (Windows 8.1)
1. Install Python 3.
2. Open Command Prompt in the `server/` folder.
3. Run:
   ```bash
   pip install -r requirements.txt
   python dashboard.py
   ```
4. Open your browser and go to:
   ```
   http://192.168.1.25:8080
   ```

### 2️⃣ On Each Client (Linux Mint)
1. Copy the `client/` folder to the client PC.
2. Edit `session_client.py` and update this line with your server IP:
   ```python
   SERVER = "http://192.168.1.25:8080"
   ```
3. Run setup:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```
4. The client will auto-start and register itself every 10 seconds.

---

## 💡 Usage
- Dashboard shows each client’s hostname, IP, session status, duration, and online indicator.
- From the dashboard, click ▶ **Start** or ⏹ **Stop** to control sessions remotely.

---

## 🧰 Logs
Each client logs session events to `/var/log/session_usage.log`.

---

## ⚙️ Uninstall
To remove the service from a client:
```bash
sudo systemctl stop session_client
sudo systemctl disable session_client
sudo rm /etc/systemd/system/session_client.service
```

---

Made with ❤️ for simple local network management.
