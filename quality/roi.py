
import cv2
import numpy as np


def check_roi_completeness(image_bgr,
                           threshold=0.15):

    gray = cv2.cvtColor(image_bgr,
                        cv2.COLOR_BGR2GRAY)

    _, binary = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if len(contours) == 0:

        return {

            "roi_fraction": 0,

            "roi_complete": False

        }

    largest = max(contours,
                  key=cv2.contourArea)

    finger_area = cv2.contourArea(largest)

    image_area = image_bgr.shape[0] * image_bgr.shape[1]

    roi_fraction = finger_area / image_area

    roi_complete = roi_fraction > threshold

    return {

        "roi_fraction": round(float(roi_fraction),3),

        "roi_complete": bool(roi_complete)

    }