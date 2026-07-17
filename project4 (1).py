import cv2
import pytesseract

# Set the path to Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

print("====================================")
print(" AI IMAGE & TEXT RECOGNITION SYSTEM ")
print("====================================")

image_path = input("Enter image path: ")

# Read image
image = cv2.imread(image_path)

if image is None:
    print("Image not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Extract text
text = pytesseract.image_to_string(gray)

print("\n----------- Extracted Text -----------\n")
print(text)

# Show image
cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()