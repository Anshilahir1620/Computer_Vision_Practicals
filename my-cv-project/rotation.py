import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

if image is not None:
    (h,w) = image.shape[:2]
    center =(w//2,h//2)
    M = cv2.getRotationMatrix2D(center,40,0.5)
    rotated = cv2.warpAffine(image,M,(w,h))
    cv2.imshow("rotated  Image", rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 
else:
    print("Image not loaded")