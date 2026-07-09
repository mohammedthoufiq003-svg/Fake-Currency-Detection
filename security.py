import cv2
import numpy as np

def check_security_features(image_path):
    """
    Basic image quality and security feature analysis.
    Returns True if image passes minimum quality checks.
    """

    image = cv2.imread(image_path)

    if image is None:
        return False

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Blur detection
    blur_value = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Edge detection
    edges = cv2.Canny(gray, 100, 200)
    edge_count = np.count_nonzero(edges)

    # Brightness
    brightness = np.mean(gray)

    print("Blur:", blur_value)
    print("Edges:", edge_count)
    print("Brightness:", brightness)

    # Basic validation
    if blur_value > 120 and edge_count > 4000 and brightness > 60:
        return True

    return False
