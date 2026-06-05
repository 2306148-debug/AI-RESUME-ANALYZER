# ─────────────────────────────────────────────────────────────
#  app.py
#  AI Career Assistant — Streamlit frontend
#  Features: Skill Gap Analyzer, Internship Matcher,
#            Placement Predictor, Fake Offer Detector
# ─────────────────────────────────────────────────────────────

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd
import os

from skill_gap import skill_gap_analyzer
from internship_match import internship_matcher
from placement_predictor import predict_placement
from fake_detector import fake_offer_detector
from resume_parser import extract_text, extract_skills

# ─────────────────────────────────────────
#  THEME — Midnight + Lavender + Coral + Orange
# ─────────────────────────────────────────
st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root palette ── */
:root {
    --midnight:    #07060f;
    --midnight-2:  #0d0b1a;
    --midnight-3:  #13102a;
    --lavender:    #c4b5fd;
    --lavender-2:  #a78bfa;
    --lavender-3:  #7c3aed;
    --coral:       #ff6b6b;
    --coral-2:     #e11d48;
    --coral-3:     #9f1239;
    --orange:      #fb923c;
    --orange-2:    #ea580c;
    --orange-3:    #c2410c;
    --text-main:   #f5f3ff;
    --text-muted:  #9ca3af;
    --border:      #1e1a3a;
}

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--midnight) !important;
    color: var(--text-main) !important;
}

/* ── App background ── */
.stApp {
    background: var(--midnight) !important;
}

/* ── Main block container ── */
.block-container {
    padding: 2rem 2.5rem !important;
    background: var(--midnight) !important;
}

/* ── Page title ── */
h1 {
    font-family: 'Syne', sans-serif !important;
    font-weight: 800 !important;
    font-size: 2.2rem !important;
    background: linear-gradient(90deg, var(--lavender), var(--coral), var(--orange));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    margin-bottom: 0.2rem !important;
}

h2, h3 {
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    color: var(--lavender) !important;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--midnight-2) !important;
    border-right: 1px solid var(--border) !important;
}

section[data-testid="stSidebar"] * {
    color: var(--text-main) !important;
}

section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stMarkdown p {
    color: var(--lavender) !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}

/* Sidebar selectbox */
section[data-testid="stSidebar"] .stSelectbox > div > div {
    background: var(--midnight-3) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-main) !important;
    border-radius: 10px !important;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    background: linear-gradient(135deg, var(--lavender-3), var(--coral-2), var(--orange-2)) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.6rem !important;
    transition: opacity 0.2s ease, transform 0.15s ease !important;
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.35) !important;
}

