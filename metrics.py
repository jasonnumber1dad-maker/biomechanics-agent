import numpy as np


def calculate_angle(a, b, c):

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(
        c[1] - b[1],
        c[0] - b[0]
    ) - np.arctan2(
        a[1] - b[1],
        a[0] - b[0]
    )

    angle = np.abs(
        radians * 180.0 / np.pi
    )

    if angle > 180:
        angle = 360 - angle

    return round(angle, 1)


def elbow_angle(
    shoulder,
    elbow,
    wrist
):

    return calculate_angle(
        shoulder,
        elbow,
        wrist
    )


def knee_angle(
    hip,
    knee,
    ankle
):

    return calculate_angle(
        hip,
        knee,
        ankle
    )


def shoulder_tilt(
    left_shoulder,
    right_shoulder
):

    dx = (
        right_shoulder[0]
        - left_shoulder[0]
    )

    dy = (
        right_shoulder[1]
        - left_shoulder[1]
    )

    return round(
        np.degrees(
            np.arctan2(dy, dx)
        ),
        1
    )


def hip_tilt(
    left_hip,
    right_hip
):

    dx = (
        right_hip[0]
        - left_hip[0]
    )

    dy = (
        right_hip[1]
        - left_hip[1]
    )

    return round(
        np.degrees(
            np.arctan2(dy, dx)
        ),
        1
    )


def biomechanics_summary():

    return {
        "status": "ready",
        "angles": [
            "elbow",
            "knee",
            "shoulder_tilt",
            "hip_tilt"
        ]
    }
