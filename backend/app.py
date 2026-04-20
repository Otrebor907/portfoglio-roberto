"""
Roberto Calisi - Portfolio Backend
Server Flask che serve il sito statico e gestisce il form contatti.

Run locale:
    pip install -r requirements.txt
    python app.py

Variabili d'ambiente (opzionali, per l'invio email):
    SMTP_HOST       (default: smtp.gmail.com)
    SMTP_PORT       (default: 587)
    SMTP_USER       (la tua email)
    SMTP_PASSWORD   (app password Gmail)
    RECIPIENT_EMAIL (dove ricevere i messaggi)
"""

import os
import re
import smtplib
import logging
import requests as http_requests
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path

from flask import Flask, request, jsonify, send_from_directory, redirect
from flask_cors import CORS

# ==== CONFIG ====
BASE_DIR = Path(__file__).resolve().parent.parent / "frontend"
MESSAGES_LOG = Path(__file__).resolve().parent / "messages.log"

SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", 587))
SMTP_USER = os.environ.get("SMTP_USER", "")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")
RECIPIENT_EMAIL = os.environ.get("RECIPIENT_EMAIL", "robertocalisi5@gmail.com")

EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

# ==== LOGGING ====
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# ==== APP ====
app = Flask(__name__, static_folder=str(BASE_DIR), static_url_path="")
CORS(app)


def log_message(data: dict) -> None:
    """Salva il messaggio in un log file come fallback."""
    try:
        MESSAGES_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(MESSAGES_LOG, "a", encoding="utf-8") as f:
            f.write(f"\n---- {datetime.now().isoformat()} ----\n")
            f.write(f"Nome:    {data.get('name')}\n")
            f.write(f"Email:   {data.get('email')}\n")
            f.write(f"Oggetto: {data.get('subject')}\n")
            f.write(f"Messaggio:\n{data.get('message')}\n")
    except Exception as exc:
        logger.error("Errore nel salvataggio log: %s", exc)


def send_email(data: dict) -> bool:
    """Invia email tramite SMTP. Ritorna True se inviata."""
    if not SMTP_USER or not SMTP_PASSWORD:
        logger.warning("SMTP non configurato, email NON inviata.")
        return False

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"[Portfolio] {data.get('subject')}"
        msg["From"] = SMTP_USER
        msg["To"] = RECIPIENT_EMAIL
        msg["Reply-To"] = data.get("email")

        body_text = (
            f"Nuovo messaggio dal portfolio!\n\n"
            f"Nome:    {data.get('name')}\n"
            f"Email:   {data.get('email')}\n"
            f"Oggetto: {data.get('subject')}\n\n"
            f"Messaggio:\n{data.get('message')}\n"
        )
        msg.attach(MIMEText(body_text, "plain", "utf-8"))

        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)

        logger.info("Email inviata a %s", RECIPIENT_EMAIL)
        return True
    except Exception as exc:
        logger.error("Errore invio email: %s", exc)
        return False


# ==== HELPERS ====
def get_visitor_country(ip: str) -> str:
    """Returns ISO country code for the given IP, or empty string on failure."""
    if ip in ("127.0.0.1", "::1", "localhost"):
        return "IT"  # localhost → mostra italiano in sviluppo
    try:
        resp = http_requests.get(f"http://ip-api.com/json/{ip}?fields=countryCode", timeout=2)
        return resp.json().get("countryCode", "")
    except Exception:
        return ""


# ==== ROUTES ====
@app.route("/")
def index():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr).split(",")[0].strip()
    country = get_visitor_country(ip)
    if country == "IT":
        return send_from_directory(str(BASE_DIR), "index.html")
    return send_from_directory(str(BASE_DIR), "index_en.html")


@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(str(BASE_DIR), path)


@app.route("/api/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or {}

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    subject = (data.get("subject") or "").strip()
    message = (data.get("message") or "").strip()

    if not all([name, email, subject, message]):
        return jsonify({"ok": False, "message": "Tutti i campi sono obbligatori."}), 400

    if not EMAIL_REGEX.match(email):
        return jsonify({"ok": False, "message": "Email non valida."}), 400

    if len(message) > 5000:
        return jsonify({"ok": False, "message": "Il messaggio è troppo lungo."}), 400

    payload = {"name": name, "email": email, "subject": subject, "message": message}
    log_message(payload)
    sent = send_email(payload)

    return jsonify({
        "ok": True,
        "message": (
            "Messaggio inviato! Ti risponderò al più presto."
            if sent
            else "Messaggio ricevuto e salvato! Ti risponderò al più presto."
        )
    }), 200


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "timestamp": datetime.now().isoformat()})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    logger.info("Avvio server sulla porta %d...", port)
    app.run(host="0.0.0.0", port=port, debug=debug)
