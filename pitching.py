def analyze_pitching(
    elbow_angle=None,
    shoulder_tilt=None,
    hip_tilt=None,
    stride_length=None
):
    """
    Analyze softball pitching mechanics.

    Parameters
    ----------
    elbow_angle : float
    shoulder_tilt : float
    hip_tilt : float
    stride_length : float

    Returns
    -------
    dict
    """

    score = 100
    recommendations = []

    if elbow_angle is not None:

        if elbow_angle < 140:
            score -= 10

            recommendations.append(
                "Increase arm extension through release."
            )

    if shoulder_tilt is not None:

        if abs(shoulder_tilt) > 25:
            score -= 10

            recommendations.append(
                "Improve shoulder alignment during delivery."
            )

    if hip_tilt is not None:

        if abs(hip_tilt) > 20:
            score -= 10

            recommendations.append(
                "Improve pelvic stability throughout the motion."
            )

    if stride_length is not None:

        if stride_length < 70:
            score -= 10

            recommendations.append(
                "Increase stride length to improve momentum transfer."
            )

    score = max(0, min(score, 100))

    if score >= 90:
        rating = "Elite"

    elif score >= 80:
        rating = "Advanced"

    elif score >= 70:
        rating = "Developing"

    else:
        rating = "Needs Improvement"

    if not recommendations:

        recommendations.append(
            "Pitching mechanics appear efficient based on current measurements."
        )

    return {
        "status": "Pitching analysis complete",
        "score": score,
        "rating": rating,
        "metrics": {
            "elbow_angle": elbow_angle,
            "shoulder_tilt": shoulder_tilt,
            "hip_tilt": hip_tilt,
            "stride_length": stride_length
        },
        "recommendations": recommendations
    }
