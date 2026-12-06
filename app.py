import streamlit as st
from detector import analyze_content, EXAMPLE_MESSAGES

st.set_page_config(page_title="AI Scam Shield", page_icon="🛡️", layout="wide")

# ==============================
# Session State Management
# ==============================

if "scam_input" not in st.session_state:
    st.session_state["scam_input"] = ""

if "analysis_result" not in st.session_state:
    st.session_state["analysis_result"] = None


def reset_analysis():
    st.session_state["analysis_result"] = None


def clear_input():
    st.session_state["scam_input"] = ""
    st.session_state["analysis_result"] = None
    st.session_state["sample_choice"] = "Choose an example"


def load_example():
    selected = st.session_state.get("sample_choice")

    if selected in EXAMPLE_MESSAGES:
        st.session_state["scam_input"] = EXAMPLE_MESSAGES[selected]
        st.session_state["analysis_result"] = None

st.markdown("""
<style>
:root {
    --ink: #f1f5f9;
    --muted: #94a3b8;
    --accent: #2dd4bf;
    --border: #263b53;
}

/* Application background */

.stApp {
    background:
        radial-gradient(
            ellipse at 10% 0%,
            #142d48 0%,
            #0b1525 40%,
            #060c16 100%
        );
    color: var(--ink);
}

.block-container {
    max-width: 1360px;
    padding-top: 3rem;
    padding-bottom: 2rem;
}

/* Header */

[data-testid="stHeader"] {
    background: #0b1525 !important;
}

[data-testid="stHeader"] button {
    color: #f1f5f9 !important;
}

/* Hero section */

.hero {
    position: relative;
    overflow: hidden;
    padding: 2rem 2.3rem;
    border: 1px solid #29465d;
    border-radius: 24px;
    background: linear-gradient(
        120deg,
        #142c47,
        #101e32,
        #0b1727
    );
    margin-bottom: 1.8rem;
    box-shadow: 0 12px 40px rgba(0,0,0,.25);
}

.hero h1 {
    font-size: 2.8rem;
    font-weight: 800;
    letter-spacing: -1px;
    margin: 0;
    color: #ffffff;
}

.hero p {
    color: #b7c9dc;
    font-size: 1rem;
    line-height: 1.7;
    margin-top: .6rem;
}

/* Typography */

.stApp h2,
.stApp h3,
.stApp h4 {
    color: #f1f5f9;
}

.small-muted {
    color: #94a3b8;
    font-size: .85rem;
    font-weight: 600;
    letter-spacing: 1px;
}

/* Cards */

.panel {
    padding: 1.4rem;
    border: 1px solid #294057;
    border-radius: 18px;
    background: linear-gradient(
        145deg,
        #132238,
        #0d192a
    );
    box-shadow: 0 8px 24px rgba(0,0,0,.18);
}

.panel p {
    color: #e2e8f0;
    line-height: 1.7;
}

/* Risk score */

.metric {
    font-size: 3.2rem;
    font-weight: 800;
    line-height: 1.2;
    margin: .5rem 0;
}

/* Input textarea */

[data-testid="stTextArea"] textarea {
    background: #0d192b !important;
    color: #f1f5f9 !important;
    border: 1px solid #36506b !important;
    border-radius: 14px !important;
    font-size: 1rem;
    line-height: 1.7;
    padding: 1rem;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: #8496ad !important;
    opacity: 1 !important;
}

[data-testid="stTextArea"] textarea:focus {
    border-color: #2dd4bf !important;
}

/* Dropdown */

[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #132238 !important;
    color: #e2e8f0 !important;
    border-color: #36506b !important;
    border-radius: 10px !important;
}

/* Input labels */

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #e2e8f0 !important;
    font-weight: 600 !important;
}

/* Buttons */

.stButton > button {
    min-height: 3rem;
    border-radius: 12px;
    font-weight: 700;
    transition: all .2s ease;
}

/* Primary analyze button */

.stButton > button[kind="primary"] {
    background: linear-gradient(
        110deg,
        #0d9488,
        #0f766e
    ) !important;
    color: white !important;
    border: 1px solid #2dd4bf !important;
    box-shadow: 0 5px 20px rgba(13,148,136,.2);
}

.stButton > button[kind="primary"]:hover {
    background: #0f766e !important;
    border-color: #5eead4 !important;
}

/* Secondary buttons */

.stButton > button[kind="secondary"] {
    background: #1e293b !important;
    color: #ffffff !important;
    border: 1px solid #475569 !important;
}

.stButton > button[kind="secondary"]:hover {
    background: #334155 !important;
    border-color: #2dd4bf !important;
}

.stButton > button p {
    color: #ffffff !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0e1b2e,
        #091321
    ) !important;
    border-right: 1px solid #25364c;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h2 {
    color: #e2e8f0 !important;
}

/* Alerts */

[data-testid="stAlert"] {
    border: 1px solid #365274;
    border-radius: 12px;
}

[data-testid="stAlert"] p {
    color: #eaf1ff !important;
}

/* Captions */

[data-testid="stCaptionContainer"] p {
    color: #aabbd2 !important;
}

/* Expanders */

[data-testid="stExpander"] {
    border: 1px solid #294057;
    border-radius: 12px;
}

[data-testid="stExpander"] summary p {
    color: #e2e8f0 !important;
}

/* Mobile responsiveness */

@media (max-width: 768px) {
    .hero {
        padding: 1.4rem;
    }

    .hero h1 {
        font-size: 2rem;
    }

    .block-container {
        padding-top: 2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .metric {
        font-size: 2.5rem;
    }
}
/* Analysis Dashboard Upgrade */

.risk-ring {
    width: 155px;
    height: 155px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 15px auto;
}

.risk-ring-inner {
    width: 128px;
    height: 128px;
    background: #101c2d;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.risk-number {
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.1;
}

.risk-label {
    text-align: center;
    font-weight: 700;
    font-size: 1rem;
    margin-top: 12px;
}

.threat-card {
    background: #111f32;
    border: 1px solid #293e55;
    border-left: 4px solid #ffbf69;
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 12px;
}

.threat-title {
    color: #f1f5f9;
    font-weight: 700;
    margin-bottom: 6px;
}

.threat-detail {
    color: #b7c9dc;
    font-size: .92rem;
    line-height: 1.6;
}

.action-card {
    background: #112b30;
    border: 1px solid #235b5b;
    border-radius: 14px;
    padding: 18px;
    color: #d1fae5;
    line-height: 1.7;
}

.risk-bar {
    height: 10px;
    background: #26364a;
    border-radius: 20px;
    overflow: hidden;
    margin-top: 15px;
}

.risk-bar-fill {
    height: 100%;
    border-radius: 20px;
}
/* AI Transparency visibility fix */

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #b7c9dc !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #5eead4 !important;
    font-weight: 800 !important;
    font-size: 2.4rem !important;
}

[data-testid="stMetric"] {
    background: #111f32;
    border: 1px solid #294057;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #aabbd2 !important;
    opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)

# ==============================
# Premium Hero Section
# ==============================

st.markdown("""
<div class="hero">
<div style="color:#5eead4;font-weight:700;letter-spacing:2px;font-size:.78rem;margin-bottom:12px;">
● AI-POWERED DIGITAL SAFETY
</div>
<h1>🛡️ AI Scam Shield</h1>
<p>
Detect. Explain. Prevent.<br>
Your intelligent assistant for identifying suspicious messages, phishing links and digital fraud.
</p>
<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:20px;">
<span style="background:#134e4a;color:#99f6e4;padding:6px 14px;border-radius:20px;font-size:.8rem;">Hybrid AI Engine</span>
<span style="background:#1e3a5f;color:#bfdbfe;padding:6px 14px;border-radius:20px;font-size:.8rem;">Explainable Detection</span>
<span style="background:#243348;color:#e2e8f0;padding:6px 14px;border-radius:20px;font-size:.8rem;">No External AI API</span>
<span style="background:#422006;color:#fde68a;padding:6px 14px;border-radius:20px;font-size:.8rem;">🇮🇳 Built for India</span>
</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🛡️ Scam Shield")
    st.caption("A privacy-friendly demo. Your text is analyzed locally in this app.")
    st.caption("English interface • Hindi and English scam-pattern checks")
    st.divider()
    st.markdown("**What it checks**")
    st.write("• Phishing and suspicious links")
    st.write("• OTP / UPI / KYC pressure")
    st.write("• Fake jobs and prize offers")
    st.write("• Urgency and impersonation signals")
    st.divider()
    st.caption("Prototype: hybrid rules + local ML baseline. Not a guarantee of safety.")

left, right = st.columns([1.35, .85], gap="large")
with left:
    st.markdown("### Analyze suspicious content")

    kind = st.selectbox(
        "What are you checking?",
        ["Message / SMS", "Email", "Website URL", "Job / Offer", "Other"],
        key="content_type",
        on_change=reset_analysis
    )

    content = st.text_area(
        "Paste the message, email, offer or URL",
        height=210,
        placeholder="Example: Congratulations! You won ₹50,000. Share your OTP to claim...",
        help="Do not paste passwords, full card numbers, PINs or other private information.",
        key="scam_input",
        on_change=reset_analysis
    )

    c1, c2 = st.columns([1, 1])

    with c1:
        analyze = st.button(
            "🔍 Analyze threat",
            type="primary",
            use_container_width=True
        )

    with c2:
        st.button(
            "↺ Clear",
            use_container_width=True,
            on_click=clear_input
        )

    st.markdown("**Try a sample**")

    sample_choice = st.selectbox(
        "Load an example",
        ["Choose an example"] + list(EXAMPLE_MESSAGES.keys()),
        key="sample_choice"
    )

    if sample_choice != "Choose an example":
        st.code(
            EXAMPLE_MESSAGES[sample_choice],
            language=None
        )

        st.button(
            "Use this example",
            on_click=load_example,
            use_container_width=True
        )

   
with right:
    st.markdown("### Safety checklist")
    st.markdown("""
    <div class="panel">
      <p>🔐 Never share OTP, UPI PIN or passwords.</p>
      <p>🔗 Verify domains independently; don't trust a link just because it looks familiar.</p>
      <p>⏳ Urgency is a warning sign. Pause before paying.</p>
      <p>📞 Contact your bank using its official app or number.</p>
      <p>🇮🇳 In India, report cyber financial fraud at <b>1930</b> or <b>cybercrime.gov.in</b>.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("")
    st.info("This tool gives indicators, not a definitive verdict. Verify important claims through official channels.")

if analyze:
    if not content.strip():
        st.warning("Please paste some content to analyze.")
    else:
        st.session_state["analysis_result"] = analyze_content(content, kind)

result = st.session_state.get("analysis_result")

if result:
    from html import escape

    st.divider()
    st.markdown("## 🛡️ Threat Analysis Report")
    st.caption("Hybrid AI assessment and actionable safety guidance")

    score = max(0, min(100, int(result["risk_score"])))
    label = escape(str(result["label"]))

    if score >= 70:
        color = "#ff6b6b"
    elif score >= 40:
        color = "#ffbf69"
    else:
        color = "#5bd6a2"

    a, b, c = st.columns([1, 1.3, 1.3])

    with a:
        st.markdown(f"""
<div class="panel">
<div class="small-muted" style="text-align:center;">RISK SCORE</div>
<div class="risk-ring" style="background:conic-gradient({color} {score}%, #26364a 0);">
<div class="risk-ring-inner">
<div class="risk-number" style="color:{color};">{score}</div>
<div class="small-muted">OUT OF 100</div>
</div>
</div>
<div class="risk-label" style="color:{color};">{label}</div>
</div>
""", unsafe_allow_html=True)

    with b:
        st.markdown("#### Risk Assessment")
        st.markdown(f"""
<div class="panel">
<div>{escape(str(result["summary"]))}</div>
<div class="risk-bar">
<div class="risk-bar-fill" style="width:{score}%;background:{color};"></div>
</div>
</div>
""", unsafe_allow_html=True)

    with c:
        st.markdown("#### Recommended Action")
        st.markdown(f"""
<div class="action-card">
{escape(str(result["action"]))}
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.markdown("### 🚩 Detected Threat Signals")

    if result["signals"]:
        st.caption(f'{len(result["signals"])} warning signals identified')

        for signal in result["signals"]:
            st.markdown(f"""
<div class="threat-card">
<div class="threat-title">⚠ {escape(str(signal["title"]))}</div>
<div class="threat-detail">{escape(str(signal["detail"]))}</div>
</div>
""", unsafe_allow_html=True)

    else:
        st.success(
            "No strong known scam indicators were detected. "
            "This does not prove the content is safe."
        )

    st.divider()
    st.markdown("### 🧭 Your Safety Action Plan")

    for number, tip in enumerate(result["tips"], start=1):
        st.markdown(f"**{number}.** {tip}")

    st.divider()
    st.markdown("### 🧠 AI Transparency")

    ml_col, rule_col = st.columns(2)

    with ml_col:
        st.metric(
            "ML Baseline Estimate",
            f'{result["ml_probability"]}%'
        )
        st.caption("Machine learning scam-like estimate")

    with rule_col:
        st.metric(
            "Rule-Based Score",
            f'{result["rule_score"]}/100'
        )
        st.caption("Known scam-pattern assessment")

    with st.expander("How this assessment works"):
        st.write(
            "This system combines TF-IDF, Logistic Regression "
            "and transparent rule-based detection."
        )

        st.write(
            "The risk score is an indicative assessment, "
            "not a verified probability of fraud."
        )

        st.write(
            "The training dataset is illustrative and limited. "
            "This is a hackathon prototype, not a production "
            "cybersecurity system."
        )

    st.caption(
        "Privacy note: submitted content is not intentionally stored "
        "by this prototype. Hosting providers may process standard logs."
    )

st.divider()
st.markdown("<div style='text-align:center;color:#8293ad;font-size:.85rem'>AI Scam Shield • Hackathon MVP • Built for safer digital decisions</div>", unsafe_allow_html=True)
