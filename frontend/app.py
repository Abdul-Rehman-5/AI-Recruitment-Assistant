from html import escape

import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from backend.services.pdf_report import generate_pdf_report

st.set_page_config(
    page_title="RecruitIQ — AI Recruitment Platform",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0a0d14 !important;
    font-family: 'Inter', sans-serif;
    color: #e2e8f0;
}

[data-testid="stAppViewContainer"] > .main {
    background-color: #0a0d14 !important;
}

[data-testid="stSidebar"] {
    background-color: #0d1117 !important;
    border-right: 1px solid #1e2433 !important;
}

#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

h1, h2, h3, h4 {
    font-family: 'Inter', sans-serif;
    font-weight: 600;
    letter-spacing: -0.02em;
}

.sidebar-logo {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 0 20px 0;
}

.sidebar-logo-text {
    font-size: 20px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.03em;
}

.sidebar-logo-badge {
    font-size: 10px;
    font-weight: 600;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    color: white;
    padding: 2px 7px;
    border-radius: 20px;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.sidebar-divider {
    border: none;
    border-top: 1px solid #1e2433;
    margin: 16px 0;
}

.sidebar-section-label {
    font-size: 10px;
    font-weight: 600;
    color: #4a5568;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.sidebar-feature {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 12px;
    border-radius: 8px;
    margin-bottom: 4px;
    font-size: 13px;
    color: #94a3b8;
    font-weight: 500;
}

.sidebar-stat-card {
    background: #111827;
    border: 1px solid #1e2433;
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 10px;
}

.sidebar-stat-label {
    font-size: 11px;
    color: #4a5568;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 4px;
}

.sidebar-stat-value {
    font-size: 24px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.02em;
}

.sidebar-powered {
    font-size: 11px;
    color: #374151;
    text-align: center;
    padding: 12px 0 4px 0;
    font-weight: 500;
}

.hero-header {
    position: relative;
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
    border: 1px solid #1e2433;
    border-radius: 20px;
    padding: 40px 44px;
    margin-bottom: 28px;
    overflow: hidden;
}

.hero-header::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(59,130,246,0.12) 0%, transparent 70%);
    pointer-events: none;
}

.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 600;
    color: #3b82f6;
    background: rgba(59,130,246,0.1);
    border: 1px solid rgba(59,130,246,0.2);
    padding: 4px 12px;
    border-radius: 20px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 16px;
}

.hero-title {
    font-size: 36px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.03em;
    margin: 0 0 10px 0;
    line-height: 1.1;
}

.hero-title span {
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    font-size: 15px;
    color: #64748b;
    font-weight: 400;
    margin: 0;
    line-height: 1.6;
}

.hero-badges {
    display: flex;
    gap: 8px;
    margin-top: 20px;
    flex-wrap: wrap;
}

.hero-badge {
    font-size: 12px;
    font-weight: 500;
    color: #94a3b8;
    background: rgba(255,255,255,0.04);
    border: 1px solid #1e2433;
    padding: 5px 12px;
    border-radius: 6px;
}

.kpi-card {
    background: #0d1117;
    border: 1px solid #1e2433;
    border-radius: 14px;
    padding: 20px 22px;
    position: relative;
    overflow: hidden;
}

.kpi-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
}

