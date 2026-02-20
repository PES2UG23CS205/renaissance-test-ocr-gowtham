from PIL import Image, ImageDraw
import easyocr

# create a simple image with text
img = Image.new("RGB", (400, 120), color=(255, 255, 255))
draw = ImageDraw.Draw(img)
draw.text((10, 40), "Hello OCR Test", fill=(0, 0, 0))
img.save("test.png")

# run OCR
# reader = easyocr.Reader(['en'])
reader = easyocr.Reader(['en'], verbose=False)
result = reader.readtext("test.png", detail=0)

print("OCR RESULT:", result)