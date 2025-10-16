from flask import Flask, request, jsonify, redirect
import time, requests

app = Flask(__name__)

clients = {}

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    hostname = data.get("hostname")
    clients[hostname] = {
        "ip": request.remote_addr,
        "status": data.get("status"),
        "duration": data.get("duration"),
        "last_seen": int(time.time())
    }
    return jsonify({"ok": True})

@app.route("/action/<hostname>/<cmd>")
def action(hostname, cmd):
    info = clients.get(hostname)
    if not info:
        return "Client not found", 404
    try:
        requests.post(f"http://{info['ip']}:5000/{cmd}", timeout=3)
    except:
        pass
    return redirect("/")

@app.route("/")
def dashboard():
    now = int(time.time())
    rows = ""
    for host, info in clients.items():
        age = now - info["last_seen"]
        online = "🟢" if age < 30 else "🔴"
        rows += f"""
        <tr>
          <td>{host}</td>
          <td>{info['ip']}</td>
          <td>{info['status']}</td>
          <td>{info.get('duration','-')}</td>
          <td>{online}</td>
          <td>
            <a href='/action/{host}/start'>▶ Start</a> |
            <a href='/action/{host}/stop'>⏹ Stop</a>
          </td>
        </tr>"""
    html = f"""
    <html><head><title>Session Dashboard</title>
    <style>
      body{{font-family:sans-serif;margin:40px;}}
      table{{border-collapse:collapse;width:100%;}}
      th,td{{border:1px solid #ccc;padding:8px;text-align:center;}}
      th{{background:#eee;}}
      a{{text-decoration:none;color:blue;}}
    </style></head>
    <body>
    <h2>Session Tracker Dashboard</h2>
    <table>
      <tr><th>Hostname</th><th>IP</th><th>Status</th><th>Duration (min)</th><th>Online</th><th>Control</th></tr>
      {rows}
    </table>
    <p>Auto-refresh every 10s</p>
    <script>setTimeout(()=>location.reload(),10000)</script>
    </body></html>
    """
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
