import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    camer, frame = cap.read()
    if not camer:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (7, 7), 0)

    thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 21, 25)

    kernel = np.ones((3, 3), np.uint8)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)


    contours, i = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


    h, w = frame.shape[:2]
    c_x, c_y = w // 2, h // 2
    t_left = (c_x - 100, c_y - 100)
    b_right = (c_x + 100, c_y + 100)

    marker_detected = False

    for cnt in contours:
        area = cv2.contourArea(cnt)


        if 50 < area < 20000:
            peri = cv2.arcLength(cnt, True)
            if peri == 0: continue


            circularity = 4 * np.pi * (area / (peri * peri))


            if circularity > 0.6:
                M = cv2.moments(cnt)
                if M["m00"] != 0:
                    cX = int(M["m10"] / M["m00"])
                    cY = int(M["m01"] / M["m00"])


                    cv2.drawContours(frame, [cnt], -1, (0, 255, 0), 3)
                    cv2.circle(frame, (cX, cY), 5, (0, 0, 255), -1)


                    if (t_left[0] < cX < b_right[0]) and (t_left[1] < cY < b_right[1]):
                        marker_detected = True


    color = (0, 255, 0) if marker_detected else (0, 0, 255)
    cv2.rectangle(frame, t_left, b_right, color, 2)

    status = "LOCKED" if marker_detected else "SEARCHING..."
    cv2.putText(frame, status, (t_left[0], t_left[1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)


    cv2.imshow('Main Camera', frame)

    if cv2.waitKey(1) & 0xFF == ord(' '):
        break

cap.release()
cv2.destroyAllWindows()