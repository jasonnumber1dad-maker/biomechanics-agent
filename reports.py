def generate_feedback(
    elbow_angle,
    knee_angle,
    hip_angle
):

    feedback = []

    if elbow_angle < 140:
        feedback.append(
            "Maintain stronger arm extension."
        )

    if knee_angle < 120:
        feedback.append(
            "Improve lower-body drive."
        )

    if hip_angle < 150:
        feedback.append(
            "Increase hip engagement."
        )

    if not feedback:
        feedback.append(
            "Mechanics appear balanced."
        )

    return feedback


def generate_report(
    elbow_angle,
    knee_angle,
    hip_angle
):

    feedback = generate_feedback(
        elbow_angle,
        knee_angle,
        hip_angle
    )

    score = 100

    if elbow_angle < 140:
        score -= 10

    if knee_angle < 120:
        score -= 10

    if hip_angle < 150:
        score -= 10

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
        "feedback": feedback
    }
