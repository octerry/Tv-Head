# https://github.com/octerry/Vox
# Code by Octerry
# Made On Earth By Humans

import cv2
import numpy as np

SIZE = {"x":370,"y":260}
START = {"x":120,"y":50}

mid = {"x":None,"y":None}

max_cameras = 10
available = []
webcam = cv2.VideoCapture(1)

ret, frame = webcam.read()
height, length = frame.shape[:2]
print(height, length)

# on créé une boucle
while(True):
    #on recupere frame par frame
    ret, frame = webcam.read()
    frame = frame[:,80:]

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    _, threshold = cv2.threshold(gray, 35, 255, cv2.THRESH_BINARY_INV)

    # Position moyenne de tous les pixels blancs du masque
    ys, xs = np.where(threshold > 0)
    kernel_size = 31
    density = cv2.boxFilter(
        threshold,
        ddepth=-1,
        ksize=(kernel_size, kernel_size),
        normalize=True
    )

    _, max_value, _, (cx, cy) = cv2.minMaxLoc(density)
    posX = max((cx-START["x"]),0)
    posX /= SIZE["x"]
    posX = min(posX,1)
    posY = max((cy-START["y"]),0)
    posY /= SIZE["y"]
    posY = min(posY,1)
    if (round(posX,2) > 0 and round(posY,2) > 0) :
        print(round(posX,2),round(posY,2))
    cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

    if mid["x"] == None :
        mid["x"] = posX
        mid["y"] = posY

    # on affiche le frame
    cv2.imshow("threshold", threshold)
    cv2.imshow('frame', frame)

    #on dit au logiciel d'attendre que la touche "q" soit pressée pour arrêter >
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    if cv2.waitKey(1) & 0xFF == ord('f'):
        mid["x"] = posX
        mid["y"] = posY

webcam.release()
cv2.destroyAllWindows()