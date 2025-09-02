from flask import Flask, render_template, jsonify, request
from datetime import datetime
import os
import platform

app = Flask(__name__)

@app.route("/")
def home():
    info = {
        "python_version": platform.python_version(),
        "server_time": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        "render_instance": os.environ.get("RENDER_INSTANCE_ID", "local-dev"),
        "client_ip": request.headers.get("X-Forwarded-For", request.remote_addr),
    }
    return render_template("index.html", info=info)

@app.get("/health")
def health():
    # Render uses this pattern in docs; great for uptime checks
    return jsonify(status="ok"), 200

@app.get("/api/ping")
def ping():
    return jsonify(message="pong", time=datetime.utcnow().isoformat() + "Z")

if __name__ == "__main__":
    # Local dev: python app.py
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
