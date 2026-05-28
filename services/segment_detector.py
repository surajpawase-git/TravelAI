import os
import json
from collections import defaultdict

from moviepy.video.io.VideoFileClip import VideoFileClip


# =========================================
# LOAD FRAME METADATA
# =========================================

def load_metadata(json_path):

    with open(json_path, "r") as file:

        data = json.load(file)

    return data


# =========================================
# GROUP GOOD FRAMES
# =========================================

def detect_cinematic_segments(results):

    grouped = defaultdict(list)

    # =====================================
    # GROUP BY VIDEO
    # =====================================

    for item in results:

        if item["scenic_score"] < 6.5:
            continue

        frame_path = item["frame_path"]

        json_path = frame_path.replace(
            ".jpg",
            ".json"
        )

        if not os.path.exists(json_path):
            continue

        metadata = load_metadata(
            json_path
        )

        video_path = metadata["video_path"]

        timestamp = metadata["timestamp"]

        grouped[video_path].append(
            timestamp
        )

    # =====================================
    # BUILD SEGMENTS
    # =====================================

    segments = []

    for video_path, timestamps in grouped.items():

        timestamps.sort()

        if len(timestamps) == 0:
            continue

        start = timestamps[0]

        previous = timestamps[0]

        for current in timestamps[1:]:

            # =============================
            # CONTINUOUS SEGMENT
            # =============================

            if current - previous <= 1.0:

                previous = current

            else:

                segments.append({

                    "video_path": video_path,

                    "start": start,

                    "end": previous
                })

                start = current

                previous = current

        # =================================
        # FINAL SEGMENT
        # =================================

        segments.append({

            "video_path": video_path,

            "start": start,

            "end": previous
        })

    return segments


# =========================================
# EXPORT VIDEO SEGMENTS
# =========================================

def export_video_segments(segments):

    export_folder = "outputs/video_segments"

    os.makedirs(
        export_folder,
        exist_ok=True
    )

    print("\n===================================")
    print("EXPORTING VIDEO SEGMENTS")
    print("===================================\n")

    segment_count = 0

    for segment in segments:

        duration = (
            segment["end"] -
            segment["start"]
        )

        # =================================
        # SKIP VERY SHORT SEGMENTS
        # =================================

        if duration < 2:
            continue

        video_path = segment["video_path"]

        start = segment["start"]

        end = segment["end"]

        try:

            clip = VideoFileClip(
                video_path
            )

            subclip = clip.subclipped(
                start,
                end
            )

            output_filename = os.path.join(

                export_folder,

                f"segment_{segment_count}.mp4"
            )

            subclip.write_videofile(

                output_filename,

                codec="libx264",

                audio_codec="aac",

                logger=None
            )

            print(
                f"EXPORTED: "
                f"{output_filename}"
            )

            segment_count += 1

            clip.close()

        except Exception as e:

            print(
                f"ERROR EXPORTING:\n"
                f"{video_path}"
            )

            print(e)

    print("\n===================================")
    print(f"TOTAL SEGMENTS: {segment_count}")
    print("===================================\n")