import os
import shutil


# =========================================
# STORY CATEGORY RULES
# =========================================

OPENING_TAGS = [
    "drone shot",
    "mountain",
    "skyline",
    "scenic landscape",
    "sunrise"
]

MOVEMENT_TAGS = [
    "roadtrip",
    "train journey",
    "street",
    "bridge",
    "boat"
]

EXPERIENCE_TAGS = [
    "cafe",
    "food",
    "market",
    "architecture",
    "village"
]

EMOTIONAL_TAGS = [
    "sunset",
    "rain",
    "ocean",
    "lake",
    "nature"
]

ENDING_TAGS = [
    "night view",
    "sunset",
    "skyline",
    "clouds"
]


# =========================================
# DETERMINE STORY ROLE
# =========================================

def get_story_role(tags):

    tag_list = tags.split(",")

    # =============================
    # OPENING
    # =============================

    for tag in tag_list:

        if tag in OPENING_TAGS:
            return "01_opening"

    # =============================
    # MOVEMENT
    # =============================

    for tag in tag_list:

        if tag in MOVEMENT_TAGS:
            return "02_movement"

    # =============================
    # EXPERIENCE
    # =============================

    for tag in tag_list:

        if tag in EXPERIENCE_TAGS:
            return "03_experience"

    # =============================
    # EMOTIONAL
    # =============================

    for tag in tag_list:

        if tag in EMOTIONAL_TAGS:
            return "04_emotional"

    # =============================
    # ENDING
    # =============================

    for tag in tag_list:

        if tag in ENDING_TAGS:
            return "05_ending"

    return "06_misc"


# =========================================
# BUILD REEL STORY
# =========================================

def build_reel_story(results):

    export_folder = "outputs/reel_story"

    os.makedirs(
        export_folder,
        exist_ok=True
    )

    story_timeline = []

    used_frames = set()

    print("\n===================================")
    print("BUILDING REEL STORY")
    print("===================================\n")

    # =====================================
    # SORT BY SCENIC SCORE
    # =====================================

    sorted_results = sorted(

        results,

        key=lambda x: x["scenic_score"],

        reverse=True
    )

    # =====================================
    # PICK BEST UNIQUE STORY ITEMS
    # =====================================

    for item in sorted_results:

        frame_path = item["frame_path"]

        tags = item["tags"]

        scenic_score = item["scenic_score"]

        # Skip weak frames
        if scenic_score < 7:
            continue

        # Avoid duplicate nearby frames
        filename = os.path.basename(
            frame_path
        )

        frame_id = filename.split(".")[0]

        if frame_id in used_frames:
            continue

        used_frames.add(frame_id)

        # =================================
        # STORY ROLE
        # =================================

        role = get_story_role(
            tags
        )

        # =================================
        # COPY TO STORY FOLDER
        # =================================

        role_folder = os.path.join(
            export_folder,
            role
        )

        os.makedirs(
            role_folder,
            exist_ok=True
        )

        destination = os.path.join(
            role_folder,
            filename
        )

        shutil.copy2(
            frame_path,
            destination
        )

        story_timeline.append({

            "role": role,

            "frame": filename,

            "tags": tags,

            "score": scenic_score
        })

        print(f"ADDED TO STORY: {filename}")

    # =====================================
    # GENERATE TIMELINE FILE
    # =====================================

    timeline_path = os.path.join(

        export_folder,

        "story_timeline.txt"
    )

    with open(timeline_path, "w") as file:

        file.write("TRAVEL REEL STORY\n\n")

        for item in story_timeline:

            file.write(
                f"{item['role']} | "
                f"{item['frame']} | "
                f"{item['tags']} | "
                f"score={item['score']}\n"
            )

    print("\n===================================")
    print("REEL STORY CREATED")
    print("===================================\n")