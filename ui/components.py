"""
Reusable UI components for the Smart Mailer Agent.
"""
import streamlit as st


def render_header():
    """Render the main application header."""
    st.markdown(
        """
        <div class="main-header">
            <h1>📧 Smart Mailer Agent</h1>
            <p>AI-powered email drafting with human-in-the-loop approval</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_progress_steps(current_step: int):
    """
    Render the progress stepper bar.

    Steps: 1=Compose  2=Drafting  3=Review  4=Sent
    """
    labels = ["✏️ Compose", "🤖 Drafting", "👁️ Review", "🚀 Sent"]
    cols = st.columns(len(labels))
    for idx, (col, label) in enumerate(zip(cols, labels), start=1):
        if idx < current_step:
            status_class = "completed"
            icon = "✅"
        elif idx == current_step:
            status_class = "active"
            icon = str(idx)
        else:
            status_class = "pending"
            icon = str(idx)
        with col:
            st.markdown(
                f"""
                <div class="step">
                    <div class="step-circle {status_class}">{icon}</div>
                    <div class="step-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_draft_preview(subject: str, body: str, recipient_email: str, recipient_name: str = ""):
    """Render the email draft in a styled preview card."""
    display_to = f"{recipient_name} <{recipient_email}>" if recipient_name else recipient_email
    st.markdown(
        f"""
        <div class="draft-preview">
            <div style="font-size:0.8rem;color:#667eea;font-weight:600;margin-bottom:0.5rem;">
                📬 To: {display_to}
            </div>
            <div class="subject-line">📋 {subject}</div>
            <div class="body-text">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_status_badge(status: str):
    """Render a coloured status badge."""
    css_map = {
        "drafting": "status-drafting",
        "review": "status-review",
        "sent": "status-sent",
        "failed": "status-failed",
    }
    css_class = css_map.get(status, "status-drafting")
    st.markdown(
        f'<span class="status-badge {css_class}">{status.upper()}</span>',
        unsafe_allow_html=True,
    )


def render_success_screen(recipient_email: str, subject: str):
    """Render the success screen after an email is sent."""
    st.markdown(
        f"""
        <div class="success-container">
            <h2>🎉 Email Sent Successfully!</h2>
            <p style="font-size:1.05rem;">
                Your email <strong>"{subject}"</strong> has been delivered to
                <strong>{recipient_email}</strong>.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.balloons()


def render_sidebar():
    """Render the sidebar with app info and settings."""
    with st.sidebar:
        st.markdown("## ⚙️ Settings")
        st.divider()

        # Email history
        st.markdown("### 📜 Email History")
        history = st.session_state.get("email_history", [])
        if history:
            for i, entry in enumerate(reversed(history)):
                status_emoji = "✅" if entry.get("status") == "sent" else "❌"
                st.markdown(
                    f"**{status_emoji} {entry.get('subject', 'No Subject')}**  \n"
                    f"→ {entry.get('recipient_email', '?')}  \n"
                    f"<small>{entry.get('timestamp', '')}</small>",
                    unsafe_allow_html=True,
                )
                if i < len(history) - 1:
                    st.markdown("---")
        else:
            st.caption("No emails sent yet.")

        st.divider()

        # About
        st.markdown("### ℹ️ About")
        st.caption(
            "Smart Mailer Agent uses LangGraph + Groq LLM to draft professional "
            "emails. You review and approve before anything is sent."
        )

        # Reset button
        st.divider()
        if st.button("🔄 New Email", use_container_width=True):
            _reset_state()
            st.rerun()


def _reset_state():
    """Reset all workflow-related session state keys."""
    keys_to_reset = [
        "workflow_step", "recipient_email", "recipient_name",
        "topic", "mail_reason", "subject", "body",
        "feedback", "feedback_count", "response",
        "draft_generated", "email_sent",
    ]
    for key in keys_to_reset:
        if key in st.session_state:
            del st.session_state[key]
