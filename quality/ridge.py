"""
ridge.py

Measures fingerprint ridge clarity
using Gabor Filter.
"""

import cv2
import numpy as np


def check_ridge_clarity(image_bgr,
                        threshold=100):

    gray = cv2.cvtColor(
        image_bgr,
        cv2.COLOR_BGR2GRAY
    )

    kernel = cv2.getGaborKernel(

        (21,21),

        5,

        np.pi/4,

        10,

        0.5,

        0,

        ktype=cv2.CV_32F

    )

    filtered = cv2.filter2D(

        gray,

        cv2.CV_8UC3,

        kernel

    )

    ridge_score = filtered.var()

    ridges_clear = ridge_score > threshold

    return {

        "ridge_score": round(float(ridge_score),2),

        "ridges_clear": bool(ridges_clear)

    }