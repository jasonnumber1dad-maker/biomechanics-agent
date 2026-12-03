from pose_detector import test_pose
import streamlit as st

st.set_page_config(
    page_title="Apex Fastpitch Biomechanics Agent",
    page_icon="🥎",
    layout="wide"
)

st.title("🥎 Apex Fastpitch Biomechanics Agent")
st.caption("Version 2.0")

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

        st.write(
            test_pose()
        )

        st.subheader(
            "Biomechanics Report"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Analysis Status",
                "Ready"
            )

        with col2:
            st.metric(
                "Version",
                "2.0"
            )

        st.info(
            """
            Current system status:

            ✅ Upload Working
            ✅ Playback Working
            ✅ App Deployment Working

            🚧 OpenCV Integration
            🚧 MediaPipe Integration
            🚧 Biomechanics Engine
            """
        )

st.divider()

st.caption(
    "© Apex Fastpitch Biomechanics Agent"
)
