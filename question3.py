import cv2

# Read PNG image
image = cv2.imread("image.png")

if image is None:
    print("Image not found!")
    exit()

# Remove noise
denoised = cv2.medianBlur(image, 5)

# Get dimensions
height, width, channels = image.shape

# Calculate pixels
total_pixels = height * width

print("Width :", width)
print("Height:", height)
print("Total Pixels:", total_pixels)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Denoised Image", denoised)

# Save denoised image
cv2.imwrite("denoised_image.png", denoised)

cv2.waitKey(0)
cv2.destroyAllWindows()
