import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

if image is not None:
    resizeimg = cv2.resize(image, (500,500)) #width and Hight
    cv2.imshow("origenal Image", image)
    cv2.imshow("resize Image", resizeimg)      
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded")