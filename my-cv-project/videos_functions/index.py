import cv2

Cap = cv2.VideoCapture(0)

while True:
    ret,frame = Cap.read()

    if not ret:
        print("Cloud not read frame")
        break
    cv2.imshow("webcam Show",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Qutting....")
        break

Cap.release()
cv2.destroyAllWindows()