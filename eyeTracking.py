# https://github.com/octerry/Vox
# Code by Octerry
# Made On Earth By Humans

import cv2
import numpy as np

SIZE = {"x":370,"y":260}
START = {"x":120,"y":50}

class Camera :
    def __init__(self):
        self.mid = {"x":None,"y":None}
        self.lastPos = [1,1]

        self.max_cameras = 10
        self.available = []
        self.webcam = cv2.VideoCapture(1)

        self.ret, self.frame = self.webcam.read()
        self.height, self.length = self.frame.shape[:2]

    def getEyesPos(self) :
        #on recupere frame par frame
        self.ret, self.frame = self.webcam.read()
        self.frame = self.frame[:,80:]

        gray = cv2.cvtColor(self.frame, cv2.COLOR_BGR2GRAY)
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
            self.lastPos = [round(posX,2),round(posY,2)]
            print(round(posX,2),round(posY,2))
            if self.mid["x"] == None :
                self.mid["x"] = posX
                self.mid["y"] = posY
        cv2.circle(self.frame, (cx, cy), 5, (0, 0, 255), -1)


        # on affiche le frame
        # cv2.imshow("threshold", threshold)
        # cv2.imshow('frame', self.frame)

        if cv2.waitKey(1) & 0xFF == ord('f'):
            self.mid["x"] = posX
            self.mid["y"] = posY

        toTreat = [posX,posY] if (round(posX,2) > 0 and round(posY,2) > 0) else self.lastPos
        if self.mid["x"] :
            final = [(toTreat[0] - self.mid["x"]),0-((toTreat[1] - self.mid["y"]))]
        else :
            final = [(toTreat[0] - .5),0-((toTreat[1] - .5))]

        print(self.mid)

        return [round(final[0],2),round(final[1],2)]