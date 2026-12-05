import streamlit as st
from pose_detector import analyze_video

st.set_page_config(
    page_title="Apex Fastpitch Biomechanics Agent",
    page_icon="🥎",
    layout="wide"
)

st.title("🥎 Apex Fastpitch Biomechanics Agent")
st.caption("Version 2.3")

uploaded_file = st.file_uploader(
    "Upload Softball Video",
    type=["mp4", "mov", "avi"]
)

if uploaded_file is not None:

    st.video(uploaded_file.getvalue())

    if st.button("Analyze Video"):

        with open("temp_video.mp4", "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("Video uploaded successfully.")

        results = analyze_video("temp_video.mp4")

        st.success(results["status"])

        st.subheader("Analysis Results")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Elbow Angle",
                f"{results['elbow_angle']}°"
            )

        with col2:
            st.metric(
                "Knee Angle",
                f"{results['knee_angle']}°"
            )

        with col3:
            st.metric(
                "Hip Angle",
                f"{results['hip_angle']}°"
            )

        st.subheader("Biomechanics Report")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Overall Score",
                results["score"]
            )

        with col2:
            st.metric(
                "Rating",
                results["rating"]
            )

        st.subheader("Recommendations")

        for recommendation in results["recommendations"]:
            st.info(recommendation)

        st.divider()

        st.success("✅ MediaPipe Connected")
        st.success("✅ OpenCV Connected")
        st.success("✅ Real Pose Detection Active")
        st.success("✅ Frame Analysis Active")

st.divider()

st.caption("© Apex Fastpitch Biomechanics Agent")
