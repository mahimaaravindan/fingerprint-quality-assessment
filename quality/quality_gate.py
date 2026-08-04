"""
quality_gate.py

Main pipeline for fingerprint quality assessment.
"""

import cv2

from quality.blur import check_blur
from quality.brightness import check_brightness
from quality.glare import check_glare
from quality.roi import check_roi_completeness
from quality.ridge import check_ridge_clarity
from quality.scoring import calculate_quality_score


def quality_gate(image_path):
    """
    Main quality assessment function.

    Parameters
    ----------
    image_path : str

    Returns
    -------
    dict
    """

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(
            f"Cannot load image: {image_path}"
        )

    # -------------------
    # Individual Checks
    # -------------------

    blur = check_blur(image)

    brightness = check_brightness(image)

    glare = check_glare(image)

    roi = check_roi_completeness(image)

    ridge = check_ridge_clarity(image)

    results = {

        "blur": blur,

        "brightness": brightness,

        "glare": glare,

        "roi": roi,

        "ridge": ridge

    }

    score = calculate_quality_score(results)

    passed = score >= 60

    # -------------------
    # Guidance
    # -------------------

    guidance = []

    if blur["is_blurry"]:
        guidance.append(
            "Image is blurry. Hold your hand steady."
        )

    if brightness["too_dark"]:
        guidance.append(
            "Image is too dark. Increase lighting."
        )

    if brightness["too_bright"]:
        guidance.append(
            "Image is too bright. Reduce lighting."
        )

    if glare["has_glare"]:
        guidance.append(
            "Glare detected. Avoid direct light."
        )

    if not roi["roi_complete"]:
        guidance.append(
            "Move finger closer to the camera."
        )

    if not ridge["ridges_clear"]:
        guidance.append(
            "Fingerprint ridges are unclear."
        )

    if len(guidance) == 0:
        guidance.append(
            "Good capture. Ready for processing."
        )

    return {

        "passed": passed,

        "composite_score": score,

        "blur": blur,

        "brightness": brightness,

        "glare": glare,

        "roi": roi,

        "ridge": ridge,

        "guidance": guidance

    }