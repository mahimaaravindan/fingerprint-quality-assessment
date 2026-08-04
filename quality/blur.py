import cv2


def check_blur(image_bgr, threshold=10.0):

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    blur_score = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    is_blurry = bool(blur_score < threshold)

    return {

    "blur_score": round(float(blur_score),2),

    "is_blurry": bool(is_blurry)

}