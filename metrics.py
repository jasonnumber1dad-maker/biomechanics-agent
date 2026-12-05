import numpy as np


def calculate_angle(a, b, c):
    """
    Calculate the angle formed by three points.

    Parameters
    ----------
    a : tuple
        First coordinate (x, y)
    b : tuple
        Vertex coordinate (x, y)
    c : tuple
        Third coordinate (x, y)

    Returns
    -------
    float
        Angle in degrees
    """

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = (
        np.arctan2(
            c[1] - b[1],
            c[0] - b[0]
        )
        -
        np.arctan2(
            a[1] - b[1],
            a[0] - b[0]
        )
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
    """
    Calculate elbow angle.
    """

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
    """
    Calculate knee angle.
    """

    return calculate_angle(
        hip,
        knee,
        ankle
    )


def hip_angle(
    shoulder,
    hip,
    knee
):
    """
    Calculate hip angle.
    """

    return calculate_angle(
        shoulder,
        hip,
        knee
    )


def shoulder_tilt(
    left_shoulder,
    right_shoulder
):
    """
    Calculate shoulder tilt.
    """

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
    """
    Calculate hip tilt.
    """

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
    """
    Available biomechanics calculations.
    """

    return {
        "status": "ready",
        "metrics": [
            "elbow_angle",
            "knee_angle",
            "hip_angle",
            "shoulder_tilt",
            "hip_tilt"
        ]
    }
