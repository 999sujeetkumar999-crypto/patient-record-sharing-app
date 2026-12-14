from ocr_engine import extract_image_text

image_path = "sample_report.png"

try:
    text = extract_image_text(image_path)

    print("\n--- IMAGE OCR RESULT ---\n")
    print(text)

    if not text.strip():
        print("No text detected")

except Exception as e:
    print("Error:", e)