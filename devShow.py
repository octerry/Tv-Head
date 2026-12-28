import cv2

webcam = cv2.VideoCapture(1)
ret, frame = webcam.read()

while True :
    ret, frame = webcam.read()
    frame = frame[:,80:]
    cv2.imshow('frame', frame)

    #on dit au logiciel d'attendre que la touche "q" soit pressée pour arrêter >
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break