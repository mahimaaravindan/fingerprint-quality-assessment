
import cv2
import numpy as np


def check_glare(image_bgr,
                 pixel_threshold=240,
                 glare_threshold=0.05):
   
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    bright_pixels = np.sum(gray > pixel_threshold)

    total_pixels = gray.size

    glare_fraction = bright_pixels / total_pixels

    has_glare = glare_fraction > glare_threshold

    return {

        "glare_fraction": round(float(glare_fraction), 4),

        "has_glare": bool(has_glare)

    }