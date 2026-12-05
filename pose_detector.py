"""
Apex Fastpitch Biomechanics Agent
Pose Detection Module (OpenCV + MediaPipe Production Pipeline)
"""

import cv2
import mediapipe as mp
import numpy as np

from video_processor import get_video_info
from metrics import elbow_angle, knee_angle, hip_angle, shoulder_tilt, hip_tilt
from pitching import analyze_pitching
from hitting import calculate_hitting_score
from reports import generate_report


def _select_active_side(landmarks, mp_pose):
    """Selects LEFT or RIGHT side based on higher landmark visibility."""
    left_ids = [
        mp_pose.PoseLandmark.LEFT_SHOULDER.value,
        mp_pose.PoseLandmark.LEFT_ELBOW.value,
        mp_pose.PoseLandmark.LEFT_WRIST.value,
        mp_pose.PoseLandmark.LEFT_HIP.value,
        mp_pose.PoseLandmark.LEFT_KNEE.value,
        mp_pose.PoseLandmark.LEFT_ANKLE.value,
    ]
    right_ids = [
        mp_pose.PoseLandmark.RIGHT_SHOULDER.value,
        mp_pose.PoseLandmark.RIGHT_ELBOW.value,
        mp_pose.PoseLandmark.RIGHT_WRIST.value,
        mp_pose.PoseLandmark.RIGHT_HIP.value,
        mp_pose.PoseLandmark.RIGHT_KNEE.value,
        mp_pose.PoseLandmark.RIGHT_ANKLE.value,
    ]

    left_vis = sum(landmarks[i].visibility for i in left_ids)
    right_vis = sum(landmarks[i].visibility for i in right_ids)
    return ("LEFT", left_ids) if left_vis >= right_vis else ("RIGHT", right_ids)


def analyze_video(video_path: str, mode: str = "Pitching") -> dict:
    """
    Analyze uploaded softball video using OpenCV, MediaPipe, metrics.py,
    pitching.py / hitting.py, and reports.py.
    """
    video_info = get_video_info(video_path)
    if not video_info.get("analysis_ready"):
        raise ValueError("Could not open video file. Please upload a valid MP4, MOV, or AVI.")

    cap = cv2.VideoCapture(video_path)
    mp_pose = mp.solutions.pose

    elbow_list = []
    knee_list = []
    hip_list = []
    shoulder_tilt_list = []
    hip_tilt_list = []
    stride_pct_list = []

    total_frames = 0
    detected_frames = 0
    dominant_side = "RIGHT"

    frame_count = max(1, video_info.get("frames", 1))
    step = max(1, frame_count // 150)

    with mp_pose.Pose(
        static_image_mode=False,
        model_complexity=1,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
    ) as pose:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            total_frames += 1
            if total_frames % step != 0:
                continue

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb_frame)

            if not results.pose_landmarks:
                continue

            detected_frames += 1
            lm = results.pose_landmarks.landmark
            dominant_side, ids = _select_active_side(lm, mp_pose)

            shoulder = (lm[ids[0]].x, lm[ids[0]].y)
            elbow = (lm[ids[1]].x, lm[ids[1]].y)
            wrist = (lm[ids[2]].x, lm[ids[2]].y)
            hip = (lm[ids[3]].x, lm[ids[3]].y)
            knee = (lm[ids[4]].x, lm[ids[4]].y)
            ankle = (lm[ids[5]].x, lm[ids[5]].y)

            l_shoulder = (lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y)
            r_shoulder = (lm[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x, lm[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y)
            l_hip = (lm[mp_pose.PoseLandmark.LEFT_HIP.value].x, lm[mp_pose.PoseLandmark.LEFT_HIP.value].y)
            r_hip = (lm[mp_pose.PoseLandmark.RIGHT_HIP.value].x, lm[mp_pose.PoseLandmark.RIGHT_HIP.value].y)
            l_ankle = (lm[mp_pose.PoseLandmark.LEFT_ANKLE.value].x, lm[mp_pose.PoseLandmark.LEFT_ANKLE.value].y)
            r_ankle = (lm[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x, lm[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y)

            elbow_list.append(elbow_angle(shoulder, elbow, wrist))
            knee_list.append(knee_angle(hip, knee, ankle))
            hip_list.append(hip_angle(shoulder, hip, knee))
            shoulder_tilt_list.append(shoulder_tilt(l_shoulder, r_shoulder))
            hip_tilt_list.append(hip_tilt(l_hip, r_hip))

            # Estimate stride length normalized as % of body height
            ankle_span = abs(l_ankle[0] - r_ankle[0])
            body_height = max(0.01, abs(shoulder[1] - ankle[1]))
            stride_pct_list.append(round((ankle_span / body_height) * 100.0, 1))

    cap.release()

    if not elbow_list:
        raise ValueError(
            "No athlete detected in the video. Ensure the full body is clearly visible in frame."
        )

    avg_elbow = round(float(np.mean(elbow_list)), 1)
    avg_knee = round(float(np.mean(knee_list)), 1)
    avg_hip = round(float(np.mean(hip_list)), 1)
    avg_shoulder_tilt = round(float(np.mean(shoulder_tilt_list)), 1)
    avg_hip_tilt = round(float(np.mean(hip_tilt_list)), 1)
    max_stride = round(float(np.max(stride_pct_list)), 1)

    # Route to Pitching or Hitting evaluation modules
    if mode.lower() == "pitching":
        domain_result = analyze_pitching(
            elbow_angle=avg_elbow,
            shoulder_tilt=avg_shoulder_tilt,
            hip_tilt=avg_hip_tilt,
            stride_length=max_stride,
        )
    else:
        domain_result = calculate_hitting_score(
            elbow_angle=avg_elbow,
            knee_angle=avg_knee,
            hip_angle=avg_hip,
        )

    # Also build baseline report from reports.py
    base_report = generate_report(avg_elbow, avg_knee, avg_hip)

    return {
        "status": f"{mode} analysis complete — tracked {detected_frames} key frames ({dominant_side}-side).",
        "video_loaded": True,
        "video_info": video_info,
        "mode": mode,
        "dominant_side": dominant_side,
        "detected_frames": detected_frames,
        "elbow_angle": avg_elbow,
        "knee_angle": avg_knee,
        "hip_angle": avg_hip,
        "shoulder_tilt": avg_shoulder_tilt,
        "hip_tilt": avg_hip_tilt,
        "stride_length": max_stride,
        "score": domain_result["score"],
        "rating": f"{domain_result['rating']} ({mode})",
        "recommendations": domain_result["recommendations"],
        "general_feedback": base_report["feedback"],
    }
