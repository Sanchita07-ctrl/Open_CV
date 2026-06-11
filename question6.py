import cv2

# Start webcam
cap = cv2.VideoCapture(0)

# Initial blur kernel size
kernel_size = 5

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian Blur
    blurred = cv2.GaussianBlur(
        gray,
        (kernel_size, kernel_size),
        0
    )

    # Apply Canny Edge Detection
    edges = cv2.Canny(
        blurred,
        100,
        200
    )

    # Display kernel size
    cv2.putText(
        edges,
        f"Kernel Size: {kernel_size}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        255,
        2
    )

    cv2.putText(
        edges,
        "W = More Blur | S = Less Blur | Q = Quit",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        255,
        2
    )

    cv2.imshow(
        "Q6 - Blur Controlled Canny Edge Detection",
        edges
    )

    key = cv2.waitKey(1) & 0xFF

    # Increase blur
    if key == ord('w'):
        kernel_size += 2

        if kernel_size > 31:
            kernel_size = 31

    # Decrease blur
    elif key == ord('s'):
        kernel_size -= 2

        if kernel_size < 1:
            kernel_size = 1

        # Gaussian kernel must be odd
        if kernel_size % 2 == 0:
            kernel_size += 1

    # Quit
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()