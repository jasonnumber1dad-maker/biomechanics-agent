import streamlit as st
from pose_detector import analyze_video

st.set_page_config(
    page_title="Apex Motion Analytics",
    page_icon="Designer (8).png",
    layout="wide"
)

st.image(
    "Designer (8).png",
    width=250
)

st.title("Apex Motion Analytics")

st.caption(
    "Video-Based Softball Biomechanics & Performance Analysis"
)

st.markdown(
    """
    Upload a softball pitching or hitting video to generate
    biomechanics analysis and performance feedback.
    """
)

uploaded_file = st.file_uploader(
    "Upload Softball Video",
    type=["mp4", "mov", "avi"]
)

if uploaded_file is not None:

    st.video(uploaded_file.getvalue())

    if st.button(
        "Analyze Video",
        type="primary"
    ):

        try:

            with open(
                "temp_video.mp4",
                "wb"
            ) as file:

                file.write(
                    uploaded_file.getbuffer()
                )

            with st.spinner(
                "Analyzing video..."
            ):

                results = analyze_video(
                    "temp_video.mp4"
                )

            st.success(
                results["status"]
            )

            st.subheader(
                "Analysis Results"
            )

            metric1, metric2, metric3 = st.columns(3)

            metric1.metric(
                "Elbow Angle",
                f"{results['elbow_angle']}°"
            )

            metric2.metric(
                "Knee Angle",
                f"{results['knee_angle']}°"
            )

            metric3.metric(
                "Hip Angle",
                f"{results['hip_angle']}°"
            )

            st.subheader(
                "Biomechanics Report"
            )

            report1, report2 = st.columns(2)

            report1.metric(
                "Overall Score",
                results["score"]
            )

            report2.metric(
                "Analysis Type",
                results["rating"]
            )

            st.subheader(
                "Recommendations"
            )

            for recommendation in results[
                "recommendations"
            ]:
                st.info(
                    recommendation
                )

        except Exception as error:

            st.error(
                f"Analysis failed: {error}"
            )

st.divider()

st.subheader(
    "System Status"
)

st.success(
    "✅ Streamlit Deployment Operational"
)

st.success(
    "✅ Video Upload Operational"
)

st.success(
    "✅ Video Playback Operational"
)

st.success(
    "✅ Analysis Workflow Operational"
)

st.warning(
    "🚧 Pose Detection Pipeline In Development"
)

st.warning(
    "🚧 Computer Vision Integration In Development"
)

st.warning(
    "🚧 Advanced Biomechanics Analysis In Development"
)

st.divider()

st.caption(
    "© Apex Motion Analytics | Jason Number 1 Dad Maker"
)
