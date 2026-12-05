def get_video_info(video_path=None):
    """
    Return video processing information.

    Parameters
    ----------
    video_path : str, optional
        Path to uploaded video.

    Returns
    -------
    dict
    """

    return {
        "status": "ready",
        "video_path": video_path,
        "frames": "unknown",
        "duration": "unknown",
        "fps": "unknown",
        "processor": "Apex Video Processor",
        "analysis_ready": True
    }
