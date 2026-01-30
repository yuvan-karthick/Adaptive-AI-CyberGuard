import streamlit as st
import random
import plotly.graph_objects as go

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Adaptive AI CyberGuard",
    page_icon="🛡️",
    layout="centered"
)

# -----------------------------
# TITLE
# -----------------------------
st.markdown(
    """
    <h1 style='text-align: center;'>🛡️ Adaptive AI CyberGuard</h1>
    <p style='text-align: center; font-size:18px;'>
        Phishing & Malware Risk Detection Demo
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# URL INPUT
# -----------------------------
st.subheader("🔍 URL Phishing Scan")

url = st.text_input(
    "Enter a website URL to analyze",
    placeholder="https://example.com"
)

scan_btn = st.button("Scan URL")

# -----------------------------
# PHISHING SCORE SIMULATION
# -----------------------------
def get_safety_score(url):
    return random.randint(0, 100)

# -----------------------------
# GAUGE FUNCTION
# -----------------------------
def safety_gauge(score):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": "Safety Score"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "darkblue"},
            "steps": [
                {"range": [0, 33], "color": "#ff4b4b"},
                {"range": [33, 70], "color": "#f7c948"},
                {"range": [70, 100], "color": "#2ecc71"}
            ],
            "threshold": {
                "line": {"color": "black", "width": 4},
                "thickness": 0.75,
                "value": score
            }
        }
    ))
    fig.update_layout(height=350)
    return fig

# -----------------------------
# RESULT DISPLAY
# -----------------------------
if scan_btn and url:

    score = get_safety_score(url)

    # Risk Classification
    if score <= 33:
        risk = "HIGH RISK"
        color = "#ff4b4b"
    elif score <= 70:
        risk = "MEDIUM RISK"
        color = "#f7c948"
    else:
        risk = "SAFE"
        color = "#2ecc71"

    st.markdown("### 🧠 Scan Result")

    # Score Card
    st.markdown(
        f"""
        <div style="
            background-color:{color};
            padding:25px;
            border-radius:12px;
            text-align:center;
            color:black;
            font-size:20px;
            font-weight:bold;">
            Safety Score: {score}/100 <br>
            Risk Level: {risk}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 📊 Safety Meter")

    # ✅ THIS LINE WAS MISSING
    st.plotly_chart(safety_gauge(score), use_container_width=True)

    st.info(
        """
        🔴 0–33 : Highly Risky (Likely Phishing)  
        🟡 34–70 : Suspicious (Needs Caution)  
        🟢 71–100 : Safe to Open
        """
    )
