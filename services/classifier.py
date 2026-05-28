from transformers import pipeline
import os

from services.scorer import (
    calculate_scenic_score
)

from services.database_manager import (
    save_frame_analysis,
    frame_exists
)


print("\n===================================")
print("LOADING TRAVEL AI CLASSIFIER...")
print("FIRST RUN MAY TAKE TIME")
print("===================================\n")


# =========================================
# LOAD CLIP MODEL
# =========================================

classifier = pipeline(
    task="zero-shot-image-classification",
    model="openai/clip-vit-base-patch32"
)


# =========================================
# TRAVEL LABELS
# =========================================

TRAVEL_LABELS = [

    "mountain",
    "snow",
    "lake",
    "river",
    "waterfall",
    "forest",
    "beach",
    "ocean",
    "sunset",
    "sunrise",
    "roadtrip",
    "train journey",
    "city",
    "village",
    "temple",
    "cafe",
    "food",
    "night view",
    "rain",
    "nature",
    "adventure",
    "hiking",
    "drone shot",
    "scenic landscape",
    "travel photography",
    "vacation",
    "architecture",
    "bridge",
    "boat",
    "street",
    "market",
    "desert",
    "clouds",
    "skyline"
]


# =========================================
# CLASSIFY IMAGE
# =========================================

def classify_image(image_path):

    try:

        results = classifier(

            image_path,

            candidate_labels=TRAVEL_LABELS,

            multi_label=True
        )

        return results

    except Exception as e:

        print(f"\nERROR ANALYZING IMAGE:")
        print(image_path)

        print(e)

        return None


# =========================================
# CLASSIFY ALL FRAMES
# =========================================

def classify_all_frames(frames_root_folder):

    all_results = []

    for root, dirs, files in os.walk(frames_root_folder):

        for file in files:

            # =================================
            # ONLY JPG FILES
            # =================================

            if not file.lower().endswith(".jpg"):
                continue

            full_path = os.path.join(
                root,
                file
            )

            # =================================
            # SKIP IF EXISTS IN DATABASE
            # =================================

            if frame_exists(full_path):

                print("\n-----------------------------------")
                print("FRAME ALREADY ANALYZED")
                print(full_path)
                print("-----------------------------------")

                continue

            print("\n===================================")
            print("NEW FRAME DETECTED")
            print(full_path)
            print("===================================\n")

            # =================================
            # RUN AI CLASSIFICATION
            # =================================

            results = classify_image(
                full_path
            )

            if results is None:
                continue

            # =================================
            # EXTRACT LABELS + SCORES
            # =================================

            labels = []
            scores = []

            for item in results:

                labels.append(
                    item["label"]
                )

                scores.append(
                    item["score"]
                )

            # =================================
            # FILTER GOOD TAGS
            # =================================

            selected_tags = []

            for label, score in zip(labels, scores):

                if score >= 0.20:

                    selected_tags.append(label)

            # =================================
            # SAFETY FALLBACK
            # =================================

            if len(selected_tags) == 0:

                selected_tags.append(
                    labels[0]
                )

            top_label = selected_tags[0]

            # =================================
            # SCENIC SCORE
            # =================================

            scenic_scores = calculate_scenic_score(
                full_path
            )

            if scenic_scores is None:
                continue

            # =================================
            # TAG STRING
            # =================================

            tags_string = ",".join(
                selected_tags
            )

            # =================================
            # FINAL ANALYSIS OBJECT
            # =================================

            analysis_data = {

                "frame_path": full_path,

                "top_label": top_label,

                "tags": tags_string,

                "confidence": round(
                    scores[0],
                    3
                ),

                "sharpness": scenic_scores["sharpness"],

                "brightness": scenic_scores["brightness"],

                "scenic_score": scenic_scores["final_score"]
            }

            # =================================
            # PRINT RESULTS
            # =================================

            print(f"TOP LABEL: {top_label}")

            print(f"CONFIDENCE: {scores[0]:.2f}")

            print(f"SCENIC SCORE: {scenic_scores['final_score']}/10")

            print("\nSELECTED TAGS:")

            for tag in selected_tags:

                print(f"- {tag}")

            # =================================
            # SAVE TO DATABASE
            # =================================

            save_frame_analysis(
                analysis_data
            )

            print("\nSAVED TO DATABASE")

            all_results.append(
                analysis_data
            )

    return all_results