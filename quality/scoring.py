"""
scoring.py

Calculates a composite fingerprint quality score (0–100)
"""

def calculate_quality_score(results):
    """
    Calculate overall quality score based on
    blur, brightness, glare, ROI and ridge clarity.
    """

    score = 0

    # -------- Blur (25 points) --------
    if not results["blur"]["is_blurry"]:
        score += 25

    # -------- Brightness (20 points) --------
    if (
        not results["brightness"]["too_dark"]
        and
        not results["brightness"]["too_bright"]
    ):
        score += 20

    # -------- Glare (15 points) --------
    if not results["glare"]["has_glare"]:
        score += 15

    # -------- ROI (20 points) --------
    if results["roi"]["roi_complete"]:
        score += 20

    # -------- Ridge (20 points) --------
    if results["ridge"]["ridges_clear"]:
        score += 20

    return score