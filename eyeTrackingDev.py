# https://github.com/octerry/tv-head
# Code by Octerry
# Made On Earth By Humans

import cv2
import numpy as np

START = {"x":80,"y":40}
SIZE = {"x":480-START["x"],"y":280-START["y"]}

mid = {"x":None,"y":None}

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

    # Centre pondéré des pixels les plus sombres
    ys, xs = np.where(gray < 35)
    if xs.size > 0:
        weights = (gray[ys, xs]).astype(np.float64)
        total_weight = weights.sum()

        if total_weight > 0:
            cx = int(round(np.sum(xs * weights) / total_weight))
            cy = int(round(np.sum(ys * weights) / total_weight))
        else:
            cx = int(round(np.mean(xs)))
            cy = int(round(np.mean(ys)))
    else:
        cx = 0
        cy = 0
    print('-')
    print(cx, cy)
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