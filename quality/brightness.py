"""
brightness.py

Checks image brightness.
"""

import cv2
import numpy as np


def check_brightness(

        image_bgr,

        dark_threshold=50,

        bright_threshold=210

):
    """
    Returns brightness statistics.
    """

    gray = cv2.cvtColor(

        image_bgr,

        cv2.COLOR_BGR2GRAY

    )

    brightness = np.mean(gray)

    too_dark = brightness < dark_threshold

    too_bright = brightness > bright_threshold

    return {

        "brightness": round(float(brightness), 2),

        "too_dark": bool(too_dark),

        "too_bright": bool(too_bright)

    }