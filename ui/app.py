"""
🚀  Smart Mailer Agent  –  Streamlit Application
─────────────────────────────────────────────────
End-to-end flow:
  1. User enters recipient email + topic
  2. AI drafts the email (subject + body)
  3. User reviews → approve OR provide feedback (up to 3 rounds)
  4. On approval the email is sent automatically

Run:
    cd 01_mail_agent
    streamlit run ui/app.py
"""

import sys
from pathlib import Path
from datetime import datetime

import streamlit as st

# ── Ensure correct imports ────────────────────────────────────────────
_this_dir = Path(__file__).resolve().parent
_agent_dir = _this_dir.parent  # 01_mail_agent
if str(_agent_dir) not in sys.path:
    sys.path.insert(0, str(_agent_dir))
if str(_this_dir) not in sys.path:
    sys.path.insert(0, str(_this_dir))

from styles import CUSTOM_CSS
from components import (
    render_header,
    render_progress_steps,
    render_draft_preview,
    render_status_badge,
    render_success_screen,
    render_sidebar,
)
from agent_core import extract_details, draft_email, send_email
from config import APP_TITLE, APP_ICON, APP_LAYOUT, MAX_FEEDBACK_ROUNDS

# ── Page config ───────────────────────────────────────────────────────
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=APP_LAYOUT,
    initial_sidebar_state="expanded",
)

# Inject custom CSS
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════
#  Session-state defaults
# ══════════════════════════════════════════════════════════════════════
_defaults = {
    "workflow_step": 1,       # 1=compose, 2=drafting, 3=review, 4=sent
    "recipient_email": "",
    "recipient_name": "",
    "topic": "",
    "mail_reason": "",
    "subject": "",
    "body": "",
    "feedback": "",
    "feedback_count": 0,
    "response": "",
    "draft_generated": False,
    "email_sent": False,
    "email_history": [],
    "sender_email": "",
    "sender_password": "",
}
for k, v in _defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ══════════════════════════════════════════════════════════════════════
#  Sidebar + Header
# ══════════════════════════════════════════════════════════════════════
render_sidebar()
render_header()

# Progress stepper
render_progress_steps(st.session_state["workflow_step"])


