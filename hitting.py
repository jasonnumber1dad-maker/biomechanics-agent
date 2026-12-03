def calculate_hitting_score(
    elbow_angle,
    knee_angle,
    hip_angle
):

    score = 100

    recommendations = []

    if knee_angle < 115:
        score -= 10
        recommendations.append(
            "Increase lower body loading."
        )

    if hip_angle < 145:
        score -= 10
        recommendations.append(
            "Improve hip rotation."
        )

    if elbow_angle < 90:
        score -= 10
        recommendations.append(
            "Maintain better elbow position."
        )

    if score >= 90:
        rating = "Elite"

    elif score >= 80:
        rating = "Good"

    elif score >= 70:
        rating = "Average"

    else:
        rating = "Needs Improvement"

    return {
        "score": score,
        "rating": rating,
        "recommendations": recommendations
    }
