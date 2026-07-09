import easyocr
import os

# Load EasyOCR model only once
reader = easyocr.Reader(['en'], gpu=False)

def extract_text(image_path):
    """
    Extract text from the uploaded currency image.
    Returns extracted text as a single string.
    """

    # Check image exists
    if not os.path.exists(image_path):
        return ""

    try:
        # OCR
        result = reader.readtext(image_path)

        extracted_text = ""

        for detection in result:
            text = detection[1]
            extracted_text += text + " "

        return extracted_text.strip()

    except Exception as e:
        print("OCR Error:", e)
        return ""
