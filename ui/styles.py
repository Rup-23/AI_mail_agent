"""
Custom CSS styles for the Smart Mailer Agent UI.
"""

CUSTOM_CSS = """
<style>
/* ── Global ──────────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

.stApp {
    font-family: 'Inter', sans-serif;
}

/* ── Header ──────────────────────────────────────────────────────── */
.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem 2.5rem;
    border-radius: 16px;
    color: white;
    margin-bottom: 2rem;
    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
}

.main-header h1 {
    margin: 0;
    font-size: 2rem;
    font-weight: 700;
    letter-spacing: -0.5px;
}

.main-header p {
    margin: 0.5rem 0 0 0;
    opacity: 0.9;
    font-size: 1.05rem;
    font-weight: 300;
}

/* ── Cards ───────────────────────────────────────────────────────── */
.card {
    background: white;
    border: 1px solid #e8ecf1;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    transition: box-shadow 0.2s ease;
}

.card:hover {
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
}

/* ── Draft Preview ───────────────────────────────────────────────── */
.draft-preview {
    background: linear-gradient(135deg, #f8f9ff 0%, #f0f4ff 100%);
    border: 2px solid #667eea;
    border-radius: 12px;
    padding: 1.5rem 2rem;
    margin: 1rem 0;
}

.draft-preview .subject-line {
    font-size: 1.15rem;
    font-weight: 600;
    color: #1a1a2e;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid #d4daef;
    margin-bottom: 1rem;
}

.draft-preview .body-text {
    color: #333;
    line-height: 1.7;
    white-space: pre-wrap;
    font-size: 0.95rem;
}

/* ── Status Badges ───────────────────────────────────────────────── */
.status-badge {
    display: inline-block;
    padding: 0.35rem 1rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.3px;
}

.status-drafting {
    background: #fff3cd;
    color: #856404;
    border: 1px solid #ffc107;
}

.status-review {
    background: #cce5ff;
    color: #004085;
    border: 1px solid #4dabf7;
}

.status-sent {
    background: #d4edda;
    color: #155724;
    border: 1px solid #28a745;
}

.status-failed {
    background: #f8d7da;
    color: #721c24;
    border: 1px solid #dc3545;
}

/* ── Progress Steps ──────────────────────────────────────────────── */
.step-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 0;
    margin-bottom: 1.5rem;
}

.step {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
    position: relative;
}

.step-circle {
    width: 42px;
    height: 42px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 1rem;
    margin-bottom: 0.5rem;
    transition: all 0.3s ease;
}

.step-circle.active {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    box-shadow: 0 4px 15px rgba(102,126,234,0.4);
}

.step-circle.completed {
    background: #28a745;
    color: white;
}

.step-circle.pending {
    background: #e9ecef;
    color: #6c757d;
}

.step-label {
    font-size: 0.78rem;
    font-weight: 500;
    color: #495057;
    text-align: center;
}

/* ── Buttons ─────────────────────────────────────────────────────── */
.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    padding: 0.6rem 1.5rem;
    transition: all 0.2s ease;
}

/* ── Sidebar ─────────────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
}

section[data-testid="stSidebar"] .stMarkdown {
    color: #ccc;
}

/* ── Info boxes ──────────────────────────────────────────────────── */
.info-box {
    background: #f0f7ff;
    border-left: 4px solid #667eea;
    padding: 1rem 1.25rem;
    border-radius: 0 8px 8px 0;
    margin: 0.75rem 0;
    font-size: 0.9rem;
    color: #333;
}

/* ── Success animation ───────────────────────────────────────────── */
.success-container {
    text-align: center;
    padding: 2rem;
    background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
    border-radius: 16px;
    border: 2px solid #28a745;
    margin: 1rem 0;
}

.success-container h2 {
    color: #155724;
    margin-bottom: 0.5rem;
}

/* ── Metric cards ────────────────────────────────────────────────── */
.metric-card {
    background: white;
    border-radius: 12px;
    padding: 1.25rem;
    text-align: center;
    border: 1px solid #e8ecf1;
    box-shadow: 0 2px 6px rgba(0,0,0,0.04);
}

.metric-card .metric-value {
    font-size: 1.75rem;
    font-weight: 700;
    color: #667eea;
}

.metric-card .metric-label {
    font-size: 0.8rem;
    color: #6c757d;
    margin-top: 0.25rem;
}
</style>
"""
