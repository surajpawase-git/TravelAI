import cv2
import numpy as np


# =========================================
# BLUR SCORE
# =========================================

def calculate_sharpness(image):

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    variance = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    return variance


# =========================================
# BRIGHTNESS SCORE
# =========================================

def calculate_brightness(image):

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    brightness = np.mean(gray)

    return brightness


# =========================================
# FINAL SCENIC SCORE
# =========================================

def calculate_scenic_score(image_path):

    image = cv2.imread(image_path)

    if image is None:

        print(f"ERROR LOADING IMAGE:\n{image_path}")

        return None

    # =============================
    # SHARPNESS
    # =============================

    sharpness = calculate_sharpness(image)

    # Normalize sharpness
    sharpness_score = min(
        sharpness / 100,
        10
    )

    # =============================
    # BRIGHTNESS
    # =============================

    brightness = calculate_brightness(image)

    # Normalize brightness
    brightness_score = min(
        brightness / 25,
        10
    )

    # =============================
    # FINAL WEIGHTED SCORE
    # =============================

    final_score = (
        sharpness_score * 0.7 +
        brightness_score * 0.3
    )

    return {

        "sharpness": round(sharpness_score, 2),

        "brightness": round(brightness_score, 2),

        "final_score": round(final_score, 2)
    }