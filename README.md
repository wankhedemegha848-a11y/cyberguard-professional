# CyberGuard Professional

A Flask-based cybersecurity-themed dashboard starter with live application-environment metrics.

## Project structure

```text
cyberguard-professional/
├── app.py
├── requirements.txt
├── Dockerfile
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Run with Docker

```bash
docker build -t cyberguard-professional .
docker run --rm -p 5000:5000 cyberguard-professional
```

## Endpoints

- `/` — dashboard
- `/api/stats` — CPU, memory, disk and uptime metrics visible to the Python process
- `/health` — application health response

## Important accuracy note

When this app runs inside Docker, `psutil` may report container-visible metrics rather than complete EC2 host metrics. The dashboard does not currently perform intrusion detection, packet inspection, vulnerability scanning, or real threat classification. Security-event detection must be implemented and tested separately before presenting threat counts or alerts as real.
