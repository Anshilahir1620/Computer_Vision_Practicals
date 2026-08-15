import cv2

image_path = "anshil.png" 
image = cv2.imread(image_path)

if image is not None:
    p1 = (100,200)
    p2 = (1050,650)
    color = (255,0,0)
    thikness=4
    # cv2.line(image,p1,p2,color,thikness)
    cv2.rectangle(image,p1,p2,color,thikness)
    cv2.imshow("line drow Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 
else:
    print("Image not loaded")