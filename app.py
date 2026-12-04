from datetime import datetime, timezone
from flask import Flask, jsonify, render_template
import psutil

app = Flask(__name__)


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/stats")
def stats():
    """Return metrics visible to this Python process/container."""
    uptime_seconds = max(0, int(datetime.now(timezone.utc).timestamp() - psutil.boot_time()))
    days, remainder = divmod(uptime_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes = remainder // 60

    return jsonify({
        "cpu_usage": psutil.cpu_percent(interval=0.3),
        "memory_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage("/").percent,
        "uptime": f"{days}d {hours}h {minutes}m",
        "last_updated": datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    })


@app.route("/health")
def health():
    return jsonify({
        "application": "CyberGuard",
        "status": "healthy"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
