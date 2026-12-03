import streamlit as st
import tempfile

from pitching import process_pitching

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

        with st.spinner("Analyzing..."):

            tfile = tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".mp4"
            )

            tfile.write(
                uploaded_file.getvalue()
            )

            tfile.close()

            process_pitching(
                tfile.name
            )

            st.success(
                "Analysis complete. Check console output for elbow angles."
            )

st.divider()

st.caption(
    "© Apex Fastpitch Biomechanics Agent"
)
