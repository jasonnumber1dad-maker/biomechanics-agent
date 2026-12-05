from drill_library import get_top_videos

def calculate_hitting_score(elbow_angle, knee_angle, hip_angle):
    score = 100
    recommendations = list()

    if knee_angle < 105:
        score -= 10
        recommendations.append({
            "issue": f"Lower-Body Collapse / Over-Squat (Measured: {knee_angle}° | 12U Target: 110°–150°)",
            "tip": "Load into your back hip without sinking too deep, then firm up your front leg at contact.",
            "videos": get_top_videos("hitting_knee_collapse", 3)
        })

    if hip_angle < 135:
        score -= 10
        recommendations.append({
            "issue": f"Early Waist Hinge / Limited Hip Rotation (Measured: {hip_angle}° | 12U Target: 135°–168°)",
            "tip": "Keep your spine stacked and fire your back hip toward the pitcher instead of lunging.",
            "videos": get_top_videos("hitting_hip_rotation", 3)
        })

    if elbow_angle < 80:
        score -= 10
        recommendations.append({
            "issue": f"Arm Collapse / Bat Drag (Measured: {elbow_angle}° | 12U Target: 85°–145°)",
            "tip": "Keep your hands connected inside the ball with a strong lead-arm path through contact.",
            "videos": get_top_videos("hitting_arm_connection", 3)
        })

    score = max(0, min(score, 100))

    if score >= 90:
        rating = "Elite (12U)"
    elif score >= 80:
        rating = "Advanced (12U)"
    elif score >= 70:
        rating = "Developing (12U)"
    else:
        rating = "Needs Improvement (12U)"

    if not recommendations:
        recommendations.append({
            "issue": "Optimal 12U Swing Mechanics Detected",
            "tip": "Your elbow, knee, and hip angles match ideal 12U fastpitch contact benchmarks.",
            "videos": get_top_videos("hitting_optimal", 3)
        })

    return {
        "score": score,
        "rating": rating,
        "recommendations": recommendations
    }
