from services.scanner import scan_media
from services.extractor import extract_frames
from services.classifier import classify_all_frames
from services.segment_detector import (
    detect_cinematic_segments,
    export_video_segments
)

from services.story_engine import (
    build_reel_story
)

from services.cache_manager import (
    is_video_processed,
    mark_video_processed
)

from services.database_manager import (
    initialize_database,
    load_all_analysis
)

from services.exporter import (
    export_best_frames
)


# =========================================
# INITIALIZE DATABASE
# =========================================

initialize_database()


# =========================================
# LOCAL MEDIA FOLDER
# =========================================

TRAVEL_MEDIA_PATH = "media"


# =========================================
# FRAME OUTPUT FOLDER
# =========================================

FRAME_OUTPUT_FOLDER = "extracted_frames"


# =========================================
# SCAN MEDIA
# =========================================

files = scan_media(TRAVEL_MEDIA_PATH)


# =========================================
# FILTER VIDEO FILES
# =========================================

video_extensions = [
    ".mp4",
    ".mov",
    ".avi",
    ".mkv"
]

video_files = []

for file in files:

    lower_file = file.lower()

    if lower_file.endswith(tuple(video_extensions)):
        video_files.append(file)


# =========================================
# PROCESS NEW VIDEOS
# =========================================

for video in video_files:

    if is_video_processed(video):

        print("\n-----------------------------------")
        print("SKIPPING OLD VIDEO")
        print(video)
        print("-----------------------------------")

        continue

    print("\n===================================")
    print("NEW VIDEO FOUND")
    print(video)
    print("===================================\n")

    extract_frames(
        video,
        FRAME_OUTPUT_FOLDER
    )

    mark_video_processed(video)


# =========================================
# AI ANALYSIS
# =========================================

print("\n===================================")
print("STARTING AI ANALYSIS")
print("===================================\n")

classify_all_frames(
    FRAME_OUTPUT_FOLDER
)


# =========================================
# LOAD DATABASE RESULTS
# =========================================

results = load_all_analysis()


# =========================================
# SHOW TOP RESULTS
# =========================================

print("\n===================================")
print("TOP CINEMATIC FRAMES")
print("===================================\n")

for item in results[:20]:

    print("\n-----------------------------")

    print(f"IMAGE: {item['frame_path']}")

    print(f"TOP LABEL: {item['top_label']}")

    print(f"TAGS: {item['tags']}")

    print(f"SCENIC SCORE: {item['scenic_score']}/10")

    print(f"SHARPNESS: {item['sharpness']}")

    print(f"BRIGHTNESS: {item['brightness']}")


# =========================================
# EXPORT BEST FRAMES
# =========================================

export_best_frames(results)


print("\n===================================")
print("TRAVEL AI PIPELINE COMPLETED")
print("===================================\n")

# =========================================
# DETECT VIDEO SEGMENTS
# =========================================

segments = detect_cinematic_segments(
    results
)


# =========================================
# EXPORT VIDEO CLIPS
# =========================================

export_video_segments(
    segments
)

# =========================================
# BUILD REEL STORY
# =========================================

build_reel_story(
    results
)