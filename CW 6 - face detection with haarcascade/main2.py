
import cv2

camera = cv2.VideoCapture(0)

while True:
    if not camera.isOpened():
        print("There is no camera or video to detect faces in!")
        break
    status, frame = camera.read()
    if not status:
        print("There is nothing to detect!")
        break
    cv2.imshow("frame", frame)
    key = cv2.waitKey(10)
    if key == 32:
        exit()

camera.release()
cv2.destroyAllWindows()
    