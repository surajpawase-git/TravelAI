import cv2
import os
import json

from pathlib import Path


# =========================================
# FRAME SETTINGS
# =========================================

FRAME_INTERVAL_SECONDS = 0.5


# =========================================
# EXTRACT FRAMES
# =========================================

def extract_frames(video_path, output_root_folder):

    print("\n===================================")
    print("PROCESSING VIDEO")
    print(video_path)
    print("===================================\n")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():

        print(f"ERROR OPENING VIDEO:\n{video_path}")

        return

    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps == 0:

        print("INVALID FPS DETECTED")

        return

    video_name = Path(video_path).stem

    video_output_folder = os.path.join(
        output_root_folder,
        video_name
    )

    os.makedirs(
        video_output_folder,
        exist_ok=True
    )

    frame_interval = int(
        fps * FRAME_INTERVAL_SECONDS
    )

    frame_count = 0

    saved_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        if frame_count % frame_interval == 0:

            timestamp_seconds = round(
                frame_count / fps,
                2
            )

            frame_filename = os.path.join(

                video_output_folder,

                f"frame_{saved_count}.jpg"
            )

            cv2.imwrite(
                frame_filename,
                frame
            )

            # =============================
            # SAVE METADATA
            # =============================

            metadata = {

                "video_path": video_path,

                "timestamp": timestamp_seconds
            }

            metadata_filename = os.path.join(

                video_output_folder,

                f"frame_{saved_count}.json"
            )

            with open(
                metadata_filename,
                "w"
            ) as json_file:

                json.dump(
                    metadata,
                    json_file,
                    indent=4
                )

            print(
                f"SAVED FRAME: "
                f"{frame_filename}"
            )

            saved_count += 1

        frame_count += 1

    cap.release()

    print("\n===================================")
    print(f"TOTAL FRAMES SAVED: {saved_count}")
    print("===================================\n")