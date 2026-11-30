"""
Configuration constants for the Smart Mailer Agent UI.
"""
import os
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

# ── UI Constants ───────────────────────────────────────────────────────
APP_TITLE = "📧 Smart Mailer Agent"
APP_ICON = "📧"
APP_LAYOUT = "centered"
MAX_FEEDBACK_ROUNDS = 3
MAX_BODY_WORDS = 200

# ── SMTP defaults (overridable via .env or sidebar) ────────────────────
DEFAULT_SENDER_EMAIL = os.getenv("SENDER_EMAIL", "")
DEFAULT_SENDER_PASSWORD = os.getenv("SENDER_APP_PASSWORD", "")
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
