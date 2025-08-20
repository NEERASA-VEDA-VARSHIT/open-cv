import cv2
import numpy as np
print("Package Imported")

# img = cv2.imread("Resources/40459.jpg")
# cv2.imshow("Output", img)
# cv2.waitKey(0)

cap = cv2.VideoCapture("0") # 0 is the default camera 
cap.set(3, 640) # 3 is the width of the video
cap.set(4, 480) # 4 is the height of the video
cap.set(10, 100) # 10 is the brightness of the video

while True:
    success, img = cap.read()
    cv2.imshow("Video", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

kernel = np.ones((5, 5), np.uint8)

img = cv2.imread("Resources/40459.jpg")
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
imgBlur = cv2.GaussianBlur(imgGray, (7, 7), 0)
imgCanny = cv2.Canny(imgBlur, 50, 50)
imgDialation = cv2.dilate(imgCanny, kernel, iterations=1)
imgEroded = cv2.erode(imgDialation, kernel, iterations=1)

cv2.imshow("Gray Image", imgGray)
cv2.imshow("Blur Image", imgBlur)
cv2.imshow("Canny Image", imgCanny)
cv2.imshow("Dialation Image", imgDialation)
cv2.imshow("Eroded Image", imgEroded)
cv2.waitKey(0)