.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: scale(0.97) !important;
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea textarea {
    background: var(--midnight-2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-main) !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus,
.stTextArea textarea:focus {
    border-color: var(--lavender-2) !important;
    box-shadow: 0 0 0 2px rgba(167, 139, 250, 0.25) !important;
}

/* ── Selectbox ── */
.stSelectbox > div > div {
    background: var(--midnight-2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-main) !important;
}

/* ── Radio ── */
.stRadio > div {
    gap: 0.5rem;
}
.stRadio label {
    color: var(--text-main) !important;
}

/* ── File uploader ── */
.stFileUploader > div {
    background: var(--midnight-2) !important;
    border: 1px dashed var(--lavender-3) !important;
    border-radius: 12px !important;
}

/* ── Alerts ── */
.stSuccess {
    background: rgba(74, 222, 128, 0.1) !important;
    border-left: 4px solid #4ade80 !important;
    border-radius: 10px !important;
    color: #d1fae5 !important;
}

.stError {
    background: rgba(255, 107, 107, 0.12) !important;
    border-left: 4px solid var(--coral) !important;
    border-radius: 10px !important;
    color: #ffe4e6 !important;
}

.stWarning {
    background: rgba(251, 146, 60, 0.12) !important;
    border-left: 4px solid var(--orange) !important;
    border-radius: 10px !important;
    color: #ffedd5 !important;
}

/* ── Labels / markdown ── */
label, .stMarkdown p, .stMarkdown li {
    color: var(--text-muted) !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Divider ── */
hr {
    border-color: var(--border) !important;
}

/* ── Metric widget ── */
[data-testid="metric-container"] {
    background: var(--midnight-2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}

[data-testid="metric-container"] label {
    color: var(--lavender-2) !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    font-family: 'Syne', sans-serif !important;
}

[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: var(--text-main) !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--midnight-2); }
::-webkit-scrollbar-thumb {
    background: linear-gradient(var(--lavender-3), var(--coral-2));
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
#  CARD HELPER
# ─────────────────────────────────────────
def card(content_fn, accent="lavender"):
    accent_map = {
        "lavender": "#7c3aed",
        "coral":    "#e11d48",
        "orange":   "#ea580c",
    }
    color = accent_map.get(accent, "#7c3aed")
    st.markdown(f"""
    <div style="
        background:#0d0b1a;
        border:1px solid #1e1a3a;
        border-top: 3px solid {color};
        border-radius:14px;
        padding:1.2rem 1.4rem;
        margin-bottom:1rem;
    ">
    """, unsafe_allow_html=True)
    content_fn()
    st.markdown("</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────
#  CHART STYLE
# ─────────────────────────────────────────
def style_fig(fig, ax):
    fig.patch.set_facecolor("#0d0b1a")
    ax.set_facecolor("#07060f")
    ax.tick_params(colors="#9ca3af", labelsize=9)
    ax.xaxis.label.set_color("#9ca3af")
    ax.yaxis.label.set_color("#9ca3af")
    for spine in ax.spines.values():
        spine.set_edgecolor("#1e1a3a")
    ax.title.set_color("#c4b5fd")


# ─────────────────────────────────────────
#  LOGIN
# ─────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("<h1>🎓 AI Career Assistant</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#9ca3af;margin-bottom:2rem;'>Your intelligent placement companion</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("""
        <div style="
            background:#0d0b1a;
            border:1px solid #1e1a3a;
            border-top:3px solid #7c3aed;
            border-radius:16px;
            padding:2rem 2rem 1.5rem;
        ">
            <p style="font-family:Syne,sans-serif;font-weight:700;font-size:1.1rem;
               color:#c4b5fd;margin-bottom:0.2rem;text-align:center;">
               🔐 Welcome Back
            </p>
            <p style="color:#6b7280;font-size:0.8rem;text-align:center;margin-bottom:1.2rem;">
               Sign in to your dashboard
            </p>
        </div>
        """, unsafe_allow_html=True)

        username = st.text_input("Username", placeholder="Enter username")
        password = st.text_input("Password", type="password", placeholder="Enter password")

        if st.button("Sign In →", use_container_width=True):
            if username == "admin" and password == "1234":
                st.session_state.logged_in = True
                st.success("Welcome back! Redirecting...")
                st.rerun()
            else:
                st.error("Invalid credentials. Please try again.")
    st.stop()


# ─────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────
st.markdown("<h1>🎓 AI Career Assistant</h1>", unsafe_allow_html=True)
st.markdown("""
<p style='text-align:center;color:#6b7280;font-size:0.88rem;margin-bottom:1.5rem;letter-spacing:0.04em;'>
SKILL ANALYSIS &nbsp;·&nbsp; INTERNSHIP MATCH &nbsp;·&nbsp; PLACEMENT PREDICTION &nbsp;·&nbsp; FRAUD DETECTION
</p>
<hr style='border-color:#1e1a3a;margin-bottom:2rem;'>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:1rem 0 0.5rem;'>
        <div style='width:52px;height:52px;border-radius:50%;
             background:linear-gradient(135deg,#7c3aed,#e11d48,#ea580c);
             display:flex;align-items:center;justify-content:center;
             font-size:1.3rem;margin:0 auto 0.6rem;'>🎓</div>
        <p style='font-family:Syne,sans-serif;font-weight:700;font-size:1rem;
           color:#c4b5fd;margin:0;'>Career AI</p>
        <p style='font-size:0.72rem;color:#4b5563;margin:0.1rem 0 1rem;'>Admin Dashboard</p>
    </div>
    <hr style='border-color:#1e1a3a;margin-bottom:1rem;'>
    """, unsafe_allow_html=True)

    st.markdown("**NAVIGATION**")
    menu = st.selectbox(
        "Choose Feature",
        ["Skill Gap Analyzer", "Internship Matcher", "Placement Predictor", "Fake Offer Detector"],
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Accent stat pills in sidebar
    st.markdown("""
    <div style='display:flex;flex-direction:column;gap:8px;margin-bottom:1.2rem;'>
        <div style='background:#13102a;border:1px solid #1e1a3a;border-radius:10px;
             padding:8px 12px;display:flex;justify-content:space-between;align-items:center;'>
            <span style='font-size:11px;color:#6b7280;'>Analyses done</span>
            <span style='font-size:13px;font-weight:600;color:#c4b5fd;font-family:Syne,sans-serif;'>248</span>
        </div>
        <div style='background:#13102a;border:1px solid #1e1a3a;border-radius:10px;
             padding:8px 12px;display:flex;justify-content:space-between;align-items:center;'>
            <span style='font-size:11px;color:#6b7280;'>Match rate</span>
            <span style='font-size:13px;font-weight:600;color:#fb923c;font-family:Syne,sans-serif;'>87%</span>
        </div>
        <div style='background:#13102a;border:1px solid #1e1a3a;border-radius:10px;
             padding:8px 12px;display:flex;justify-content:space-between;align-items:center;'>
            <span style='font-size:11px;color:#6b7280;'>Frauds caught</span>
            <span style='font-size:13px;font-weight:600;color:#ff6b6b;font-family:Syne,sans-serif;'>31</span>
        </div>
    </div>
    <hr style='border-color:#1e1a3a;'>
    """, unsafe_allow_html=True)

    if st.button("⎋  Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()


# ─────────────────────────────────────────
#  LOAD ROLES
# ─────────────────────────────────────────
def load_roles():
    BASE_DIR = os.path.dirname(__file__)
    file_path = os.path.join(BASE_DIR, "data", "roles.csv")
    df = pd.read_csv(file_path)
    return df["role"].dropna().unique().tolist()


# ─────────────────────────────────────────
#  SKILL INPUT
# ─────────────────────────────────────────
def get_skills_input():
    option = st.radio("Input method", ["Upload Resume", "Enter Manually"], horizontal=True)

    if option == "Upload Resume":
        uploaded_file = st.file_uploader(
            "Drop your resume here",
            type=["pdf", "docx", "png", "jpg", "jpeg"],
        )
        if uploaded_file:
            ftype = uploaded_file.type
            if "pdf" in ftype:
                text = extract_text(uploaded_file, "pdf")
            elif "word" in ftype:
                text = extract_text(uploaded_file, "docx")
            else:
                text = extract_text(uploaded_file, "image")
            skills = extract_skills(text)
            st.success(f"✓ Extracted {len(skills)} skills from resume")
            st.markdown(
                " ".join([
                    f"<span style='background:#13102a;border:1px solid #7c3aed;"
                    f"border-radius:20px;padding:3px 10px;font-size:12px;"
                    f"color:#c4b5fd;margin:2px;display:inline-block;'>{s}</span>"
                    for s in skills
                ]),
                unsafe_allow_html=True,
            )
            return skills
    else:
        manual = st.text_input("Skills (comma separated)", placeholder="e.g. Python, SQL, React, Docker")
        if manual:
            return [s.strip().lower() for s in manual.split(",")]
    return []


# ═══════════════════════════════════════════
#  SKILL GAP ANALYZER
# ═══════════════════════════════════════════
if menu == "Skill Gap Analyzer":
    st.markdown("## 🔍 Skill Gap Analyzer")
    st.markdown("<p style='color:#6b7280;margin-bottom:1.5rem;'>Compare your skills against a target role and identify gaps.</p>", unsafe_allow_html=True)

    col_left, col_right = st.columns([1.2, 1])

    with col_left:
        skills = get_skills_input()
        roles = load_roles()
        role = st.selectbox("Target Role", roles)
        analyze = st.button("Analyze Skills →")

    if analyze:
        if skills:
            matched, missing = skill_gap_analyzer(skills, role)

            # Metrics row
            m1, m2, m3 = st.columns(3)
            m1.metric("Matched", len(matched))
            m2.metric("Missing", len(missing))
            m3.metric("Coverage", f"{round(len(matched)/(len(matched)+len(missing))*100) if matched or missing else 0}%")

            st.markdown("<br>", unsafe_allow_html=True)
            c1, c2 = st.columns(2)

            with c1:
                st.markdown("""
                <div style='background:#0d0b1a;border:1px solid #1e1a3a;border-top:3px solid #7c3aed;
                     border-radius:14px;padding:1.2rem 1.4rem;'>
                  <p style='font-family:Syne,sans-serif;font-size:0.75rem;letter-spacing:0.07em;
                     color:#a78bfa;text-transform:uppercase;margin-bottom:0.8rem;'>✓ Matched Skills</p>
                """, unsafe_allow_html=True)
                for s in matched:
                    st.markdown(f"<span style='background:#13102a;border:1px solid #7c3aed;border-radius:20px;padding:3px 10px;font-size:12px;color:#c4b5fd;margin:2px;display:inline-block;'>✓ {s}</span>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

            with c2:
                st.markdown("""
                <div style='background:#0d0b1a;border:1px solid #1e1a3a;border-top:3px solid #e11d48;
                     border-radius:14px;padding:1.2rem 1.4rem;'>
                  <p style='font-family:Syne,sans-serif;font-size:0.75rem;letter-spacing:0.07em;
                     color:#fb7185;text-transform:uppercase;margin-bottom:0.8rem;'>✗ Missing Skills</p>
                """, unsafe_allow_html=True)
                for s in missing:
                    st.markdown(f"<span style='background:#1a0a10;border:1px solid #9f1239;border-radius:20px;padding:3px 10px;font-size:12px;color:#fca5a5;margin:2px;display:inline-block;'>✗ {s}</span>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

            # Chart
            st.markdown("<br>", unsafe_allow_html=True)
            fig, ax = plt.subplots(figsize=(7, 3))
            bars = ax.bar(
                ["Matched", "Missing"],
                [len(matched), len(missing)],
                color=["#7c3aed", "#e11d48"],
                width=0.4,
                edgecolor="none",
            )
            ax.bar_label(bars, fmt="%d", color="#c4b5fd", fontsize=11, padding=4)
            ax.set_title(f"Skill Coverage — {role}", fontsize=11, pad=12)
            style_fig(fig, ax)
            st.pyplot(fig)
        else:
            st.error("Please provide your skills first.")


# ═══════════════════════════════════════════
#  INTERNSHIP MATCHER
# ═══════════════════════════════════════════
elif menu == "Internship Matcher":
    st.markdown("## 💼 Internship Matcher")
    st.markdown("<p style='color:#6b7280;margin-bottom:1.5rem;'>Find internships that match your skillset.</p>", unsafe_allow_html=True)

    skills = get_skills_input()

    if st.button("Find Matching Internships →"):
        if skills:
            results = internship_matcher(skills)
            if results:
                st.markdown(f"<p style='color:#a78bfa;font-size:0.85rem;margin:0.5rem 0 1.2rem;'>Found <b style='color:#c4b5fd;'>{len(results)}</b> matches for your profile</p>", unsafe_allow_html=True)

                for i, r in enumerate(results):
                    accent_colors = ["#7c3aed", "#e11d48", "#ea580c", "#7c3aed"]
                    ac = accent_colors[i % len(accent_colors)]
                    bar_pct = r['match']
                    st.markdown(f"""
                    <div style='background:#0d0b1a;border:1px solid #1e1a3a;border-left:4px solid {ac};
                         border-radius:12px;padding:1rem 1.2rem;margin-bottom:0.8rem;'>
                        <div style='display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:0.6rem;'>
                            <div>
                                <p style='font-family:Syne,sans-serif;font-weight:700;font-size:1rem;
                                   color:#f5f3ff;margin:0;'>{r['company']}</p>
                                <p style='color:#6b7280;font-size:0.82rem;margin:0.1rem 0 0;'>{r['role']}</p>
                            </div>
                            <div style='text-align:right;'>
                                <p style='font-family:Syne,sans-serif;font-weight:700;font-size:1.1rem;
                                   color:{ac};margin:0;'>{r['match']}%</p>
                                <p style='color:#6b7280;font-size:0.75rem;margin:0;'>match</p>
                            </div>
                        </div>
                        <div style='background:#07060f;border-radius:20px;height:5px;overflow:hidden;'>
                            <div style='width:{bar_pct}%;height:100%;background:linear-gradient(90deg,{ac},#fb923c);border-radius:20px;'></div>
                        </div>
                        <p style='color:#9ca3af;font-size:0.8rem;margin:0.5rem 0 0;'>Stipend: <span style='color:#fb923c;font-weight:500;'>{r['stipend']}</span></p>
                    </div>
                    """, unsafe_allow_html=True)

                # Chart
                fig, ax = plt.subplots(figsize=(7, max(3, len(results) * 0.6)))
                colors = ["#7c3aed", "#e11d48", "#ea580c", "#a78bfa", "#fb923c"]
                bars = ax.barh(
                    [r["company"] for r in results],
                    [r["match"] for r in results],
                    color=[colors[i % len(colors)] for i in range(len(results))],
                    edgecolor="none",
                    height=0.5,
                )
                ax.bar_label(bars, fmt="%d%%", color="#c4b5fd", fontsize=9, padding=4)
                ax.set_title("Internship Match Scores", fontsize=11, pad=10)
                ax.set_xlim(0, 115)
                style_fig(fig, ax)
                st.pyplot(fig)
            else:
                st.warning("No matching internships found. Try adding more skills.")
        else:
            st.error("Please provide your skills first.")


# ═══════════════════════════════════════════
#  PLACEMENT PREDICTOR
# ═══════════════════════════════════════════
elif menu == "Placement Predictor":
    st.markdown("## 📊 Placement Predictor")
    st.markdown("<p style='color:#6b7280;margin-bottom:1.5rem;'>Predict your placement probability based on your academic and project profile.</p>", unsafe_allow_html=True)

    col_a, col_b = st.columns([1.3, 1])
    with col_a:
        skills = get_skills_input()

    with col_b:
        st.markdown("<br>", unsafe_allow_html=True)
        cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.1, value=7.5)
        projects = st.number_input("Number of Projects", min_value=0, max_value=20, step=1, value=3)

    if st.button("Predict Placement →"):
        if skills:
            prob = predict_placement(len(skills), cgpa, projects)

            # Big probability display
            prob_color = "#4ade80" if prob >= 75 else ("#fb923c" if prob >= 50 else "#ff6b6b")
            st.markdown(f"""
            <div style='background:#0d0b1a;border:1px solid #1e1a3a;border-radius:16px;
                 padding:2rem;text-align:center;margin:1rem 0;'>
                <p style='font-family:Syne,sans-serif;font-size:0.75rem;letter-spacing:0.1em;
                   color:#6b7280;text-transform:uppercase;margin-bottom:0.5rem;'>Placement Probability</p>
                <p style='font-family:Syne,sans-serif;font-size:3.5rem;font-weight:800;
                   color:{prob_color};margin:0;line-height:1;'>{prob}%</p>
                <div style='background:#07060f;border-radius:20px;height:8px;overflow:hidden;margin:1rem auto;max-width:300px;'>
                    <div style='width:{prob}%;height:100%;background:linear-gradient(90deg,#7c3aed,#e11d48,#ea580c);
                         border-radius:20px;transition:width 0.8s ease;'></div>
                </div>
                <p style='color:#9ca3af;font-size:0.85rem;'>
                    Based on {len(skills)} skills · CGPA {cgpa} · {projects} projects
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Donut-style chart
            fig, ax = plt.subplots(figsize=(5, 3.5))
            wedge_colors = ["#7c3aed", "#1e1a3a"]
            ax.pie(
                [prob, 100 - prob],
                colors=wedge_colors,
                startangle=90,
                wedgeprops=dict(width=0.42, edgecolor="#07060f"),
            )
            ax.text(0, 0, f"{prob}%", ha="center", va="center",
                    fontsize=18, fontweight="bold", color="#c4b5fd",
                    fontfamily="sans-serif")
            ax.set_title("Placement Chance", fontsize=11, pad=10, color="#c4b5fd")
            fig.patch.set_facecolor("#0d0b1a")
            st.pyplot(fig)
        else:
            st.error("Please provide your skills first.")


# ═══════════════════════════════════════════
#  FAKE OFFER DETECTOR
# ═══════════════════════════════════════════
elif menu == "Fake Offer Detector":
    st.markdown("## ⚠️ Fake Internship Detector")
    st.markdown("<p style='color:#6b7280;margin-bottom:1.5rem;'>Paste a suspicious internship offer message and let AI analyse it.</p>", unsafe_allow_html=True)

    text = st.text_area(
        "Paste internship offer message here",
        height=180,
        placeholder="Paste the full internship offer / message you received...",
    )

    if st.button("Analyse for Fraud →"):
        if text.strip():
            result = fake_offer_detector(text)

            # Colour-code the verdict card
            is_fake    = "Fake" in result["verdict"]
            is_suspect = "Suspicious" in result["verdict"]
            border_color = "#e11d48" if is_fake else ("#fb923c" if is_suspect else "#4ade80")
            text_color   = "#fca5a5" if is_fake else ("#fed7aa" if is_suspect else "#d1fae5")

            st.markdown(f"""
            <div style='background:#0d0b1a;border:1px solid #2d1208;border-left:4px solid {border_color};
                 border-radius:12px;padding:1.2rem 1.4rem;margin-top:1rem;'>
                <p style='font-family:Syne,sans-serif;font-size:0.75rem;letter-spacing:0.07em;
                   color:#fb7185;text-transform:uppercase;margin-bottom:0.5rem;'>🔍 Analysis Result</p>
                <p style='color:{text_color};font-size:1.05rem;font-weight:600;margin:0 0 0.4rem;'>
                    {result["verdict"]}
                </p>
                <p style='color:#9ca3af;font-size:0.82rem;margin:0;'>
                    Risk Score: <strong style='color:{border_color};'>{result["score"]}</strong>
                    &nbsp;·&nbsp; Confidence: <strong style='color:#c4b5fd;'>{result["confidence"]}</strong>
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Show matched red flags if any
            if result["matched_flags"]:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown(
                    "<p style='font-family:Syne,sans-serif;font-size:0.75rem;"
                    "letter-spacing:0.07em;color:#a78bfa;text-transform:uppercase;"
                    "margin-bottom:0.5rem;'>🚩 Matched Red Flags</p>",
                    unsafe_allow_html=True,
                )
                for flag in result["matched_flags"]:
                    flag_color = "#fca5a5" if "[HIGH]" in flag else (
                        "#fed7aa" if "[MEDIUM]" in flag else "#d1d5db"
                    )
                    st.markdown(
                        f"<span style='background:#13102a;border:1px solid #3b1f1f;"
                        f"border-radius:20px;padding:3px 10px;font-size:12px;"
                        f"color:{flag_color};margin:2px;display:inline-block;'>{flag}</span>",
                        unsafe_allow_html=True,
                    )
        else:
            st.error("Please paste a message to analyse.")