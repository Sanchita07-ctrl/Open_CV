import cv2
import mediapipe as mp
import math

# MediaPipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
    max_num_hands=1
)

mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)

# LED state
led_on = False

# Prevent multiple toggles while fingers stay pinched
pinch_detected = False

# Distance threshold
THRESHOLD = 40

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            h, w, _ = frame.shape

            # Thumb tip = landmark 4
            thumb = hand_landmarks.landmark[4]

            # Index tip = landmark 8
            index = hand_landmarks.landmark[8]

            x1 = int(thumb.x * w)
            y1 = int(thumb.y * h)

            x2 = int(index.x * w)
            y2 = int(index.y * h)

            # Draw points
            cv2.circle(frame, (x1, y1), 10, (255, 0, 255), -1)
            cv2.circle(frame, (x2, y2), 10, (255, 0, 255), -1)

            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 255), 3)

            # Distance between thumb and index finger
            distance = math.hypot(x2 - x1, y2 - y1)

            cv2.putText(
                frame,
                f"Distance: {int(distance)}",
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

            # Toggle LED on pinch
            if distance < THRESHOLD and not pinch_detected:

                led_on = not led_on
                pinch_detected = True

            elif distance >= THRESHOLD:

                pinch_detected = False

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    # LED Indicator
    if led_on:

        color = (0, 255, 0)
        text = "LED ON"

    else:

        color = (0, 0, 255)
        text = "LED OFF"

    cv2.circle(frame, (100, 100), 40, color, -1)

    cv2.putText(
        frame,
        text,
        (50, 170),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

    cv2.imshow("Q7 - Virtual LED Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()