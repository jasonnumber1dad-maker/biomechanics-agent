from pose_detector import test_pose
import streamlit as st

st.set_page_config(
    page_title="Apex Fastpitch Biomechanics Agent",
    page_icon="🥎",
    layout="wide"
)

st.title("🥎 Apex Fastpitch Biomechanics Agent")
st.caption("Version 1.0")

uploaded_file = st.file_uploader(
    "Upload Pitching Video",
    type=["mp4", "mov", "avi"]
)

if uploaded_file is not None:

    st.success("Video uploaded successfully!")

    st.video(uploaded_file.getvalue())

    if st.button("Analyze Video"):

        st.success(
            "Video uploaded successfully."
        )

        st.write(
            test_pose()
        )
st.divider()

st.caption(
    "© Apex Fastpitch Biomechanics Agent"
)
