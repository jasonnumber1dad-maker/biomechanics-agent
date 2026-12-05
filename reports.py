def generate_feedback(
    elbow_angle,
    knee_angle,
    hip_angle
):
    """
    Generate biomechanics coaching feedback.
    """

    feedback = []

    if elbow_angle < 140:
        feedback.append(
            "Maintain stronger arm extension through the movement."
        )

    if knee_angle < 120:
        feedback.append(
            "Improve lower-body drive and force production."
        )

    if hip_angle < 150:
        feedback.append(
            "Increase hip engagement to improve power transfer."
        )

    if not feedback:
        feedback.append(
            "Mechanics appear balanced based on current measurements."
        )

    return feedback


def calculate_score(
    elbow_angle,
    knee_angle,
    hip_angle
):
    """
    Generate overall biomechanics score.
    """

    score = 100

    if elbow_angle < 140:
        score -= 10

    if knee_angle < 120:
        score -= 10

    if hip_angle < 150:
        score -= 10

    return max(0, min(score, 100))


def determine_rating(score):
    """
    Convert score into rating.
    """

    if score >= 90:
        return "Elite"

    elif score >= 80:
        return "Advanced"

    elif score >= 70:
        return "Developing"

    return "Needs Improvement"


def generate_report(
    elbow_angle,
    knee_angle,
    hip_angle
):
    """
    Build complete biomechanics report.
    """

    score = calculate_score(
        elbow_angle,
        knee_angle,
        hip_angle
    )

    rating = determine_rating(
        score
    )

    feedback = generate_feedback(
        elbow_angle,
        knee_angle,
        hip_angle
    )

    return {
        "score": score,
        "rating": rating,
        "feedback": feedback,
        "metrics": {
            "elbow_angle": elbow_angle,
            "knee_angle": knee_angle,
            "hip_angle": hip_angle
        }
    }
