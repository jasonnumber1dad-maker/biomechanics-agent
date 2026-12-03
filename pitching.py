import cv2
import mediapipe as mp
from metrics import calculate_angle

mp_pose = mp.solutions.pose
mp_draw = mp.solutions.drawing_utils


def process_pitching(video_path):

    cap = cv2.VideoCapture(video_path)

    pose = mp_pose.Pose()

    while cap.isOpened():

        success, frame = cap.read()

        if not success:
            break

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = pose.process(rgb)

        if results.pose_landmarks:

            mp_draw.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

            landmarks = results.pose_landmarks.landmark

            shoulder = [
                landmarks[12].x,
                landmarks[12].y
            ]

            elbow = [
                landmarks[14].x,
                landmarks[14].y
            ]

            wrist = [
                landmarks[16].x,
                landmarks[16].y
            ]

            elbow_angle = calculate_angle(
                shoulder,
                elbow,
                wrist
            )

            print(
                "Elbow Angle:",
                round(elbow_angle, 1)
            )

        cv2.imshow(
            "Pitching Analysis",
            frame
        )

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
