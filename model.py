import cv2
import numpy as np

def detect_currency(image_path):
    # Read image
    image = cv2.imread(image_path)

    if image is None:
        return "Invalid Image", 0

    # Convert to Gray
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Blur Detection (Variance of Laplacian)
    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Edge Detection
    edges = cv2.Canny(gray, 100, 200)
    edge_count = np.sum(edges > 0)

    # Demo Logic
    if blur_score > 150 and edge_count > 5000:
        result = "Original Currency"
        confidence = 94.8
    else:
        result = "Fake Currency"
        confidence = 87.6

    return result, confidence
