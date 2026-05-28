import os
import shutil


# =========================================
# EXPORT BEST FRAMES
# =========================================

def export_best_frames(results):

    export_root = "outputs/best_frames"

    os.makedirs(
        export_root,
        exist_ok=True
    )

    print("\n===================================")
    print("EXPORTING BEST FRAMES")
    print("===================================\n")

    exported_count = 0

    for item in results:

        scenic_score = item["scenic_score"]

        # =================================
        # EXPORT ONLY GOOD FRAMES
        # =================================

        if scenic_score < 6.5:
            continue

        source_path = item["frame_path"]

        tags = item["tags"].split(",")

        filename = os.path.basename(
            source_path
        )

        # =================================
        # EXPORT INTO MULTIPLE TAG FOLDERS
        # =================================

        for tag in tags:

            safe_tag = tag.replace(
                " ",
                "_"
            )

            tag_folder = os.path.join(

                export_root,

                safe_tag
            )

            os.makedirs(
                tag_folder,
                exist_ok=True
            )

            destination_path = os.path.join(

                tag_folder,

                filename
            )

            shutil.copy2(

                source_path,

                destination_path
            )

        exported_count += 1

        print(f"EXPORTED: {filename}")

    print("\n===================================")
    print(f"TOTAL FRAMES EXPORTED: {exported_count}")
    print("===================================\n")