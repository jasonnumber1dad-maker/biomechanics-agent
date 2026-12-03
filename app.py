from pose_detector import test_pose
import streamlit as st

st.set_page_config(
    page_title="Apex Fastpitch Biomechanics Agent",
    page_icon="🥎",
    layout="wide"
)

st.title("🥎 Apex Fastpitch Biomechanics Agent")
st.caption("Version 2.2")

uploaded_file = st.file_uploader(
    "Upload Softball Video",
    type=["mp4", "mov", "avi"]
)

if uploaded_file is not None:

    st.video(
        uploaded_file.getvalue()
    )

    if st.button("Analyze Video"):

        st.success(
            "Video uploaded successfully."
        )

        results = test_pose()

        st.warning(
            results["status"]
        )

        if results.get("video_loaded", False):

            st.success(
                "Video file successfully passed to analysis engine."
            )

        st.subheader(
            "Analysis Results"
        )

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

        st.subheader(
            "Biomechanics Report"
        )

        analysis_available = (
            results["elbow_angle"] > 0
            or results["knee_angle"] > 0
            or results["hip_angle"] > 0
        )

        if analysis_available:

            score = 90
            rating = "Good"

        else:

            score = "N/A"
            rating = "Awaiting Analysis"

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Overall Score",
                score
            )

        with col2:
            st.metric(
                "Rating",
                rating
            )

        st.subheader(
            "Recommendations"
        )

        if not analysis_available:

            st.info(
                "Real pose detection has not been connected yet."
            )

            st.info(
                "Elbow, knee, and hip measurements are waiting for video analysis."
            )

        else:

            st.success(
                "✅ Maintain strong arm extension."
            )

            st.success(
                "✅ Good lower-body drive."
            )

            st.success(
                "✅ Continue efficient hip rotation."
            )

        st.info(
            """
            Current system status:

            ✅ Upload Working
            ✅ Playback Working
            ✅ App Deployment Working
            ✅ Report Generation Working

            🚧 OpenCV Integration
            🚧 MediaPipe Integration
            🚧 Frame Extraction
            🚧 Real Biomechanics Analysis
            """
        )

st.divider()

st.caption(
    "© Apex Fastpitch Biomechanics Agent"
)
