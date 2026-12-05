from drill_library import get_top_videos

def analyze_pitching(
    elbow_angle=None,
    shoulder_tilt=None,
    hip_tilt=None,
    stride_length=None
):
    score = 100
    recommendations = list()

    if elbow_angle is not None and elbow_angle < 130:
        score -= 10
        recommendations.append({
            "issue": f"Restricted Arm Whip / Extension (Measured: {elbow_angle}° | 12U Target: 130°–170°)",
            "tip": "Stay loose at the top of the circle and lead with the elbow into a whip-like release.",
            "videos": get_top_videos("pitching_arm_whip", 3)
        })

    if shoulder_tilt is not None and abs(shoulder_tilt) > 28:
        score -= 10
        recommendations.append({
            "issue": f"Excessive Shoulder Tilt (Measured: {shoulder_tilt}° | 12U Target: < 28°)",
            "tip": "Keep your torso stacked on the power line at release rather than leaning off-balance.",
            "videos": get_top_videos("pitching_posture_tilt", 3)
        })

    if hip_tilt is not None and abs(hip_tilt) > 22:
        score -= 10
        recommendations.append({
            "issue": f"Pelvic Instability / Hip Sway (Measured: {hip_tilt}° | 12U Target: < 22°)",
            "tip": "Engage your core during push-off so your hips stay level into front-foot plant.",
            "videos": get_top_videos("pitching_posture_tilt", 3)
        })

    if stride_length is not None and stride_length < 65:
        score -= 10
        recommendations.append({
            "issue": f"Short Stride Length (Measured: {stride_length}% | 12U Target: 65%–85%)",
            "tip": "Explode off the pitching rubber with your drive leg to build power-line momentum.",
            "videos": get_top_videos("pitching_stride_drive", 3)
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
            "issue": "Optimal 12U Pitching Mechanics Detected",
            "tip": "Your arm whip, posture alignment, and stride length meet ideal 12U fastpitch benchmarks.",
            "videos": get_top_videos("pitching_optimal", 3)
        })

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
