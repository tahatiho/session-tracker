from flask import Flask, jsonify, request
import os, time, threading, requests, socket

app = Flask(__name__)
LOGFILE = "/var/log/session_usage.log"
STATEFILE = "/tmp/session_timer_state"
SERVER = "http://192.168.1.25:8080"

hostname = socket.gethostname()

def log_event(txt):
    with open(LOGFILE, "a") as f:
        f.write(txt + "\n")

@app.route("/start", methods=["POST"])
def start():
    if os.path.exists(STATEFILE):
        return jsonify({"msg": "Session already running"}), 400
    with open(STATEFILE, "w") as f:
        f.write(str(int(time.time())))
    log_event(f"Session started at {time.ctime()}")
    return jsonify({"msg": "Session started"})

@app.route("/stop", methods=["POST"])
def stop():
    if not os.path.exists(STATEFILE):
        return jsonify({"msg": "No session running"}), 400
    with open(STATEFILE) as f:
        start_time = int(f.read())
    os.remove(STATEFILE)
    duration = int((time.time() - start_time) / 60)
    log_event(f"Session ended at {time.ctime()} | Duration: {duration} minutes")
    return jsonify({"msg": f"Session stopped ({duration} min)"})

@app.route("/status")
def status():
    if os.path.exists(STATEFILE):
        with open(STATEFILE) as f:
            start = int(f.read())
        dur = int((time.time() - start) / 60)
        return jsonify({"status": "running", "duration": dur})
    return jsonify({"status": "stopped"})

def register_loop():
    while True:
        try:
            if os.path.exists(STATEFILE):
                with open(STATEFILE) as f:
                    start = int(f.read())
                dur = int((time.time() - start) / 60)
                status = "running"
            else:
                status, dur = "stopped", 0
            requests.post(f"{SERVER}/register", json={
                "hostname": hostname,
                "status": status,
                "duration": dur
            }, timeout=3)
        except:
            pass
        time.sleep(10)

threading.Thread(target=register_loop, daemon=True).start()

@app.route("/")
def home():
    return f"<h3>{hostname} Client Running</h3>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
