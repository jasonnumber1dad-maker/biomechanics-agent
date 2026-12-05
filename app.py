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
.stApp {
    background:
        radial-gradient(circle at top left, rgba(99,102,241,.25) 0%, transparent 35%),
        radial-gradient(circle at top right, rgba(34,211,238,.20) 0%, transparent 35%),
        linear-gradient(135deg, #050816, #0b1024, #111827);
    color: #f8fafc !important;
}

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

img {
    filter:
        drop-shadow(0px 0px 20px rgba(0,255,255,.35))
        drop-shadow(0px 0px 40px rgba(124,58,237,.25));
}

h1, h2, h3, p, span, label {
    color: #f8fafc !important;
}

h1 {
    text-align: center;
    font-size: 3rem !important;
    text-shadow: 0px 0px 12px rgba(0,255,255,.55);
}

/* Metric cards & labels */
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

/* Radio selector styling */
[data-testid="stRadio"] > div {
    background: rgba(17,24,39,.85);
    border: 1px solid rgba(34,211,238,.35);
    border-radius: 14px;
    padding: 12px 20px;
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

/* Buttons & Download buttons */
.stButton > button, .stDownloadButton > button {
    width: 100%;
    background: linear-gradient(90deg, #06b6d4, #6366f1);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    padding: 0.75rem;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    transform: scale(1.02);
}

/* Status cards */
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
# AI COACH & REPORT HELPERS
# --------------------------------------------------

def generate_ai_coach_feedback(results: dict) -> str:
    """Generates personalized softball coaching feedback using Gemini if configured."""
    api_key = None
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        pass
    api_key = api_key or os.getenv("GEMINI_API_KEY")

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
        Analyze these {results.get('mode', 'Softball')} metrics and provide 3 short, actionable coaching cues and 1 specific drill:
        - Mode & Rating: {results.get('rating', 'N/A')}
        - Overall Score: {results.get('score', 'N/A')}/100
        - Elbow Angle: {results.get('elbow_angle', 'N/A')}°
        - Knee Angle: {results.get('knee_angle', 'N/A')}°
        - Hip Angle: {results.get('hip_angle', 'N/A')}°
        - Shoulder Tilt: {results.get('shoulder_tilt', 'N/A')}°
        - Hip Tilt: {results.get('hip_tilt', 'N/A')}°
        - Max Stride Length: {results.get('stride_length', 'N/A')}%
        - Automated Notes: {', '.join(results.get('recommendations', []))}
        Keep it encouraging, clear, and concise.
        """
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"AI Coach unavailable right now ({e}). Check your GEMINI_API_KEY in Streamlit Secrets."


def format_report_text(results: dict, ai_feedback: str) -> str:
    """Formats a downloadable biomechanics report."""
    vinfo = results.get("video_info", {})
    recs = "\n".join(f"- {r}" for r in results.get("recommendations", []))
    return f"""FASTPITCHIQ™ BIOMECHANICS REPORT
=========================================
Analysis Mode : {results.get('mode')}
Overall Score : {results.get('score')} / 100
Rating        : {results.get('rating')}
Tracked Side  : {results.get('dominant_side')} ({results.get('detected_frames')} frames analyzed)
Video Info    : {vinfo.get('duration')}s | {vinfo.get('fps')} FPS | {vinfo.get('width')}x{vinfo.get('height')}

JOINT & POSTURE METRICS
-----------------------------------------
- Elbow Angle   : {results.get('elbow_angle')}°
- Knee Angle    : {results.get('knee_angle')}°
- Hip Angle     : {results.get('hip_angle')}°
- Shoulder Tilt : {results.get('shoulder_tilt')}°
- Hip Tilt      : {results.get('hip_tilt')}°
- Stride Length : {results.get('stride_length')}%

TECHNIQUE RECOMMENDATIONS
-----------------------------------------
{recs}

AI COACH FEEDBACK
-----------------------------------------
{ai_feedback}
"""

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
# MODE SELECTOR & UPLOADER
# --------------------------------------------------

st.markdown("## Select Analysis Mode & Upload Video")

analysis_mode = st.radio(
    "Choose Softball Skill to Analyze:",
    options=["Pitching", "Hitting"],
    horizontal=True
)

uploaded_file = st.file_uploader(
    "Upload Softball Video",
    type=["mp4", "mov", "avi"]
)

if uploaded_file is not None:
    st.video(uploaded_file.getvalue())

    if st.button(f"Analyze {analysis_mode} Video", type="primary"):
        temp_path = None
        try:
            suffix = os.path.splitext(uploaded_file.name)[1] or ".mp4"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                temp_path = tmp_file.name

            with st.spinner(f"Running MediaPipe pose detection for {analysis_mode.lower()}..."):
                results = analyze_video(temp_path, mode=analysis_mode)

            st.success(results["status"])

            # Video Metadata Bar
            vinfo = results.get("video_info", {})
            st.markdown("## Video Telemetry")
            v1, v2, v3, v4 = st.columns(4)
            v1.metric("Duration", f"{vinfo.get('duration', 0)}s")
            v2.metric("Frame Rate", f"{vinfo.get('fps', 0)} FPS")
            v3.metric("Total Frames", f"{vinfo.get('frames', 0)}")
            v4.metric("Analyzed Frames", f"{results.get('detected_frames', 0)}")

            # Primary Joint Angles
            st.markdown("## Joint Angle Measurements")
            m1, m2, m3 = st.columns(3)
            m1.metric("Elbow Angle", f"{results['elbow_angle']}°")
            m2.metric("Knee Angle", f"{results['knee_angle']}°")
            m3.metric("Hip Angle", f"{results['hip_angle']}°")

            # Posture & Stride Metrics
            p1, p2, p3 = st.columns(3)
            p1.metric("Shoulder Tilt", f"{results['shoulder_tilt']}°")
            p2.metric("Hip Tilt", f"{results['hip_tilt']}°")
            p3.metric("Stride Length", f"{results['stride_length']}%")

            # Score & Rating
