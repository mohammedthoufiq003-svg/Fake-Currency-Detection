from ocr import extract_text
from security import check_security_features

def detect_currency(image_path):

    # OCR text extraction
    text = extract_text(image_path)

    # Image quality check
    security = check_security_features(image_path)

    text = text.upper()

    keywords = [
        "RESERVE BANK OF INDIA",
        "RBI",
        "MAHATMA",
        "RUPEES",
        "INDIA"
    ]

    score = 0

    for word in keywords:
        if word in text:
            score += 1

    if security and score >= 2:
        return "Likely Genuine", 96.4
    elif score >= 1:
        return "Possibly Genuine", 82.5
    else:
        return "Suspicious - Manual Verification Required", 68.3
