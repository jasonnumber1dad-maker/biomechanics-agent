import cv2
import mediapipe as mp
import math


def calculate_angle(a, b, c):

    angle = abs(
        math.degrees(
            math.atan2(
                c[1] - b[1],
                c[0] - b[0]
            )
            -
            math.atan2(
                a[1] - b[1],
                a[0] - b[0]
            )
        )
    )

    if angle > 180:
        angle = 360 - angle

    return round(angle, 1)


def analyze_video(video_path):

    mp_pose = mp.solutions.pose

    cap = cv2.VideoCapture(video_path)

    frame_count = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    middle_frame = frame_count // 2

    cap.set(
        cv2.CAP_PROP_POS_FRAMES,
        middle_frame
    )

    success, frame = cap.read()

    if not success:

        return {
            "status": "Unable to read video",
            "elbow_angle": 0,
            "knee_angle": 0,
            "hip_angle": 0,
            "score": 0,
            "rating": "Failed",
            "recommendations": [
                "Unable to analyze uploaded video."
            ]
        }

    frame_rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    with mp_pose.Pose(
        static_image_mode=True,
        model_complexity=2
    ) as pose:

        results = pose.process(frame_rgb)

    if not results.pose_landmarks:

        return {
            "status": "No athlete detected",
            "elbow_angle": 0,
            "knee_angle": 0,
            "hip_angle": 0,
            "score": 0,
            "rating": "No Detection",
            "recommendations": [
                "Ensure athlete is visible in frame.",
                "Use side-view recording."
            ]
        }

    lm = results.pose_landmarks.landmark

    shoulder = (
        lm[11].x,
        lm[11].y
    )

    elbow = (
        lm[13].x,
        lm[13].y
    )

    wrist = (
        lm[15].x,
        lm[15].y
    )

    hip = (
        lm[23].x,
        lm[23].y
    )

    knee = (
        lm[25].x,
        lm[25].y
    )

    ankle = (
        lm[27].x,
        lm[27].y
    )

    elbow_angle = calculate_angle(
        shoulder,
        elbow,
        wrist
    )

    knee_angle = calculate_angle(
        hip,
        knee,
        ankle
    )

    hip_angle = calculate_angle(
        shoulder,
        hip,
        knee
    )

    score = round(
        (
            elbow_angle +
            knee_angle +
            hip_angle
        ) / 3,
        1
    )

    if score >= 150:
        rating = "Elite"

    elif score >= 130:
        rating = "Excellent"

    elif score >= 110:
        rating = "Good"

    else:
        rating = "Needs Improvement"

    recommendations = []

    if elbow_angle < 140:
        recommendations.append(
            "Increase arm extension through release."
        )

    if knee_angle < 140:
        recommendations.append(
            "Improve lower body drive."
        )

    if hip_angle < 120:
        recommendations.append(
            "Create greater hip rotation."
        )

    if not recommendations:
        recommendations.append(
            "Mechanics appear efficient."
        )

    cap.release()

    return {
        "status": "Analysis Complete",
        "elbow_angle": elbow_angle,
        "knee_angle": knee_angle,
        "hip_angle": hip_angle,
        "score": score,
        "rating": rating,
        "recommendations": recommendations
    }
