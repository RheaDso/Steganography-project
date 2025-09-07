import cv2
cap = cv2.VideoCapture('secret_video.mp4')
cv2.namedWindow('player', cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty('player', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow('player', frame)
    if cv2.waitKey(int(1000/30)) & 0xFF == ord('q'):  # press q to quit
        break

cap.release()
cv2.destroyAllWindows()