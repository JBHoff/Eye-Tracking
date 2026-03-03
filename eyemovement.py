import cv2
import numpy as np

cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    roi = frame[120: 300, 400:600]
    #groi = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB) #BLUE
    groi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    groi = cv2.GaussianBlur(groi, (7, 7), 0)


    _, threshold = cv2.threshold(groi, 5, 255, cv2.THRESH_BINARY_INV)
    contours, hierarchy =cv2.findContours(threshold, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        cv2.drawContours(roi, [cnt], -1, (0,0,260), 3)


    #cv2.imshow("Frame", frame)
    cv2.imshow("THRESHOLD", threshold)
    #cv2.imshow("gray roi",groi)
    cv2.imshow("roi", roi)
    key = cv2.waitKey(30)
    if key == 27:
        break
cv2.destroyAllWindows()