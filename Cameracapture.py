import cv2

Capturedevice = cv2.VideoCapture(0)

if not Capturedevice.isOpened():
    print("Failed to open camera!")
    exit()
while True:
    ret,frame = Capturedevice.read()
    if not ret:
        print("Failed to capture frame")
        break
    cv2.imshow("Camera",frame)
    if cv2.waitKey(1) & 0XFF == ord('q'):
        break
Capturedevice.release()
