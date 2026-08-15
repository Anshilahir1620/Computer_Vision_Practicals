import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

if image is not None:
    cropped = image[100:800,50:550]
    cv2.imshow("Cropped Image", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded")