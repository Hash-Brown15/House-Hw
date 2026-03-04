import cv2

landscape = cv2.imread("/Users/jinheppell/Desktop/Coding/Coding Homework/House hw/landscape.jpg")

cv2.line(landscape,(400,260),(450,200),(0,0,0),4)
cv2.line(landscape,(450,200),(500,260),(0,0,0),4)
cv2.rectangle(landscape,(400,260),(500,377),(0,0,0),4)
cv2.rectangle(landscape,(400,320),(430,377),(0,0,0),4)
cv2.circle(landscape,(410,349),4,(0,0,0),-1)
cv2.imshow("House Result",landscape)


cv2.waitKey(0)
cv2.destroyAllWindows()