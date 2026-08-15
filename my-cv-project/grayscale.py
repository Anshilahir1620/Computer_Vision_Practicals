import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Gray Image", gray)   
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded")