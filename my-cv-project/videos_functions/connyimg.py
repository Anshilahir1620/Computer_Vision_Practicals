import cv2

image = cv2.imread("anshil.png", cv2.IMREAD_GRAYSCALE)  
edges = cv2.Canny(image, 100, 200)
cv2.imshow("orignal image", image)
cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()