.kpi-card.blue::after   { background: linear-gradient(90deg, #3b82f6, #60a5fa); }
.kpi-card.purple::after { background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
.kpi-card.teal::after   { background: linear-gradient(90deg, #14b8a6, #2dd4bf); }

.kpi-label {
    font-size: 11px;
    font-weight: 600;
    color: #4a5568;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 8px;
}

.kpi-value {
    font-size: 30px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.03em;
    line-height: 1;
    margin-bottom: 4px;
}

.kpi-sub {
    font-size: 12px;
    color: #374151;
    font-weight: 500;
}

.winner-banner {
    background: linear-gradient(135deg, rgba(59,130,246,0.08), rgba(139,92,246,0.08));
    border: 1px solid rgba(59,130,246,0.2);
    border-radius: 12px;
    padding: 14px 20px;
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 24px;
}

.winner-icon { font-size: 22px; }

.winner-label {
    font-size: 11px;
    font-weight: 600;
    color: #3b82f6;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 2px;
}

.winner-name {
    font-size: 16px;
    font-weight: 700;
    color: #ffffff;
}

.winner-score {
    margin-left: auto;
    font-size: 26px;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 18px;
    padding-bottom: 14px;
    border-bottom: 1px solid #1e2433;
}

.section-icon {
    width: 32px; height: 32px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 15px;
}

.section-icon.blue   { background: rgba(59,130,246,0.12); }
.section-icon.purple { background: rgba(139,92,246,0.12); }
.section-icon.teal   { background: rgba(20,184,166,0.12); }
.section-icon.amber  { background: rgba(245,158,11,0.12); }

.section-title {
    font-size: 15px;
    font-weight: 600;
    color: #e2e8f0;
}

.section-subtitle {
    font-size: 12px;
    color: #4a5568;
    font-weight: 400;
}

.insight-card {
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 10px;
    display: flex;
    gap: 12px;
    align-items: flex-start;
}

.insight-card.green  { background: rgba(16,185,129,0.07);  border: 1px solid rgba(16,185,129,0.2); }
.insight-card.amber  { background: rgba(245,158,11,0.07);  border: 1px solid rgba(245,158,11,0.2); }
.insight-card.blue   { background: rgba(59,130,246,0.07);  border: 1px solid rgba(59,130,246,0.2); }
.insight-card.purple { background: rgba(139,92,246,0.07);  border: 1px solid rgba(139,92,246,0.2); }

.insight-dot { width: 6px; height: 6px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }
.insight-dot.green  { background: #10b981; }
.insight-dot.amber  { background: #f59e0b; }
.insight-dot.blue   { background: #3b82f6; }
.insight-dot.purple { background: #8b5cf6; }

.insight-text { font-size: 13.5px; color: #cbd5e1; line-height: 1.5; font-weight: 400; }

.score-row { margin-bottom: 14px; }

.score-label-row {
    display: flex;
    justify-content: space-between;
    margin-bottom: 6px;
}

.score-label { font-size: 12px; font-weight: 500; color: #94a3b8; }
.score-value { font-size: 12px; font-weight: 600; font-family: 'JetBrains Mono', monospace; color: #e2e8f0; }

.score-bar-track { height: 6px; background: #1e2433; border-radius: 99px; overflow: hidden; }
.score-bar-fill  { height: 100%; border-radius: 99px; }

.tag-group { display: flex; flex-wrap: wrap; gap: 7px; }

.tag { font-size: 12px; font-weight: 500; padding: 4px 11px; border-radius: 6px; }
.tag.matched { background: rgba(16,185,129,0.1);  border: 1px solid rgba(16,185,129,0.25); color: #34d399; }
.tag.missing  { background: rgba(239,68,68,0.08);  border: 1px solid rgba(239,68,68,0.2);   color: #f87171; }

.contact-row {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 0;
    border-bottom: 1px solid #1a2030;
}
.contact-row:last-child { border-bottom: none; }

.contact-icon {
    width: 34px; height: 34px;
    border-radius: 8px;
    background: #111827;
    border: 1px solid #1e2433;
    display: flex; align-items: center; justify-content: center;
    font-size: 14px;
}

.contact-key { font-size: 10px; font-weight: 600; color: #4a5568; text-transform: uppercase; letter-spacing: 0.08em; }
.contact-val { font-size: 14px; font-weight: 500; color: #e2e8f0; }

.q-block {
    background: #0d1117;
    border: 1px solid #1e2433;
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 10px;
    transition: border-color 0.2s;
}
.q-block:hover { border-color: #2d3748; }

.q-number {
    font-size: 10px;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    color: #3b82f6;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 7px;
}

.q-text { font-size: 14px; color: #cbd5e1; line-height: 1.6; font-weight: 400; }

.assessment-block {
    background: linear-gradient(135deg, rgba(139,92,246,0.08), rgba(59,130,246,0.08));
    border: 1px solid rgba(139,92,246,0.2);
    border-radius: 12px;
    padding: 18px 20px;
}
.assessment-text { font-size: 14px; color: #c4b5fd; line-height: 1.65; font-weight: 400; }

[data-testid="stFileUploader"] {
    background: #0d1117 !important;
    border: 1.5px dashed #1e2433 !important;
    border-radius: 14px !important;
    padding: 8px !important;
}

[data-testid="stTextArea"] textarea {
    background: #0d1117 !important;
    border: 1px solid #1e2433 !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
}

[data-testid="stTextArea"] textarea:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
}

[data-testid="stSelectbox"] > div > div {
    background: #0d1117 !important;
    border: 1px solid #1e2433 !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
}

[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #2563eb, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    padding: 14px 28px !important;
    letter-spacing: 0.01em;
    transition: opacity 0.2s, transform 0.1s !important;
}

[data-testid="stButton"] > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}

[data-testid="stTabs"] [role="tablist"] {
    background: #0d1117;
    border: 1px solid #1e2433;
    border-radius: 12px;
    padding: 4px;
    gap: 2px;
}

[data-testid="stTabs"] [role="tab"] {
    border-radius: 9px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: #4a5568 !important;
    padding: 8px 18px !important;
}

[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background: #161b27 !important;
    color: #e2e8f0 !important;
    border: 1px solid #1e2433 !important;
}

[data-testid="stMetric"] {
    background: #0d1117;
    border: 1px solid #1e2433;
    border-radius: 12px;
    padding: 16px 18px;
}

[data-testid="stMetricLabel"] { color: #4a5568 !important; font-size: 11px !important; }
[data-testid="stMetricValue"] { color: #ffffff !important; font-size: 26px !important; font-weight: 700 !important; }

[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #1e2433 !important;
}

[data-testid="stExpander"] {
    background: #0d1117 !important;
    border: 1px solid #1e2433 !important;
    border-radius: 12px !important;
}

hr { border-color: #1e2433 !important; }

[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #3b82f6, #8b5cf6) !important;
    border-radius: 99px !important;
}

[data-testid="stProgress"] > div {
    background: #1e2433 !important;
    border-radius: 99px !important;
}

/* Download button override */
[data-testid="stDownloadButton"] > button {
    background: #0d1117 !important;
    color: #3b82f6 !important;
    border: 1px solid rgba(59,130,246,0.3) !important;
    border-radius: 10px !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    padding: 10px 20px !important;
    transition: all 0.2s !important;
}

[data-testid="stDownloadButton"] > button:hover {
    background: rgba(59,130,246,0.08) !important;
    border-color: #3b82f6 !important;
    transform: translateY(-1px) !important;
}

</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════

def score_color(score):
    if score >= 75: return "#10b981"
    elif score >= 50: return "#f59e0b"
    else: return "#ef4444"

def render_score_bar(label, value, color):
    st.markdown(f"""
    <div class="score-row">
        <div class="score-label-row">
            <span class="score-label">{label}</span>
            <span class="score-value">{value}%</span>
        </div>
        <div class="score-bar-track">
            <div class="score-bar-fill" style="width:{value}%; background:{color};"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_insight(text, color):
    st.markdown(f"""
    <div class="insight-card {color}">
        <div class="insight-dot {color}"></div>
        <div class="insight-text">{text}</div>
    </div>
    """, unsafe_allow_html=True)

def render_question(number, label, text):
    st.markdown(f"""
    <div class="q-block">
        <div class="q-number">{label} · Q{number}</div>
        <div class="q-text">{text}</div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════

with st.sidebar:

    st.markdown("""
    <div class="sidebar-logo">
        <div style="font-size:22px;">⚡</div>
        <div><span class="sidebar-logo-text">RecruitIQ</span></div>
        <div class="sidebar-logo-badge">AI</div>
    </div>
    """, unsafe_allow_html=True)

    if "candidates" in st.session_state and len(st.session_state["candidates"]) > 0:
        cands = st.session_state["candidates"]
        avg   = round(sum(c["final_score"] for c in cands) / len(cands), 1)

        st.markdown(f"""
        <div class="sidebar-stat-card">
            <div class="sidebar-stat-label">Candidates Loaded</div>
            <div class="sidebar-stat-value">{len(cands)}</div>
        </div>
        <div class="sidebar-stat-card">
            <div class="sidebar-stat-label">Avg ATS Score</div>
            <div class="sidebar-stat-value">{avg}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-section-label">Platform Capabilities</div>', unsafe_allow_html=True)

    for icon, label in [
        ("⚙️", "ATS Scoring Engine"),
        ("📊", "Resume Ranking"),
        ("🤖", "Gemini AI Analysis"),
        ("🎯", "Skill Gap Detection"),
        ("🎤", "Interview Question Gen"),
        ("📄", "PDF Report Export"),
        ("📈", "Visual Analytics"),
    ]:
        st.markdown(f'<div class="sidebar-feature"><span>{icon}</span><span>{label}</span></div>', unsafe_allow_html=True)

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-powered">Powered by MiniLM · Gemini</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════
# HERO
# ══════════════════════════════════════════

st.markdown("""
<div class="hero-header">
    <div class="hero-eyebrow">⚡ AI-Powered · Enterprise Grade</div>
    <h1 class="hero-title">Intelligent Candidate<br><span>Screening Platform</span></h1>
    <p class="hero-subtitle">
        Upload resumes, define your role requirements, and let AI surface<br>
        the best candidates — ranked, scored, and ready to interview.
    </p>
    <div class="hero-badges">
        <span class="hero-badge">🔍 Semantic Matching</span>
        <span class="hero-badge">🧠 Skill Analysis</span>
        <span class="hero-badge">📋 ATS Scoring</span>
        <span class="hero-badge">🎤 Interview Prep</span>
        <span class="hero-badge">📄 PDF Export</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════
# INPUT
# ══════════════════════════════════════════

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("""
    <div class="section-header">
        <div class="section-icon blue">📄</div>
        <div>
            <div class="section-title">Resume Upload</div>
            <div class="section-subtitle">PDF format · Multiple files supported</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Drop PDF resumes here",
        type=["pdf"],
        accept_multiple_files=True,
        label_visibility="collapsed"
    )

    if uploaded_files:
        st.markdown(f"""
        <div style="margin-top:10px; padding:10px 14px;
             background:rgba(16,185,129,0.07);
             border:1px solid rgba(16,185,129,0.2);
             border-radius:9px; font-size:13px;
             color:#34d399; font-weight:500;">
            ✓ &nbsp;{len(uploaded_files)} resume{'s' if len(uploaded_files) > 1 else ''} ready
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="section-header">
        <div class="section-icon purple">💼</div>
        <div>
            <div class="section-title">Job Description</div>
            <div class="section-subtitle">Paste the full JD for best results</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    job_description = st.text_area(
        "Job description",
        height=180,
        placeholder="e.g. We are hiring a Senior ML Engineer with 4+ years experience in Python, TensorFlow, model deployment...",
        label_visibility="collapsed"
    )

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

if st.button("⚡  Run AI Analysis", use_container_width=True):
    if uploaded_files and job_description:
        candidates = []

        with st.spinner("Analyzing resumes with AI — this may take a moment..."):
            for uploaded_file in uploaded_files:
                files = {
                    "resume": (
                        uploaded_file.name,
                        uploaded_file,
                        "application/pdf"
                    )
                }
                data = {"job_description": job_description}

                response = requests.post(
                    os.getenv("BACKEND_URL", "http://127.0.0.1:8000") + "/analyze",
                    files=files,
                    data=data
                )

                if response.status_code == 200:
                    candidates.append(response.json())
                else:
                    st.error(f"Failed to analyze {uploaded_file.name}")

        candidates.sort(key=lambda x: x["final_score"], reverse=True)
        for i, c in enumerate(candidates, start=1):
            c["rank"] = i

        st.session_state["candidates"] = candidates

    else:
        st.warning("Please upload at least one resume and provide a job description.")


# ══════════════════════════════════════════
# RESULTS
# ══════════════════════════════════════════

if "candidates" in st.session_state and len(st.session_state["candidates"]) > 0:

    candidates  = st.session_state["candidates"]
    top         = candidates[0]
    total       = len(candidates)
    avg_score   = round(sum(c["final_score"] for c in candidates) / total, 1)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown('<div style="height:1px; background:#1e2433; margin-bottom:28px;"></div>', unsafe_allow_html=True)

    # ── KPI Row ──
    k1, k2, k3 = st.columns(3, gap="medium")

    with k1:
        st.markdown(f"""
        <div class="kpi-card blue">
            <div class="kpi-label">Top ATS Score</div>
            <div class="kpi-value">{top['final_score']}%</div>
            <div class="kpi-sub">{escape(top['candidate_name'])}</div>
        </div>
        """, unsafe_allow_html=True)

    with k2:
        st.markdown(f"""
        <div class="kpi-card purple">
            <div class="kpi-label">Candidates Reviewed</div>
            <div class="kpi-value">{total}</div>
            <div class="kpi-sub">Ranked by ATS score</div>
        </div>
        """, unsafe_allow_html=True)

    with k3:
        st.markdown(f"""
        <div class="kpi-card teal">
            <div class="kpi-label">Average ATS Score</div>
            <div class="kpi-value">{avg_score}%</div>
            <div class="kpi-sub">Across all submissions</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    # ── Winner Banner ──
    st.markdown(f"""
    <div class="winner-banner">
        <div class="winner-icon">🏆</div>
        <div>
            <div class="winner-label">Top Ranked Candidate</div>
            <div class="winner-name">{escape(top['candidate_name'])}</div>
        </div>
        <div class="winner-score">{top['final_score']}%</div>
    </div>
    """, unsafe_allow_html=True)

    # ══════════════════════════════════════════
    # TABS
    # ══════════════════════════════════════════

    tab1, tab2, tab3 = st.tabs([
        "  📊  Analytics  ",
        "  👤  Candidate Profile  ",
        "  🤖  AI Analysis & Export  "
    ])

    # ──────────────────────────────────────────
    # TAB 1 — ANALYTICS
    # ──────────────────────────────────────────

    with tab1:

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        st.markdown("""
        <div class="section-header">
            <div class="section-icon blue">🏅</div>
            <div>
                <div class="section-title">Candidate Rankings</div>
                <div class="section-subtitle">Sorted by final ATS score</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        ranking_df = pd.DataFrame([
            {
                "Rank":           f"#{c['rank']}",
                "Candidate":       c["candidate_name"],
                "Semantic Score": f"{c['semantic_score']}%",
                "Skill Score":    f"{c['skill_score']}%",
                "ATS Score":      f"{c['final_score']}%",
            }
            for c in candidates
        ])

        st.dataframe(ranking_df, use_container_width=True, hide_index=True)

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

        ch1, ch2 = st.columns(2, gap="medium")

        with ch1:
            st.markdown("""
            <div class="section-header">
                <div class="section-icon purple">📊</div>
                <div><div class="section-title">ATS Score Comparison</div></div>
            </div>
            """, unsafe_allow_html=True)

            chart_df = pd.DataFrame([
                {"Candidate": c["candidate_name"], "ATS Score": c["final_score"]}
                for c in candidates
            ])

            fig = px.bar(
                chart_df, x="Candidate", y="ATS Score",
                color="ATS Score",
                color_continuous_scale=["#1e3a5f", "#3b82f6", "#8b5cf6"],
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter", color="#94a3b8", size=12),
                showlegend=False,
                coloraxis_showscale=False,
                xaxis=dict(showgrid=False, tickfont=dict(size=11)),
                yaxis=dict(showgrid=True, gridcolor="#1e2433", range=[0, 105]),
                margin=dict(l=0, r=0, t=10, b=0),
            )
            fig.update_traces(
                marker_line_width=0,
                hovertemplate="<b>%{x}</b><br>ATS Score: %{y}%<extra></extra>"
            )
            st.plotly_chart(fig, use_container_width=True)

        with ch2:
            st.markdown("""
            <div class="section-header">
                <div class="section-icon teal">📈</div>
                <div><div class="section-title">Semantic vs Skill Scores</div></div>
            </div>
            """, unsafe_allow_html=True)

            fig2_data = []
            for c in candidates:
                fig2_data.append({"Candidate": c["candidate_name"], "Score": c["semantic_score"], "Type": "Semantic"})
                fig2_data.append({"Candidate": c["candidate_name"], "Score": c["skill_score"],    "Type": "Skill Match"})

            fig2_df = pd.DataFrame(fig2_data)
            fig2 = px.bar(
                fig2_df, x="Candidate", y="Score", color="Type",
                barmode="group",
                color_discrete_map={"Semantic": "#3b82f6", "Skill Match": "#8b5cf6"},
            )
            fig2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter", color="#94a3b8", size=12),
                legend=dict(font=dict(size=11, color="#94a3b8"), bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,0,0,0)"),
                xaxis=dict(showgrid=False, tickfont=dict(size=11)),
                yaxis=dict(showgrid=True, gridcolor="#1e2433", range=[0, 105]),
                margin=dict(l=0, r=0, t=10, b=0),
            )
            fig2.update_traces(
                marker_line_width=0,
                hovertemplate="<b>%{x}</b><br>%{fullData.name}: %{y}%<extra></extra>"
            )
            st.plotly_chart(fig2, use_container_width=True)

    # ──────────────────────────────────────────
    # TAB 2 — CANDIDATE PROFILE
    # ──────────────────────────────────────────

    with tab2:

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        selected_candidate = st.selectbox(
            "Select candidate",
            [f"#{c['rank']}  —  {c['candidate_name']}" for c in candidates],
            label_visibility="collapsed"
        )

        selected_rank = int(selected_candidate.split("—")[0].replace("#", "").strip())
        candidate     = next(c for c in candidates if c["rank"] == selected_rank)

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

        p1, p2 = st.columns([1, 1], gap="large")

        with p1:
            st.markdown("""
            <div class="section-header">
                <div class="section-icon blue">📞</div>
                <div><div class="section-title">Contact Details</div></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="contact-row">
                <div class="contact-icon">👤</div>
                <div class="contact-meta">
                    <div class="contact-key">Full Name</div>
                    <div class="contact-val">{escape(candidate['candidate_name'] or 'Not found')}</div>
                </div>
            </div>
            <div class="contact-row">
                <div class="contact-icon">✉️</div>
                <div class="contact-meta">
                    <div class="contact-key">Email Address</div>
                    <div class="contact-val">{escape(candidate['email'] or 'Not found')}</div>
                </div>
            </div>
            <div class="contact-row">
                <div class="contact-icon">📱</div>
                <div class="contact-meta">
                    <div class="contact-key">Phone Number</div>
                    <div class="contact-val">{escape(candidate['phone'] or 'Not found')}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

            st.markdown("""
            <div class="section-header">
                <div class="section-icon teal">📊</div>
                <div><div class="section-title">Score Breakdown</div></div>
            </div>
            """, unsafe_allow_html=True)

            render_score_bar("Semantic Score",    candidate['semantic_score'], "#3b82f6")
            render_score_bar("Skill Match Score", candidate['skill_score'],    "#8b5cf6")
            render_score_bar("Final ATS Score",   candidate['final_score'],    score_color(candidate['final_score']))

        with p2:
            st.markdown("""
            <div class="section-header">
                <div class="section-icon purple">🎯</div>
                <div><div class="section-title">Skill Analysis</div></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div style="font-size:11px;font-weight:600;color:#10b981;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:9px;">✓ Matched Skills</div>', unsafe_allow_html=True)

            if candidate["matched_skills"]:
                tags = "".join(f'<span class="tag matched">{s}</span>' for s in candidate["matched_skills"])
                st.markdown(f'<div class="tag-group">{tags}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<span style="font-size:13px;color:#4a5568;">No matched skills found.</span>', unsafe_allow_html=True)

            st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

            st.markdown('<div style="font-size:11px;font-weight:600;color:#ef4444;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:9px;">✗ Missing Skills</div>', unsafe_allow_html=True)

            if candidate["missing_skills"]:
                tags = "".join(f'<span class="tag missing">{s}</span>' for s in candidate["missing_skills"])
                st.markdown(f'<div class="tag-group">{tags}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<span style="font-size:13px;color:#4a5568;">No gaps identified.</span>', unsafe_allow_html=True)

    # ──────────────────────────────────────────
    # TAB 3 — AI ANALYSIS + PDF EXPORT
    # ──────────────────────────────────────────

    with tab3:

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        ai_col, export_col = st.columns([3, 1], gap="medium")

        with ai_col:
            selected_candidate_ai = st.selectbox(
                "Select candidate",
                [f"#{c['rank']}  —  {c['candidate_name']}" for c in candidates],
                key="ai_tab_selectbox",
                label_visibility="collapsed"
            )

        selected_rank_ai = int(selected_candidate_ai.split("—")[0].replace("#", "").strip())
        candidate_ai     = next(c for c in candidates if c["rank"] == selected_rank_ai)
        analysis         = candidate_ai["ai_analysis"]

        # ── PDF Export Button ──
        with export_col:
            st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
            pdf_bytes = generate_pdf_report(candidate_ai)
            safe_name = candidate_ai["candidate_name"].replace(" ", "_")

            st.download_button(
                label="📄  Export PDF Report",
                data=pdf_bytes,
                file_name=f"{safe_name}_RecruitIQ_Report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

        # ── Recruiter Feedback ──
        st.markdown("""
        <div class="section-header">
            <div class="section-icon blue">💡</div>
            <div>
                <div class="section-title">Recruiter Feedback</div>
                <div class="section-subtitle">System-generated flags and suggestions</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        for item in candidate_ai["feedback"]:
            render_insight(item, "blue")

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

        # ── Strengths & Weaknesses ──
        sw1, sw2 = st.columns(2, gap="large")

        with sw1:
            st.markdown("""
            <div class="section-header">
                <div class="section-icon teal">✅</div>
                <div>
                    <div class="section-title">Strengths</div>
                    <div class="section-subtitle">What this candidate does well</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            for item in analysis["strengths"]:
                render_insight(item, "green")

        with sw2:
            st.markdown("""
            <div class="section-header">
                <div class="section-icon amber">⚠️</div>
                <div>
                    <div class="section-title">Areas to Probe</div>
                    <div class="section-subtitle">Gaps or concerns to explore</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            for item in analysis["weaknesses"]:
                render_insight(item, "amber")

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

        # ── Recommendations ──
        st.markdown("""
        <div class="section-header">
            <div class="section-icon purple">📋</div>
            <div>
                <div class="section-title">Hiring Recommendations</div>
                <div class="section-subtitle">AI-suggested next steps</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        for item in analysis["recommendations"]:
            render_insight(item, "purple")

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

        # ── Assessment ──
        st.markdown("""
        <div class="section-header">
            <div class="section-icon purple">🎯</div>
            <div>
                <div class="section-title">Hiring Assessment</div>
                <div class="section-subtitle">Overall AI verdict</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="assessment-block">
            <div class="assessment-text">{escape(analysis['hiring_assessment'])}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)

        # ── Interview Questions ──
        st.markdown("""
        <div class="section-header">
            <div class="section-icon blue">🎤</div>
            <div>
                <div class="section-title">AI Interview Questions</div>
                <div class="section-subtitle">Tailored to this candidate's profile and the job description</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        questions = candidate_ai["interview_questions"]

        q1, q2, q3 = st.columns([5, 4, 3], gap="medium")

        with q1:
            st.markdown('<div style="font-size:11px;font-weight:600;color:#3b82f6;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:12px;">🔧 Technical</div>', unsafe_allow_html=True)
            for idx, q in enumerate(questions.get("technical", []), start=1):
                render_question(idx, "Tech", q)

        with q2:
            st.markdown('<div style="font-size:11px;font-weight:600;color:#8b5cf6;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:12px;">📁 Project</div>', unsafe_allow_html=True)
            for idx, q in enumerate(questions.get("project", []), start=1):
                render_question(idx, "Proj", q)

        with q3:
            st.markdown('<div style="font-size:11px;font-weight:600;color:#14b8a6;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:12px;">🧠 Behavioral</div>', unsafe_allow_html=True)
            for idx, q in enumerate(questions.get("behavioral", []), start=1):
                render_question(idx, "Behav", q)