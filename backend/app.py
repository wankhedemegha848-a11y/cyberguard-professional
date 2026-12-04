
from flask import Flask, jsonify
from flask_cors import CORS
from database import (
    initialize_database,
    save_metrics,
    get_recent_metrics,
    get_security_events
)
import psutil
import time
from datetime import datetime

app = Flask(__name__)
CORS(app)

start_time = time.time()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "CyberGuard Backend",
        "timestamp": datetime.utcnow().isoformat()
    })


@app.route("/api/stats", methods=["GET"])
def stats():
    cpu = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    uptime = int(time.time() - start_time)

    try:
        save_metrics(cpu, memory, disk)
        database_status = "connected"
    except Exception as error:
        app.logger.exception("Unable to save metrics")
        database_status = "unavailable"

    return jsonify({
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk,
        "uptime": uptime,
        "database_status": database_status,
        "last_updated": datetime.utcnow().isoformat()
    })


@app.route("/api/history", methods=["GET"])
def history():
    try:
        metrics = get_recent_metrics()

        for metric in metrics:
            metric["recorded_at"] = metric["recorded_at"].isoformat()

        return jsonify(metrics)

    except Exception:
        app.logger.exception("Unable to retrieve metric history")
        return jsonify({"error": "Unable to retrieve metrics"}), 503


@app.route("/api/events", methods=["GET"])
def events():
    try:
        events = get_security_events()

        for event in events:
            event["created_at"] = event["created_at"].isoformat()

        return jsonify(events)

    except Exception:
        app.logger.exception("Unable to retrieve security events")
        return jsonify({"error": "Unable to retrieve events"}), 503


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=False)