# ══════════════════════════════════════════════════════════════════════
#  STEP 1 – Compose
# ══════════════════════════════════════════════════════════════════════
if st.session_state["workflow_step"] == 1:
    st.markdown("### ✏️ Compose Your Email")
    st.markdown(
        '<div class="info-box">'
        "Enter the recipient's email and describe what you want to say. "
        "Our AI will draft a professional email for you to review."
        "</div>",
        unsafe_allow_html=True,
    )

    with st.form("compose_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        with col1:
            recipient_email = st.text_input(
                "📬 Recipient Email *",
                placeholder="john.doe@company.com",
                help="The email address you want to send to.",
            )
        with col2:
            recipient_name = st.text_input(
                "👤 Recipient Name (optional)",
                placeholder="John Doe",
                help="Name of the person (helps personalise the email).",
            )

        topic = st.text_area(
            "📝 What is this email about? *",
            placeholder=(
                "e.g. I want to request a meeting with my professor Dr. Smith "
                "to discuss my thesis progress next week…"
            ),
            height=140,
            help="Describe the purpose, tone, and any details you want included.",
        )

        submitted = st.form_submit_button(
            "🚀 Generate Draft",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        # Validation
        if not recipient_email or not recipient_email.strip():
            st.error("⚠️ Please enter a recipient email address.")
            st.stop()
        if "@" not in recipient_email:
            st.error("⚠️ That doesn't look like a valid email address.")
            st.stop()
        if not topic or not topic.strip():
            st.error("⚠️ Please describe what the email is about.")
            st.stop()

        # Save inputs
        st.session_state["recipient_email"] = recipient_email.strip()
        st.session_state["recipient_name"] = recipient_name.strip()
        st.session_state["topic"] = topic.strip()

        # Build a natural-language query for the agent
        query = (
            f"Send an email to {recipient_name or 'the recipient'} "
            f"at {recipient_email} about: {topic}"
        )

        # Extract details with LLM
        st.session_state["workflow_step"] = 2
        st.rerun()


# ══════════════════════════════════════════════════════════════════════
#  STEP 2 – Drafting (AI generates the email)
# ══════════════════════════════════════════════════════════════════════
if st.session_state["workflow_step"] == 2:
    render_status_badge("drafting")

    with st.spinner("🤖 AI is crafting your email…"):
        try:
            # Try LLM extraction for mail_reason if not already set
            if not st.session_state["mail_reason"]:
                query = (
                    f"Send an email to {st.session_state['recipient_name'] or 'the recipient'} "
                    f"at {st.session_state['recipient_email']} about: {st.session_state['topic']}"
                )
                details = extract_details(query)
                st.session_state["mail_reason"] = details.get("mail_reason", st.session_state["topic"])
                # Use LLM-extracted name only if user didn't provide one
                if not st.session_state["recipient_name"]:
                    st.session_state["recipient_name"] = details.get("recipient_name", "")

            # Draft the email
            draft = draft_email(
                recipient_name=st.session_state["recipient_name"],
                mail_reason=st.session_state["mail_reason"],
                subject=st.session_state.get("subject", ""),
                body=st.session_state.get("body", ""),
                feedback=st.session_state.get("feedback", ""),
            )
            st.session_state["subject"] = draft["subject"]
            st.session_state["body"] = draft["body"]
            st.session_state["draft_generated"] = True
            st.session_state["workflow_step"] = 3
            st.rerun()

        except Exception as exc:
            st.error(f"❌ Failed to generate draft: {exc}")
            st.session_state["workflow_step"] = 1
            st.stop()


# ══════════════════════════════════════════════════════════════════════
#  STEP 3 – Review & Approve / Provide Feedback
# ══════════════════════════════════════════════════════════════════════
if st.session_state["workflow_step"] == 3:
    render_status_badge("review")

    st.markdown("### 👁️ Review Your Email Draft")

    # Show feedback round count
    round_num = st.session_state["feedback_count"]
    remaining = MAX_FEEDBACK_ROUNDS - round_num
    st.markdown(
        f'<div class="info-box">'
        f"Review the draft below. You can approve it to send immediately, "
        f"or provide feedback to improve it. "
        f"<strong>{remaining}</strong> revision(s) remaining."
        f"</div>",
        unsafe_allow_html=True,
    )

    # Draft preview
    render_draft_preview(
        subject=st.session_state["subject"],
        body=st.session_state["body"],
        recipient_email=st.session_state["recipient_email"],
        recipient_name=st.session_state["recipient_name"],
    )

    # Editable fields so user can manually tweak
    st.markdown("#### ✍️ Fine-tune (optional)")
    # Use feedback_count in keys so widgets refresh after each revision
    _rev = st.session_state["feedback_count"]
    with st.expander("Edit subject and body directly", expanded=False):
        edited_subject = st.text_input(
            "Subject",
            value=st.session_state["subject"],
            key=f"edit_subject_{_rev}",
        )
        edited_body = st.text_area(
            "Body",
            value=st.session_state["body"],
            height=200,
            key=f"edit_body_{_rev}",
        )
        if st.button("💾 Save Edits"):
            st.session_state["subject"] = edited_subject
            st.session_state["body"] = edited_body
            st.success("Edits saved!")
            st.rerun()

    st.markdown("---")

    # Action buttons
    col_approve, col_revise, col_cancel = st.columns(3)

    with col_approve:
        if st.button("✅ Approve & Send", use_container_width=True, type="primary"):
            # Send the email
            st.session_state["workflow_step"] = 4
            st.rerun()

    with col_revise:
        # Feedback input
        feedback_text = st.text_area(
            "💬 Provide feedback for revision",
            placeholder="e.g. Make it more formal, add a deadline mention…",
            height=100,
            key="feedback_input",
        )

        if st.button("🔄 Revise Draft", use_container_width=True):
            if not feedback_text or not feedback_text.strip():
                st.warning("Please provide feedback so the AI knows what to change.")
            elif st.session_state["feedback_count"] >= MAX_FEEDBACK_ROUNDS:
                st.error(
                    f"⚠️ Maximum {MAX_FEEDBACK_ROUNDS} revisions reached. "
                    "Please approve or cancel."
                )
            else:
                st.session_state["feedback"] = feedback_text.strip()
                st.session_state["feedback_count"] += 1
                st.session_state["workflow_step"] = 2  # go back to drafting
                st.rerun()

    with col_cancel:
        if st.button("❌ Cancel", use_container_width=True):
            st.session_state["response"] = "Email cancelled by user."
            st.session_state["workflow_step"] = 1
            st.warning("Email cancelled. Start a new one from the sidebar or above.")
            st.stop()


# ══════════════════════════════════════════════════════════════════════
#  STEP 4 – Send the email
# ══════════════════════════════════════════════════════════════════════
if st.session_state["workflow_step"] == 4:
    with st.spinner("📤 Sending your email…"):
        try:
            result = send_email(
                recipient_email=st.session_state["recipient_email"],
                subject=st.session_state["subject"],
                body=st.session_state["body"],
            )
            st.session_state["response"] = result
            st.session_state["email_sent"] = True

            # Determine if truly successful
            is_success = "sent" in result.lower() and "fail" not in result.lower()

            # Record in history
            st.session_state["email_history"].append(
                {
                    "recipient_email": st.session_state["recipient_email"],
                    "recipient_name": st.session_state["recipient_name"],
                    "subject": st.session_state["subject"],
                    "status": "sent" if is_success else "failed",
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                }
            )

            if is_success:
                render_success_screen(
                    recipient_email=st.session_state["recipient_email"],
                    subject=st.session_state["subject"],
                )

                # Show email details
                st.markdown("#### 📋 Email Details")
                det_col1, det_col2, det_col3 = st.columns(3)
                with det_col1:
                    st.markdown(
                        '<div class="metric-card">'
                        '<div class="metric-value">📬</div>'
                        f'<div class="metric-label">To: {st.session_state["recipient_email"]}</div>'
                        "</div>",
                        unsafe_allow_html=True,
                    )
                with det_col2:
                    st.markdown(
                        '<div class="metric-card">'
                        f'<div class="metric-value">{st.session_state["feedback_count"]}</div>'
                        '<div class="metric-label">Revisions Made</div>'
                        "</div>",
                        unsafe_allow_html=True,
                    )
                with det_col3:
                    st.markdown(
                        '<div class="metric-card">'
                        '<div class="metric-value">✅</div>'
                        '<div class="metric-label">Status: Delivered</div>'
                        "</div>",
                        unsafe_allow_html=True,
                    )

                st.markdown("---")

                # Final draft view
                with st.expander("📧 View Sent Email", expanded=True):
                    render_draft_preview(
                        subject=st.session_state["subject"],
                        body=st.session_state["body"],
                        recipient_email=st.session_state["recipient_email"],
                        recipient_name=st.session_state["recipient_name"],
                    )
            else:
                render_status_badge("failed")
                st.error(f"❌ {result}")

        except Exception as exc:
            render_status_badge("failed")
            st.error(f"❌ Failed to send email: {exc}")

    # Option to send another
    st.markdown("---")
    if st.button("📧 Send Another Email", use_container_width=True, type="primary"):
        for k, v in _defaults.items():
            if k != "email_history":
                st.session_state[k] = v
        st.rerun()
