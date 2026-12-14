
from PIL import Image, ImageDraw

image = Image.new("RGB", (1000, 500), "white")
draw = ImageDraw.Draw(image)

draw.text((50, 50), "SAMPLE MEDICAL REPORT", fill="black")
draw.text((50, 130), "Patient Name: Demo Patient", fill="black")
draw.text((50, 190), "Hemoglobin: 13.5 g/dL", fill="black")
draw.text((50, 250), "Glucose: 95 mg/dL", fill="black")
draw.text((50, 310), "Report Status: Normal", fill="black")

image.save("sample_report.png")

print("Sample image created successfully!")
