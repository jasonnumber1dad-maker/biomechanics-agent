import os
import cv2


def get_video_info(video_path=None):
    """
    Extract real metadata (frames, FPS, duration, resolution) from an uploaded video.
    """
    if not video_path or not os.path.exists(video_path):
        return {
            "status": "no_video",
            "video_path": video_path,
            "frames": 0,
            "duration": 0.0,
            "fps": 0.0,
            "width": 0,
            "height": 0,
            "processor": "Apex Video Processor",
            "analysis_ready": False
        }

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return {
            "status": "error",
            "video_path": video_path,
            "frames": 0,
            "duration": 0.0,
            "fps": 0.0,
            "width": 0,
            "height": 0,
            "processor": "Apex Video Processor",
            "analysis_ready": False
        }

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    duration = round(frames / fps, 2) if fps > 0 else 0.0
    cap.release()

    return {
        "status": "ready",
        "video_path": video_path,
        "frames": frames,
        "duration": duration,
        "fps": round(fps, 1),
        "width": width,
        "height": height,
        "processor": "Apex Video Processor",
        "analysis_ready": True
    }
