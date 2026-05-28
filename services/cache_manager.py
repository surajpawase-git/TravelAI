import os


# =========================================
# CACHE FILES
# =========================================

VIDEO_CACHE_FILE = "processed_videos.txt"

FRAME_CACHE_FILE = "processed_frames.txt"


# =========================================
# GENERIC CACHE LOADER
# =========================================

def load_cache(cache_file):

    if not os.path.exists(cache_file):

        with open(cache_file, "w") as file:
            pass

    with open(cache_file, "r") as file:

        data = file.read().splitlines()

    return data


# =========================================
# VIDEO CACHE FUNCTIONS
# =========================================

def is_video_processed(video_path):

    processed_videos = load_cache(
        VIDEO_CACHE_FILE
    )

    return video_path in processed_videos


def mark_video_processed(video_path):

    with open(VIDEO_CACHE_FILE, "a") as file:

        file.write(video_path + "\n")


# =========================================
# FRAME CACHE FUNCTIONS
# =========================================

def is_frame_processed(frame_path):

    processed_frames = load_cache(
        FRAME_CACHE_FILE
    )

    return frame_path in processed_frames


def mark_frame_processed(frame_path):

    with open(FRAME_CACHE_FILE, "a") as file:

        file.write(frame_path + "\n")