def calculate_hitting_score(
    elbow_angle,
    knee_angle,
    hip_angle
):
    score = 100
    recommendations = []

    # Lower-body load
    if knee_angle < 115:
        score -= 10
        recommendations.append(
            "Increase lower-body loading before swing initiation."
        )

    # Hip rotation
    if hip_angle < 145:
        score -= 10
        recommendations.append(
            "Improve hip rotation to increase power transfer."
        )

    # Lead-arm position
    if elbow_angle < 90:
        score -= 10
        recommendations.append(
            "Maintain a stronger lead-arm position through contact."
        )

    # Prevent invalid scores
    score = max(0, min(score, 100))

    # Rating scale
    if score >= 90:
        rating = "Elite"

    elif score >= 80:
        rating = "Advanced"

    elif score >= 70:
        rating = "Developing"

    else:
        rating = "Needs Improvement"

    # Positive feedback if no issues found
    if not recommendations:
        recommendations.append(
            "Mechanics appear efficient based on current measurements."
        )

    return {
        "score": score,
        "rating": rating,
        "recommendations": recommendations
    }
