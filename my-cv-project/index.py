import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

if image is not None:
    cv2.imshow("image Showing",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded")
