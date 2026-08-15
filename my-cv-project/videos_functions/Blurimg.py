import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

blurred_img = cv2.GaussianBlur(image,(23,23),9)
cv2.imshow("orignal image",image)
cv2.imshow("Blur image",blurred_img)

cv2.waitKey(0)
cv2.destroyAllWindows()