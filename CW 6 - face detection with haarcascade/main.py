
import cv2

image = cv2.imread("image.png")
image2 = cv2.imread("image2.png")

# - loading haarcascade classifier
faceDetection = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

grayImage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# - getting each face data as list
# - each face data has a sublist of the x,y coordinate of the left top corner and the width and height
faceData = faceDetection.detectMultiScale(grayImage)
#print(faceData)

# - drawing a rectangle around every face
for (x,y,w,h) in faceData:
    cv2.rectangle(image, (x,y), (x + w, y + h), (0,0,255), 5)

grayImage2 = cv2.cvtColor(image2, cv2.COLOR_BGR2GRAY)
faceData2 = faceDetection.detectMultiScale(grayImage2)
#print(faceData2)

for (x,y,w,h) in faceData2:
    cv2.rectangle(image2, (x,y), (x + w, y + h), (0,0,255), 5)

cv2.imshow("person", image)
cv2.imshow("multiple people", image2)

cv2.waitKey(0)
cv2.destroyAllWindows()