# https://github.com/octerry/tv-head
# Code by Octerry
# Made On Earth By Humans

import cv2
import numpy as np

START = {"x":80,"y":40}
SIZE = {"x":480-START["x"],"y":280-START["y"]}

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
        
        # Centre pondéré des pixels les plus sombres
        ys, xs = np.where(gray < 35)
        if xs.size > 0:
            weights = (15 - gray[ys, xs]).astype(np.float64)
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