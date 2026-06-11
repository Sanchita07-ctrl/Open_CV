import cv2

# Read image
img = cv2.imread("fifth_image.png")

if img is None:
    print("Image not found!")
    exit()

# Split channels (BGR)
b, g, r = cv2.split(img)

# Show channels
cv2.imshow("Blue Channel", b)
cv2.imshow("Green Channel", g)
cv2.imshow("Red Channel", r)

# Remove Green channel
g_removed = g * 0

# Merge remaining channels
merged = cv2.merge((b, g_removed, r))

# Show merged image
cv2.imshow("Merged Without Green", merged)

# Save outputs
cv2.imwrite("blue_channel.png", b)
cv2.imwrite("green_channel.png", g)
cv2.imwrite("red_channel.png", r)
cv2.imwrite("merged_without_green.png", merged)

print("Images saved successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()