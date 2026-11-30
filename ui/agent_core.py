"""
Core email agent logic – adapted for Streamlit (no terminal I/O, no interrupt).

This module exposes simple functions that the Streamlit app calls at each
workflow step.  All LLM / SMTP work happens here.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# ── Load .env from project root ───────────────────────────────────────
_project_root = Path(__file__).resolve().parent.parent.parent
load_dotenv(_project_root / ".env")

# Ensure the parent package (01_mail_agent) is importable
_agent_dir = Path(__file__).resolve().parent.parent
if str(_agent_dir) not in sys.path:
    sys.path.insert(0, str(_agent_dir))

from langchain_groq import ChatGroq
from pydantic import BaseModel, Field

from send_email import send_mail


# ── LLM ───────────────────────────────────────────────────────────────
llm = ChatGroq(model="openai/gpt-oss-20b")


# ── Structured output schemas ─────────────────────────────────────────
class UserDetails(BaseModel):
    mail_reason: str = Field(description="Reason of the email")
    recipient_name: str = Field(description="Recipient name, if available, else ''")
    recipient_email: str = Field(description="Recipient email address")


class DraftEmail(BaseModel):
    subject: str = Field(description="Email subject within 40 words")
    body: str = Field(description="Email body – max 200 words, with greetings")


# ── Public helpers ─────────────────────────────────────────────────────

def extract_details(query: str) -> dict:
    """
    Use the LLM to pull recipient info from a free-text query.
    Returns dict with keys: mail_reason, recipient_name, recipient_email.
    """
    llm_structured = llm.with_structured_output(UserDetails)
    details: UserDetails = llm_structured.invoke(
        f"Retrieve the user details from this query: {query}."
    )
    return details.model_dump()


def draft_email(
    recipient_name: str,
    mail_reason: str,
    subject: str = "",
    body: str = "",
    feedback: str = "",
) -> dict:
    """
    Draft (or revise) an email.
    Returns dict with keys: subject, body.
    """
    llm_draft = llm.with_structured_output(DraftEmail)

    if feedback and subject and body:
        prompt = (
            f"Revise this email based on the feedback below.\n"
            f"Current Email:\n"
            f"Subject: {subject}\n"
            f"Body: {body}\n\n"
            f"Feedback: {feedback}\n\n"
            f"Write a proper mail body and subject. Without extra text and "
            f"improvement based on the feedback. Mail body max size 200 words."
        )
    else:
        prompt = (
            f"Write an email with these details:\n"
            f"To: {recipient_name}\n"
            f"Request: {mail_reason}\n\n"
            f"Write a proper mail body and subject. Without extra text. "
            f"Mail body max size 200 words."
        )

    draft: DraftEmail = llm_draft.invoke(prompt)
    return draft.model_dump()


def send_email(recipient_email: str, subject: str, body: str) -> str:
    """Send the email via SMTP and return a status message."""
    return send_mail(recipient_email, subject, body)
