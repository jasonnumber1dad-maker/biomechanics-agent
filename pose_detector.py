"""
Apex Fastpitch Biomechanics Agent
Pose Detection Module (OpenCV + MediaPipe Production Version)
"""

import cv2
import mediapipe as mp
import numpy as np


def _calculate_angle(a, b, c) -> float:
    """Calculates the 2D angle (in degrees) at vertex b formed by points a-b-c."""
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(
        a[1] - b[1], a[0] - b[0]
    )
    angle = np.abs(radians * 180.0 / np.pi)
    if angle > 180.0:
        angle = 360.0 - angle
    return float(angle)


def _select_active_side(landmarks, mp_pose):
    """Picks the side (left or right) with higher average landmark visibility."""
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


def analyze_video(video_path: str) -> dict:
    """
    Analyzes an uploaded softball video using OpenCV and MediaPipe Pose.
    Returns measured joint angles, an overall mechanics score, and recommendations.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError("Could not open video file. Please upload a valid MP4, MOV, or AVI.")

    mp_pose = mp.solutions.pose
    elbow_angles = []
    knee_angles = []
    hip_angles = []
    total_frames = 0
    detected_frames = 0
    dominant_side = "RIGHT"

    # Process up to ~150 sampled frames so cloud analysis finishes in a few seconds
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1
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
            landmarks = results.pose_landmarks.landmark
            dominant_side, ids = _select_active_side(landmarks, mp_pose)

            shoulder = [landmarks[ids[0]].x, landmarks[ids[0]].y]
            elbow = [landmarks[ids[1]].x, landmarks[ids[1]].y]
            wrist = [landmarks[ids[2]].x, landmarks[ids[2]].y]
            hip = [landmarks[ids[3]].x, landmarks[ids[3]].y]
            knee = [landmarks[ids[4]].x, landmarks[ids[4]].y]
            ankle = [landmarks[ids[5]].x, landmarks[ids[5]].y]

            elbow_angles.append(_calculate_angle(shoulder, elbow, wrist))
            knee_angles.append(_calculate_angle(hip, knee, ankle))
            hip_angles.append(_calculate_angle(shoulder, hip, knee))

    cap.release()

    if not elbow_angles:
        raise ValueError(
            "No athlete detected in the video. Ensure the full body is clearly visible in frame."
        )

    avg_elbow = int(round(np.mean(elbow_angles)))
    avg_knee = int(round(np.mean(knee_angles)))
    avg_hip = int(round(np.mean(hip_angles)))

    # Score mechanics based on athletic fastpitch posture benchmarks
    score = 100
    recommendations = []

    if avg_elbow < 110:
        score -= 10
        recommendations.append(
            f"Elbow angle averaged {avg_elbow}° — focus on cleaner arm extension through the release/contact zone."
        )
    elif avg_elbow > 168:
        score -= 8
        recommendations.append(
            f"Elbow angle averaged {avg_elbow}° — maintain slight athletic flex to avoid locking the arm early."
        )
    else:
        recommendations.append(
            f"Strong {dominant_side.lower()}-side arm path with an average elbow angle of {avg_elbow}°."
        )

    if avg_knee > 155:
        score -= 12
        recommendations.append(
            f"Knee angle averaged {avg_knee}° — load deeper into your lower half to generate stronger ground force."
        )
    elif avg_knee < 105:
        score -= 8
        recommendations.append(
            f"Knee angle averaged {avg_knee}° — firm up your front-side brace so energy transfers upward."
        )
    else:
        recommendations.append(
            f"Solid lower-body athletic knee bend ({avg_knee}°) supporting power transfer."
        )

    if avg_hip < 120:
        score -= 10
        recommendations.append(
            f"Hip angle averaged {avg_hip}° — drive hip rotation fully through finish instead of staying closed."
        )
    else:
        recommendations.append(
            f"Good hip posture and separation ({avg_hip}°) tracked across {detected_frames} analyzed frames."
        )

    score = max(50, min(99, score))

    return {
        "status": f"Analyzed {detected_frames} key frames ({dominant_side}-side tracking active).",
        "video_loaded": True,
        "elbow_angle": avg_elbow,
        "knee_angle": avg_knee,
        "hip_angle": avg_hip,
        "score": score,
        "rating": f"Live Pose Tracking ({dominant_side})",
        "recommendations": recommendations,
    }
