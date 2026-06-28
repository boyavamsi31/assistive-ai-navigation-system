import easyocr
import cv2

img = cv2.imread("test.png")

if img is None:
    print("Image not found")
    exit()

reader = easyocr.Reader(['en'])

results = reader.readtext(img)

print("Raw Results:")
print(results)

print("\nDetected Text:")

for result in results:
    text = result[1].replace("|", "")
    print(text)