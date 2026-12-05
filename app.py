import streamlit as st
from pose_detector import analyze_video

st.set_page_config(
    page_title="FastpitchIQ",
    page_icon="Designer (8).png",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Background */

.stApp {
    background:
    radial-gradient(circle at top left,
    rgba(99,102,241,.25) 0%,
    transparent 35%),
    radial-gradient(circle at top right,
    rgba(34,211,238,.20) 0%,
    transparent 35%),
    linear-gradient(
        135deg,
        #050816,
        #0b1024,
        #111827
    );

    color:white;
}

/* Hide Streamlit branding */

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Layout */

.block-container {
    max-width:1200px;
    padding-top:2rem;
}

/* Logo glow */

img {
    filter:
        drop-shadow(0px 0px 20px rgba(0,255,255,.35))
        drop-shadow(0px 0px 40px rgba(124,58,237,.25));
}

/* Headings */

h1,h2,h3 {
    color:white !important;
}

h1 {
    text-align:center;
    font-size:3rem !important;
    text-shadow:
        0px 0px 12px rgba(0,255,255,.55);
}

/* Metric cards */

[data-testid="stMetric"] {

    background:
        rgba(17,24,39,.75);

    border:
        1px solid rgba(34,211,238,.25);

    border-radius:18px;

    padding:15px;

    box-shadow:
        0px 0px 18px rgba(34,211,238,.10);
}

/* Upload area */

[data-testid="stFileUploader"] {

    border:
        2px dashed #22d3ee;

    border-radius:20px;

    padding:20px;

    background:
        rgba(17,24,39,.65);
}

/* Buttons */

.stButton > button {

    width:100%;

    background:
        linear-gradient(
        90deg,
        #06b6d4,
        #6366f1
    );

    color:white;

    border:none;

    border-radius:12px;

    font-weight:bold;

    padding:0.75rem;
}

.stButton > button:hover {
    transform:scale(1.02);
}

/* Status cards */

.element-container .stAlert {
    border-radius:16px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(
        "Designer (8).png",
        width=325
    )

st.markdown(
    """
    <h1>FastpitchIQ</h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
    text-align:center;
    font-size:22px;
    font-weight:600;
    color:#67e8f9;
    margin-bottom:25px;
    ">
    AI-Powered Biomechanics Analysis
    for Fastpitch Softball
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
    ">

    <h3 style="color:#67e8f9;">
    Upload Your Video
    </h3>

    Receive:<br><br>

    ✅ Mechanics Analysis<br>
    ✅ Performance Scoring<br>
    ✅ Technique Feedback<br>
    ✅ Future AI Coaching Recommendations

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
c4.metric("AI Coach", "Soon")

st.divider()

# --------------------------------------------------
# UPLOADER
# --------------------------------------------------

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

            st.markdown("## Analysis Results")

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

            st.markdown("## Biomechanics Report")

            report1, report2 = st.columns(2)

            report1.metric(
                "Overall Score",
                results["score"]
            )

            report2.metric(
                "Analysis Type",
                results["rating"]
            )

            st.markdown("## Recommendations")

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

# --------------------------------------------------
# STATUS
# --------------------------------------------------

st.divider()

st.markdown("## Platform Status")

s1, s2, s3 = st.columns(3)

with s1:
    st.success(
        "Upload System Online"
    )

with s2:
    st.success(
        "Video Processing Online"
    )

with s3:
    st.success(
        "Reporting System Online"
    )

s4, s5, s6 = st.columns(3)

with s4:
    st.warning(
        "Pose Detection"
    )

with s5:
    st.warning(
        "MediaPipe"
    )

with s6:
    st.warning(
        "OpenCV"
    )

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
