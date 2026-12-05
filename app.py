import os
import tempfile
import streamlit as st
from pose_detector import analyze_video

st.set_page_config(
    page_title="FastpitchIQ",
    page_icon="Designer (8).png",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS (DARK MODE CONTRAST FIXED)
# --------------------------------------------------

st.markdown("""
<style>
/* Background */
.stApp {
    background:
        radial-gradient(circle at top left, rgba(99,102,241,.25) 0%, transparent 35%),
        radial-gradient(circle at top right, rgba(34,211,238,.20) 0%, transparent 35%),
        linear-gradient(135deg, #050816, #0b1024, #111827);
    color: #f8fafc !important;
}

/* Hide Streamlit branding */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Layout */
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

/* Logo glow */
img {
    filter:
        drop-shadow(0px 0px 20px rgba(0,255,255,.35))
        drop-shadow(0px 0px 40px rgba(124,58,237,.25));
}

/* Headings */
h1, h2, h3, p, span, label {
    color: #f8fafc !important;
}

h1 {
    text-align: center;
    font-size: 3rem !important;
    text-shadow: 0px 0px 12px rgba(0,255,255,.55);
}

/* Metric cards & labels (Fixes invisible headers/values) */
[data-testid="stMetric"] {
    background: rgba(17,24,39,.85);
    border: 1px solid rgba(34,211,238,.35);
    border-radius: 18px;
    padding: 16px;
    box-shadow: 0px 0px 18px rgba(34,211,238,.12);
}

[data-testid="stMetricLabel"] p {
    color: #67e8f9 !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
}

[data-testid="stMetricValue"] div {
    color: #ffffff !important;
    font-weight: 700 !important;
}

/* Upload area & label */
[data-testid="stFileUploader"] {
    border: 2px dashed #22d3ee;
    border-radius: 20px;
    padding: 20px;
    background: rgba(17,24,39,.80);
}

[data-testid="stFileUploader"] label p {
    color: #67e8f9 !important;
    font-size: 1.05rem !important;
    font-weight: 600 !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: rgba(30, 41, 59, 0.85) !important;
    color: #f8fafc !important;
}

[data-testid="stFileUploaderDropzone"] small {
    color: #cbd5e1 !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background-color: #06b6d4 !important;
    color: #050816 !important;
    font-weight: 700 !important;
    border: none !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #06b6d4, #6366f1);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    padding: 0.75rem;
}

.stButton > button:hover {
    transform: scale(1.02);
}

/* Status cards (Fixes low contrast inside st.success / st.warning / st.info) */
[data-testid="stAlert"] {
    border-radius: 16px;
    background-color: rgba(17, 24, 39, 0.90) !important;
    border: 1px solid rgba(34, 211, 238, 0.35) !important;
}

[data-testid="stAlert"] p {
    color: #f8fafc !important;
    font-weight: 600 !important;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# AI COACH HELPER
# --------------------------------------------------

def generate_ai_coach_feedback(results: dict) -> str:
    """Generates personalized softball coaching feedback using Gemini if configured."""
    api_key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        return (
            "AI Coach is ready to activate! Add `GEMINI_API_KEY = \"your-key\"` in your "
            "Streamlit Cloud Secrets to unlock personalized drill plans."
        )

    try:
        from google import genai

        client = genai.Client(api_key=api_key)
        prompt = f"""
        You are an elite fastpitch softball biomechanics coach.
        Analyze these player metrics and provide 3 short, actionable coaching cues and 1 specific drill:
        - Analysis Type: {results.get('rating', 'N/A')}
        - Overall Score: {results.get('score', 'N/A')}
        - Elbow Angle: {results.get('elbow_angle', 'N/A')}°
        - Knee Angle: {results.get('knee_angle', 'N/A')}°
        - Hip Angle: {results.get('hip_angle', 'N/A')}°
        - Automated Notes: {', '.join(results.get('recommendations', []))}
        Keep it encouraging, clear, and concise.
        """
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"AI Coach unavailable right now ({e}). Check your GEMINI_API_KEY and requirements.txt."


# --------------------------------------------------
# HEADER
# --------------------------------------------------

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image("Designer (8).png", width=325)

st.markdown("<h1>FastpitchIQ</h1>", unsafe_allow_html=True)

st.markdown(
    """
    <div style="
        text-align:center;
        font-size:22px;
        font-weight:600;
        color:#67e8f9;
        margin-bottom:25px;
    ">
        AI-Powered Biomechanics Analysis for Fastpitch Softball
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# HERO CARD
# --------------------------------------------------

st.markdown(
    """
    <div style="
        background:rgba(17,24,39,.80);
        border:1px solid rgba(34,211,238,.25);
        border-radius:20px;
        padding:25px;
        margin-bottom:25px;
        text-align:center;
        color:#f8fafc;
    ">
        <h3 style="color:#67e8f9 !important;">Upload Your Video</h3>
        Receive:<br><br>
        ✅ Mechanics Analysis<br>
        ✅ Performance Scoring<br>
        ✅ Technique Feedback<br>
        ✅ AI Coaching Recommendations
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# CAPABILITIES
# --------------------------------------------------

st.markdown("## Platform Capabilities")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Pitching", "Ready")
c2.metric("Hitting", "Ready")
c3.metric("Reports", "Active")
c4.metric("AI Coach", "Active")

st.divider()

# --------------------------------------------------
# UPLOADER & ANALYSIS
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Softball Video",
    type=["mp4", "mov", "avi"]
)

if uploaded_file is not None:
    st.video(uploaded_file.getvalue())

    if st.button("Analyze Video", type="primary"):
        temp_path = None
        try:
            suffix = os.path.splitext(uploaded_file.name)[1] or ".mp4"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                temp_path = tmp_file.name

            with st.spinner("Analyzing video biomechanics..."):
                results = analyze_video(temp_path)

            st.success(results.get("status", "Analysis Complete"))

            st.markdown("## Analysis Results")
            metric1, metric2, metric3 = st.columns(3)
            metric1.metric("Elbow Angle", f"{results['elbow_angle']}°")
            metric2.metric("Knee Angle", f"{results['knee_angle']}°")
            metric3.metric("Hip Angle", f"{results['hip_angle']}°")

            st.markdown("## Biomechanics Report")
            report1, report2 = st.columns(2)
            report1.metric("Overall Score", results["score"])
            report2.metric("Analysis Type", results["rating"])

            st.markdown("## Technique Recommendations")
            for recommendation in results.get("recommendations", []):
                st.info(recommendation)

            st.markdown("## AI Coach Feedback")
            with st.spinner("Generating personalized coaching cues..."):
                ai_feedback = generate_ai_coach_feedback(results)
            st.success(ai_feedback)

        except Exception as error:
            st.error(f"Analysis failed: {error}")
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

# --------------------------------------------------
# STATUS
# --------------------------------------------------

st.divider()
st.markdown("## Platform Status")

s1, s2, s3 = st.columns(3)
with s1:
    st.success("✅ Upload System Online")
with s2:
    st.success("✅ Video Processing Online")
with s3:
    st.success("✅ Reporting System Online")

s4, s5, s6 = st.columns(3)
with s4:
    st.warning("⚡ Pose Detection Ready")
with s5:
    st.warning("⚡ MediaPipe Loaded")
with s6:
    st.warning("⚡ OpenCV Active")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()
st.markdown(
    """
    <div style="
        text-align:center;
        color:#9ca3af;
        padding:15px;
    ">
        FastpitchIQ™<br>
        AI-Powered Softball Biomechanics Analysis
        <br><br>
        © Jason Number 1 Dad Maker
    </div>
    """,
    unsafe_allow_html=True
)
