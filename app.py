import os
import tempfile
import streamlit as st
from pose_detector import analyze_video
from ui_styles import CUSTOM_CSS, generate_ai_coach_feedback, format_report_text

st.set_page_config(
    page_title="FastpitchIQ",
    page_icon="Designer (8).png",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# HEADER
c_left, c_mid, c_right = st.columns((1, 2, 1))
with c_mid:
    st.image("Designer (8).png", width=325)

st.markdown("<h1>FastpitchIQ</h1>", unsafe_allow_html=True)
st.markdown(
    '<p style="text-align:center; font-size:22px; font-weight:600; color:#67e8f9 !important;">'
    '12U AI-Powered Biomechanics Analysis for Fastpitch Softball</p>',
    unsafe_allow_html=True
)

st.info(
    "**Upload Your Video to Receive:**  "
    "✅ 12U Mechanics Analysis  |  ✅ Performance Scoring  |  "
    "✅ Top 3 Vetted Drill Videos  |  ✅ AI Coaching Cues"
)

# CAPABILITIES
st.markdown("## Platform Capabilities")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Pitching (12U)", "Ready")
c2.metric("Hitting (12U)", "Ready")
c3.metric("Reports", "Active")
c4.metric("AI Coach", "Active")

st.divider()

# MODE & UPLOADER
st.markdown("## Select Analysis Mode & Upload Video")
analysis_mode = st.radio("Choose Softball Skill to Analyze:", ("Pitching", "Hitting"), horizontal=True)
uploaded_file = st.file_uploader("Upload Softball Video", type=("mp4", "mov", "avi"))

if uploaded_file is not None:
    st.video(uploaded_file.getvalue())

    if st.button(f"Analyze {analysis_mode} Video", type="primary"):
        temp_path = None
        try:
            _, ext = os.path.splitext(uploaded_file.name)
            suffix = ext if ext else ".mp4"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                temp_path = tmp_file.name

            with st.spinner(f"Running MediaPipe pose detection for {analysis_mode.lower()}..."):
                results = analyze_video(temp_path, mode=analysis_mode)

            st.success(results["status"])

            vinfo = results.get("video_info", {})
            st.markdown("## Video Telemetry")
            v1, v2, v3, v4 = st.columns(4)
            v1.metric("Duration", f"{vinfo.get('duration', 0)}s")
            v2.metric("Frame Rate", f"{vinfo.get('fps', 0)} FPS")
            v3.metric("Total Frames", f"{vinfo.get('frames', 0)}")
            v4.metric("Analyzed Frames", f"{results.get('detected_frames', 0)}")

            st.markdown("## Joint & Posture Measurements")
            m1, m2, m3 = st.columns(3)
            m1.metric("Elbow Angle", f"{results['elbow_angle']}°")
            m2.metric("Knee Angle", f"{results['knee_angle']}°")
            m3.metric("Hip Angle", f"{results['hip_angle']}°")

            p1, p2, p3 = st.columns(3)
            p1.metric("Shoulder Tilt", f"{results['shoulder_tilt']}°")
            p2.metric("Hip Tilt", f"{results['hip_tilt']}°")
            p3.metric("Stride Length", f"{results['stride_length']}%")

            st.markdown("## Biomechanics Report")
            r1, r2 = st.columns(2)
            r1.metric("Overall Score", f"{results['score']} / 100")
            r2.metric("Performance Rating", results["rating"])

            st.markdown("## Technique Recommendations & Top 3 Confirmed Drill Videos")
            for rec in results["recommendations"]:
                if isinstance(rec, dict):
                    st.info(f"**{rec['issue']}**\n\n🎯 **Correction:** {rec['tip']}")
                    vcols = st.columns(3)
                    for idx, vid in enumerate(rec.get("videos", list())):
                        with vcols[idx]:
                            st.markdown(
                                f"**#{idx+1} [{vid['title']}]({vid['url']})**  \n"
                                f"*{vid['instructor']}* — `{vid['rating']}`  \n"
                                f"{vid['focus']}"
                            )
                else:
                    st.info(rec)

            st.markdown("## AI Coach Feedback")
            with st.spinner("Generating personalized 12U coaching cues..."):
                ai_feedback = generate_ai_coach_feedback(results)
            st.success(ai_feedback)

            st.download_button(
                label="Download 12U Biomechanics Report (.txt)",
                data=format_report_text(results, ai_feedback),
                file_name=f"FastpitchIQ_12U_{analysis_mode}_Report.txt",
                mime="text/plain"
            )
        except Exception as error:
            st.error(f"Analysis failed: {error}")
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

# STATUS & FOOTER
st.divider()
st.markdown("## Platform Status")
s1, s2, s3 = st.columns(3)
s1.success("✅ Upload System Online")
s2.success("✅ Video Processing Online")
s3.success("✅ Reporting System Online")

s4, s5, s6 = st.columns(3)
s4.success("✅ Pose Detection Active")
s5.success("✅ MediaPipe Active")
s6.success("✅ OpenCV Active")

st.divider()
st.caption("FastpitchIQ™ — 12U AI-Powered Softball Biomechanics Analysis | © Jason Number 1 Dad Maker")
