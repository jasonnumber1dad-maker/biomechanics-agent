import os
import streamlit as st

CUSTOM_CSS = """
<style>
.stApp {
    background:
        radial-gradient(circle at top left, rgba(99,102,241,.25) 0%, transparent 35%),
        radial-gradient(circle at top right, rgba(34,211,238,.20) 0%, transparent 35%),
        linear-gradient(135deg, #050816, #0b1024, #111827);
    color: #f8fafc !important;
}
#MainMenu, footer, header {visibility: hidden;}
.block-container {max-width: 1200px; padding-top: 2rem;}
img {filter: drop-shadow(0px 0px 20px rgba(0,255,255,.35));}
h1, h2, h3, p, span, label {color: #f8fafc !important;}
h1 {text-align: center; font-size: 3rem !important; text-shadow: 0px 0px 12px rgba(0,255,255,.55);}
[data-testid="stMetric"] {
    background: rgba(17,24,39,.85);
    border: 1px solid rgba(34,211,238,.35);
    border-radius: 18px;
    padding: 16px;
}
[data-testid="stMetricLabel"] p {color: #67e8f9 !important; font-weight: 600 !important;}
[data-testid="stMetricValue"] div {color: #ffffff !important; font-weight: 700 !important;}
[data-testid="stRadio"] > div {
    background: rgba(17,24,39,.85);
    border: 1px solid rgba(34,211,238,.35);
    border-radius: 14px;
    padding: 12px 20px;
}
[data-testid="stFileUploader"] {
    border: 2px dashed #22d3ee;
    border-radius: 20px;
    padding: 20px;
    background: rgba(17,24,39,.80);
}
[data-testid="stFileUploader"] label p {color: #67e8f9 !important; font-weight: 600 !important;}
[data-testid="stFileUploaderDropzone"] {background-color: rgba(30, 41, 59, 0.85) !important;}
[data-testid="stFileUploaderDropzone"] small {color: #cbd5e1 !important;}
[data-testid="stFileUploaderDropzone"] button {
    background-color: #06b6d4 !important;
    color: #050816 !important;
    font-weight: 700 !important;
}
.stButton > button, .stDownloadButton > button {
    width: 100%;
    background: linear-gradient(90deg, #06b6d4, #6366f1);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    padding: 0.75rem;
}
[data-testid="stAlert"] {
    border-radius: 16px;
    background-color: rgba(17, 24, 39, 0.90) !important;
    border: 1px solid rgba(34, 211, 238, 0.35) !important;
}
[data-testid="stAlert"] p {color: #f8fafc !important; font-weight: 600 !important;}
</style>
"""

def generate_ai_coach_feedback(results: dict) -> str:
    api_key = None
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        pass
    api_key = api_key or os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "AI Coach is ready! Add GEMINI_API_KEY in Streamlit Cloud Secrets to unlock personalized drill plans."

    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        prompt = (
            f"You are an elite fastpitch softball biomechanics coach. Analyze these {results.get('mode')} metrics "
            f"and provide 3 concise coaching cues and 1 specific drill: "
            f"Rating: {results.get('rating')} ({results.get('score')}/100), "
            f"Elbow: {results.get('elbow_angle')} deg, Knee: {results.get('knee_angle')} deg, "
            f"Hip: {results.get('hip_angle')} deg, Shoulder Tilt: {results.get('shoulder_tilt')} deg, "
            f"Hip Tilt: {results.get('hip_tilt')} deg, Stride: {results.get('stride_length')}%, "
            f"Notes: {', '.join(results.get('recommendations', []))}."
        )
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text
    except Exception as e:
        return f"AI Coach unavailable right now ({e}). Check your GEMINI_API_KEY in Streamlit Secrets."

def format_report_text(results: dict, ai_feedback: str) -> str:
    vinfo = results.get("video_info", {})
    recs = "\n".join(f"- {r}" for r in results.get("recommendations", []))
    return (
        f"FASTPITCHIQ BIOMECHANICS REPORT\n"
        f"Mode: {results.get('mode')} | Score: {results.get('score')}/100 | Rating: {results.get('rating')}\n"
        f"Tracked Side: {results.get('dominant_side')} ({results.get('detected_frames')} frames)\n"
        f"Video: {vinfo.get('duration')}s @ {vinfo.get('fps')} FPS\n\n"
        f"METRICS:\n"
        f"- Elbow: {results.get('elbow_angle')} deg | Knee: {results.get('knee_angle')} deg | Hip: {results.get('hip_angle')} deg\n"
        f"- Shoulder Tilt: {results.get('shoulder_tilt')} deg | Hip Tilt: {results.get('hip_tilt')} deg | Stride: {results.get('stride_length')}%\n\n"
        f"RECOMMENDATIONS:\n{recs}\n\n"
        f"AI COACH:\n{ai_feedback}\n"
    )
