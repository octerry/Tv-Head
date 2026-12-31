# https://github.com/octerry/tv-head
# Code by Octerry
# Made On Earth By Humans

import pygame, math, os, random
from screeninfo import get_monitors
from pyvidplayer2 import Video
from enum import Enum

SCREEN = 0
DEVMODE = True

YELLOW = (255, 237, 72)
CYAN = (28, 255, 239)
GREEN = (24, 255, 146)
MAGENTA = (242, 124, 215)
RED = (234, 14, 95)
BLUE = (59, 141, 233)

class eyesState(Enum):
    DEFAULT = 0
    DOT = 1
    LINER = 2
    HAPPY = 3
    CONFUSED = 4
    SMIRK = 5
    SUNGLASSES = 6

class mouthState(Enum):
    DEFAULT = 0 # :/
    U = 1 # :)
    CAT = 2 # :3
    V = 3 # :|
    DIAGONAL = 4 # :v
    SMILY = 5 # :D

class globalState(Enum):
    DEFAULT = 0
    VOLUME = 1
    STATIC = 2
    PLEASE_STAND_BY = 3
    NO_SIGNAL = 4
    BLANK_LIGHT = 5
    DISAPPOINTED = 6
    REALISTIC = 7
    LARRY = 8

class Main:
    def __init__(self, screen):
        self.R1 = 5
        self.L1 = 4
        self.R2 = 7
        self.L2 = 6
        self.UP = 2
        self.RIGHT = 1
        self.DOWN = 0
        self.LEFT = 3

        # Ca tourne
        self.isRunning = True

        # Taille de la fenetre
        self.screen = screen

        # Titre de la fenetre
        pygame.display.set_caption("Mr Puzzles")

        self.clock = pygame.time.Clock()

        self.REAL_RECT = pygame.Rect(self.ur(50, x=True),self.ur(50, y=True),self.ur(1602, x=True),self.ur(1002,y=True))

        self.firstRun = True

        self.loadingRotation = 0

        self.backgroundSetup()

        self.joysticks = []
        self.eyeShiftRatioX = 0
        self.eyeShiftRatioY = 0

        self.mouthShiftRatio = 0

        self.currentEyes = eyesState.DEFAULT
        self.currentMouth = mouthState.DEFAULT
        self.currentState = globalState.DEFAULT

        self.volumeRatio = .5

        self.standByPos = [0,0]
        self.standByDirection = [0,0]

        self.importSprites()
        self.importVideos()

    def setLoadingScreenAt(self, p):
        if (p < .3) :
            width = (p*3) * self.REAL_RECT.w
            height = 6
        else :
            width = self.REAL_RECT.w
            height = 6 + (p-.3)*3/2 * self.REAL_RECT.h 

        pos = [self.REAL_RECT.left + self.REAL_RECT.w/2, self.REAL_RECT.top + self.REAL_RECT.h/2]
        pos[0] -= width/2
        pos[1] -= height/2
        pos[1] += self.ur(20, y=True)

        self.screen.fill((max((1-(3*p)),0) * 200, max((1-(4*p)),0) * 200, (1-p) * 200))
        
        pygame.draw.rect(self.screen, ((p**2) * 240, (p**2) * 240, p * 240), pos + [width, height])
        
        self.screen.blit(self.puzzleVisionLogo, (self.REAL_RECT.left + self.REAL_RECT.w//2 - self.puzzleVisionLogo.get_width()//2, self.REAL_RECT.top + self.REAL_RECT.h//2 - self.puzzleVisionLogo.get_height()//2), None, pygame.BLEND_MULT)

        self.loadingRotation += 1
        image = pygame.transform.rotate(self.loadingImage, self.loadingRotation)
        self.screen.blit(image,(self.REAL_RECT.left + self.ur(150, x=True) - image.get_width()/2, self.REAL_RECT.top + self.ur(150, y=True) - image.get_height()/2))

        pygame.display.update()

    def backgroundSetup(self):
        # DEFAULT BG
        tl = self.ur((50,50), x=True, y=True)
        tr = self.ur((1650,50), x=True, y=True)
        br = self.ur((1570,1050), x=True, y=True)
        bl = self.ur((130,1050), x=True, y=True)
        self.bgPolygon = [tl,tr,br,bl]

    def importSprites(self):
        # LOADING
        self.loadingImage = self.loadImage("source/puzzles_loading.svg",[200, 200])
        self.puzzleVisionLogo = self.loadImage("source/puzzlevision.png",[942, 300])

        self.importDefault()

        self.importTechnicals()

        self.importDisappointed()

        self.importRealistic()

        self.importGeneralMunchkinMan()

        self.importVideos()

    def importDefault(self):
        # DEFAULT EYES
        self.defaultLeftEyeImage = self.loadImage("source/puzzles_default_lefteye.svg",[317, 528])
        self.defaultRightEyeImage = self.loadImage("source/puzzles_default_righteye.svg",[191, 392])

        # HAPPY EYES
        self.happyLeftEyeImage = self.loadImage("source/puzzles_happy_lefteye.svg",[278, 499])
        self.happyRightEyeImage = self.loadImage("source/puzzles_happy_righteye.svg",[274, 464])

        self.happyLeftStarImage = self.loadImage("source/puzzles_happy_leftstar.svg",[149, 147])
        self.happyRightStarImage = self.loadImage("source/puzzles_happy_rightstar.svg",[231, 229])

        #DOT EYES
        self.dotEyeImage = self.loadImage("source/puzzles_dot_eye.svg",[160, 310])
        self.dotLeftEyebrowImage = self.loadImage("source/puzzles_dot_lefteyebrow.svg",[176, 57])
        self.dotRightEyebrowImage = self.loadImage("source/puzzles_dot_righteyebrow.svg",[167,41])

        # LINER EYES
        self.linerPupilImage = self.loadImage("source/puzzles_liner_pupil.svg",[23,23])
        self.linerIrisImage = self.loadImage("source/puzzles_liner_iris.png",[111,107])
        self.linerLeftEyeImage = self.loadImage("source/puzzles_liner_lefteye.svg",[335,547])
        self.linerRightEyeImage = self.loadImage("source/puzzles_liner_righteye.svg",[273,486])

        # CONFUSED EYES
        self.confusedLeftEyeImage = self.loadImage("source/puzzles_confused_lefteye.svg",[415,352])
        self.confusedRightEyeImage = self.loadImage("source/puzzles_confused_righteye.svg",[416,349])
        
        self.confusedLeftSweatImage = self.loadImage("source/puzzles_confused_leftsweat.svg",[103,96])
        self.confusedRightSweatImage = self.loadImage("source/puzzles_confused_rightsweat.svg",[97,230])
        
        self.confusedForeheadImage = self.loadImage("source/puzzles_confused_forehead.svg",[910,64])        

        # SMIRK EYES
        self.smirkLeftEyeImage = self.loadImage("source/puzzles_smirk_lefteye.png",[541,590])
        self.smirkRightEyeImage = self.loadImage("source/puzzles_smirk_righteye.png",[511,521])

        # SUNGLASSES
        self.sunglassesImage = self.loadImage("source/puzzles_sunglasses.png",[1600,641])


        # DEFAULT MOUTH :/
        self.defaultMouthImage = self.loadImage("source/puzzles_default_mouth.svg",[1623,440])

        # U MOUTH :)
        self.uMouthImage = self.loadImage("source/puzzles_u_mouth.svg",[1722,1058])

        # CAT MOUTH :3
        self.catMouthImage = self.loadImage("source/puzzles_cat_mouth.svg",[1620,833])

        # V MOUTH :|
        self.vMouthImage = self.loadImage("source/puzzles_v_mouth.svg",[1641,484])

        # DIAGONAL MOUTH :V
        self.diagonalMouthImage = self.loadImage("source/puzzles_diagonal_mouth.svg",[1150,653])

        # SMILY MOUTH :D
        self.smilyMouthImage = self.loadImage("source/puzzles_smily_mouth.svg",[1628,1000])

    def importTechnicals(self):
        # ICON VOLUME
        self.volumeIconImage = self.loadImage("source/puzzles_volume.svg",[421, 386])

        # SLIDER VOLUME
        self.volumeSliderImage = pygame.Surface( self.ur((1100,300), x=True, y=True), pygame.SRCALPHA, 32 )
        self.volumeSliderRect = self.volumeSliderImage.get_rect()
        self.volumeSliderRect.topleft = self.ur((300,600), x=True, y=True)

        # STAND BY
        self.standByImage = self.loadImage("source/puzzles_stand_by.svg",[1160, 936])
        self.standByPos = [self.REAL_RECT.left + self.REAL_RECT.w/2 - self.standByImage.get_width()/2, self.REAL_RECT.top + self.REAL_RECT.h/2 - self.standByImage.get_height()/2]

        # NO SIGNAL
        self.noSignalImage = self.loadImage("source/puzzles_no_signal.svg",[972, 120])

        # BLANK LIGHT RADIAL GRADIANT
        self.gradientBounds = int(2 * self.REAL_RECT.w)
        self.gradientSurface = pygame.Surface((self.gradientBounds, self.gradientBounds), pygame.SRCALPHA)
        center = [self.gradientBounds / 2, self.gradientBounds / 2]
        if not DEVMODE :
            for radius in range(self.gradientBounds // 2, 0, -1):
                opacity = 255 * (1 - radius / (self.gradientBounds // 2))
                color = (239, 238, 231, int(opacity))
                pygame.draw.circle(self.gradientSurface, color, center, radius)
                self.setLoadingScreenAt((self.gradientBounds//2 - radius) / (self.gradientBounds//2))

    def importDisappointed(self):
        # FOREHEAD
        self.disappointedForeheadImage = self.loadImage("source/puzzles_disappointed_forehead.svg",[825, 64])

        # EYES
        self.disappointedLeftEyeImage = self.loadImage("source/puzzles_disappointed_lefteye.svg",[534, 316])
        self.disappointedRightEyeImage = self.loadImage("source/puzzles_disappointed_righteye.svg",[270, 266])

        # MOUTH
        self.disappointedMouthImage = self.loadImage("source/puzzles_disappointed_mouth.svg",[1099, 19])
        self.disappointedLeftCheekImage = self.loadImage("source/puzzles_disappointed_leftcheek.svg",[50, 84])
        self.disappointedRightCheekImage = self.loadImage("source/puzzles_disappointed_rightcheek.svg",[22, 54])
        self.disappointedLipImage = self.loadImage("source/puzzles_disappointed_lip.svg",[308, 19])

    def importRealistic(self):
        # REALISTIC
        self.realisticImage = pygame.image.load("source/puzzles_realistic.png").convert_alpha()
        self.realisticImage = pygame.transform.scale(self.realisticImage, self.REAL_RECT.size)

    def importGeneralMunchkinMan(self):
        # EYEBROWS
        self.larryLeftEyebrowImage = self.loadImage("source/puzzles_obbygooby_lefteyebrow.svg",[488, 105])
        self.larryRightEyebrowImage = self.loadImage("source/puzzles_obbygooby_righteyebrow.svg",[510, 112])

        # LEFT EYE
        self.larryLeftEyeImage = self.loadImage("source/puzzles_obbygooby_lefteye.png",[423, 97])
        self.larryLeftPupilImage = self.loadImage("source/puzzles_obbygooby_leftpupil.svg",[157, 156])

        # RIGHT EYE
        self.larryRightEyeImage = self.loadImage("source/puzzles_obbygooby_righteye.png",[427, 97])
        self.larryRightPupilImage = self.loadImage("source/puzzles_obbygooby_rightpupil.png",[158, 156])

        # NOSE        
        self.larryNoseImage = self.loadImage("source/puzzles_obbygooby_nose.svg",[85, 268])

        # MOUTH
        self.larryMouthImage = self.loadImage("source/puzzles_obbygooby_mouth.svg",[202, 16])

        self.larryUpLipImage = self.loadImage("source/puzzles_obbygooby_uplip.svg",[830, 147])
        self.larryDownLipImage = self.loadImage("source/puzzles_obbygooby_downlip.svg",[433, 99])

        self.larryLeftCheekImage = self.loadImage("source/puzzles_obbygooby_leftcheek.svg",[12, 57])
        self.larryRightCheekImage = self.loadImage("source/puzzles_obbygooby_rightcheek.svg",[18, 55])
    
    def importVideos(self):
        ## Noise video
        self.noiseVideo = Video("source/puzzles_noise.mp4")
        self.noiseVideo.resize(self.screen.get_size())

    def handling_events(self):
        for event in pygame.event.get():
            ##Si le joueur appuie sur la croix de la fenetre
            if event.type == pygame.QUIT:
                self.isRunning = False ##Le jeu s'arrete

            if event.type == pygame.JOYDEVICEADDED:
                joy = pygame.joystick.Joystick(event.device_index)
                self.joysticks.append(joy)

            if event.type == pygame.JOYBUTTONDOWN:
                globals = [ globalState.DEFAULT, globalState.VOLUME, globalState.STATIC, globalState.PLEASE_STAND_BY, globalState.NO_SIGNAL, globalState.BLANK_LIGHT, globalState.DISAPPOINTED, globalState.REALISTIC, globalState.LARRY]
                eyes = [ eyesState.DEFAULT, eyesState.DOT, eyesState.LINER, eyesState.HAPPY, eyesState.CONFUSED, eyesState.SMIRK, eyesState.SUNGLASSES ]
                mouthes = [ mouthState.DEFAULT, mouthState.U, mouthState.CAT, mouthState.V, mouthState.DIAGONAL, mouthState.SMILY]
                match event.button:
                    case self.R1 :
                        state = globals.index(self.currentState)
                        state += 1
                        if state > 8 : state = 0
                        self.currentState = globals[state]
                        break
                    case self.L1 :
                        state = globals.index(self.currentState)
                        state -= 1
                        if state < 0 : state = 8
                        self.currentState = globals[state]
                        break
                    case self.RIGHT :
                        if self.currentState == globalState.VOLUME :
                            self.volumeRatio += 1/24 if self.volumeRatio < 1 else 0
                        elif self.currentState == globalState.DEFAULT :
                            eye = eyes.index(self.currentEyes)
                            eye += 1
                            if eye > 6 : eye = 0
                            self.currentEyes = eyes[eye]
                    case self.LEFT :
                        if self.currentState == globalState.VOLUME :
                            self.volumeRatio -= 1/24 if self.volumeRatio > 0 else 0
                        elif self.currentState == globalState.DEFAULT :
                            eye = eyes.index(self.currentEyes)
                            eye -= 1
                            if eye < 0 : eye = 6
                            self.currentEyes = eyes[eye]
                    case self.UP :
                        if self.currentState == globalState.DEFAULT :
                            mouth = mouthes.index(self.currentMouth)
                            mouth += 1
                            if mouth > 5 : mouth = 0
                            self.currentMouth = mouthes[mouth]
                    case self.DOWN :
                        if self.currentState == globalState.DEFAULT :
                            mouth = mouthes.index(self.currentMouth)
                            mouth -= 1
                            if mouth < 0 : mouth = 5
                            self.currentMouth = mouthes[mouth]
                if self.currentState == globalState.STATIC :
                    self.noiseVideo.restart()
                else :
                    self.noiseVideo.pause()

    def update(self):
        self.eyeShiftRatioX = self.joysticks[0].get_axis(0)
        self.eyeShiftRatioY = self.joysticks[0].get_axis(1)
        self.mouthShiftRatio = -self.joysticks[0].get_axis(3) if self.joysticks[0].get_axis(3) < 0 else 0

    def display(self):
        # LE FOND
        self.showBackground()

        # LES VISAGES
        match self.currentState:
            case globalState.DEFAULT:
                self.showDefaultFace()
            case globalState.VOLUME:
                self.showVolume()
            case globalState.STATIC :
                self.showStatic()
            case globalState.PLEASE_STAND_BY :
                self.showStandBy()
            case globalState.NO_SIGNAL :
                self.showNoSignal()
            case globalState.BLANK_LIGHT :
                self.showBlankLight()
            case globalState.DISAPPOINTED :
                self.showDisappointed()
            case globalState.REALISTIC :
                self.showRealistic()
            case globalState.LARRY :
                self.showLilJimBob()

        # Afficher les changements
        pygame.display.update()

    def showBackground(self):
        # --- FOND BEIGE ---
        self.screen.fill((0,0,0))
        pygame.draw.polygon(self.screen, (239, 239, 231), self.bgPolygon)

    def showDefaultFace(self):
        match self.currentMouth :
            case mouthState.DEFAULT :
                mouth = self.defaultMouthImage.copy()
                surface = mouth.copy()

                rect = [0,0,self.defaultMouthImage.get_width()/4,self.defaultMouthImage.get_height()]
                pygame.draw.rect(surface, CYAN, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                rect[0] += rect[2] - 1
                pygame.draw.rect(surface, GREEN, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                rect[0] += rect[2] - 1
                pygame.draw.rect(surface, MAGENTA, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                rect[0] += rect[2] -1 
                pygame.draw.rect(surface, RED, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                mouth = pygame.transform.scale(mouth, (mouth.get_width(),mouth.get_height()*(self.mouthShiftRatio*.5 + .5)))

                pos = [self.ur(0, x=True), self.REAL_RECT.bottom]
                pos[0] += self.REAL_RECT.left
                pos[1] -= mouth.get_height()
                mouth.blit(surface, (0,0), None, pygame.BLEND_RGBA_MULT)
                self.screen.blit(mouth, pos)

            case mouthState.U :
                mouth = self.uMouthImage.copy()
                surface = mouth.copy()

                center = mouth.get_rect().midtop
                points = [[0,0],[0,mouth.get_height()//3],center]
                pygame.draw.polygon(surface, YELLOW, points)
                pygame.draw.polygon(surface, (0, 0, 0), points, int(self.ur(5, x=True)))

                points = [points[1], mouth.get_rect().bottomleft, [mouth.get_width()//10,mouth.get_height()], center]
                pygame.draw.polygon(surface, CYAN, points)
                pygame.draw.polygon(surface, (0, 0, 0), points, int(self.ur(5, x=True)))

                points = [points[2], mouth.get_rect().midbottom, center]
                pygame.draw.polygon(surface, GREEN, points)
                pygame.draw.polygon(surface, (0, 0, 0), points, int(self.ur(5, x=True)))

                points = [points[1], [mouth.get_width()*.9,mouth.get_height()], center]
                pygame.draw.polygon(surface, MAGENTA, points)
                pygame.draw.polygon(surface, (0, 0, 0), points, int(self.ur(5, x=True)))

                points = [points[1], mouth.get_rect().bottomright, [mouth.get_width(),mouth.get_height()//3], center]
                pygame.draw.polygon(surface, RED, points)
                pygame.draw.polygon(surface, (0, 0, 0), points, int(self.ur(5, x=True)))

                points = [points[2], [mouth.get_width(),0], center]
                pygame.draw.polygon(surface, BLUE, points)
                pygame.draw.polygon(surface, (0, 0, 0), points, int(self.ur(5, x=True)))

                mouth.blit(surface, (0,0), None, pygame.BLEND_RGBA_MULT)
                mouth = pygame.transform.scale(mouth, (mouth.get_width(),mouth.get_height()*(self.mouthShiftRatio*.3 + .7)))

                pos = self.ur([0,0], True,True)
                pos[0] += self.REAL_RECT.left
                pos[1] += self.REAL_RECT.bottom - mouth.get_height()
                self.screen.blit(mouth, pos)

            case mouthState.CAT :
                mouth = self.catMouthImage.copy()
                surface = pygame.Surface(self.REAL_RECT.size)

                center = [self.REAL_RECT.w//2, -self.REAL_RECT.h]
                points = [(0,0), (0,self.REAL_RECT.h//2), center]
                pygame.draw.polygon(surface, YELLOW, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (0,self.REAL_RECT.h), (self.REAL_RECT.w*1/6,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, CYAN, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[2], (self.REAL_RECT.w*3/6,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, GREEN, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w*5/6,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, MAGENTA, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w,self.REAL_RECT.h), (self.REAL_RECT.w, self.REAL_RECT.h//2), center]
                pygame.draw.polygon(surface, RED, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[2], (self.REAL_RECT.w, 0), center]
                pygame.draw.polygon(surface, BLUE, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                mouth = pygame.transform.scale(mouth, (mouth.get_width(), mouth.get_height()*(self.mouthShiftRatio*.5 + 1)))

                pos = self.ur((10,10), True,True)
                pos[1] += mouth.get_height()*.6 - self.REAL_RECT.w//2
                mouth.blit(surface, pos, None, pygame.BLEND_RGBA_MULT)

                pos = self.ur([0,0], True,True)
                pos[0] += self.REAL_RECT.left
                pos[1] += self.REAL_RECT.bottom - mouth.get_height()*.6
                self.screen.blit(mouth, pos)

            case mouthState.V :
                mouth = self.vMouthImage.copy()
                surface = mouth.copy()

                rect = [0,0,self.vMouthImage.get_width()/4,self.vMouthImage.get_height()]
                pygame.draw.rect(surface, CYAN, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                rect[0] += rect[2] - 1
                pygame.draw.rect(surface, GREEN, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                rect[0] += rect[2] - 1
                pygame.draw.rect(surface, MAGENTA, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                rect[0] += rect[2] -1 
                pygame.draw.rect(surface, RED, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, int(self.ur(5,x=True)))

                mouth = pygame.transform.scale(mouth, (mouth.get_width(),mouth.get_height()*(self.mouthShiftRatio*.5 + .5)))

                pos = [self.ur(0, x=True), self.REAL_RECT.bottom]
                pos[0] += self.REAL_RECT.left
                pos[1] -= mouth.get_height()
                mouth.blit(surface, (0,0), None, pygame.BLEND_RGBA_MULT)
                self.screen.blit(mouth, pos)

            case mouthState.DIAGONAL :
                mouth = self.diagonalMouthImage.copy()
                surface = pygame.Surface( self.REAL_RECT.size )

                center = [self.REAL_RECT.w*.75,self.REAL_RECT.h*.25]
                points = [(0,0), (0,self.REAL_RECT.h//2), center]
                pygame.draw.polygon(surface, YELLOW, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (0,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, CYAN, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w//4,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, GREEN, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w*2//4,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, MAGENTA, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w*3//4,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, RED, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                pos = [0, -mouth.get_height()*.88]
                pos[0] += (1-self.mouthShiftRatio) * mouth.get_width()//5
                pos[1] += self.mouthShiftRatio * mouth.get_width()//5
                mouth.blit(surface, pos, None, pygame.BLEND_RGBA_MULT)

                pos = [self.ur(0, x=True), self.REAL_RECT.bottom]
                pos[0] += self.REAL_RECT.left - (1-self.mouthShiftRatio) * mouth.get_width()//5
                pos[1] += (1-self.mouthShiftRatio) * mouth.get_width()//5 - mouth.get_height()
                self.screen.blit(mouth, pos)

            case mouthState.SMILY :
                mouth = self.smilyMouthImage.copy()
                surface = pygame.Surface( self.REAL_RECT.size )

                center = [self.REAL_RECT.w//2, self.REAL_RECT.h*.25]
                points = [(0,self.REAL_RECT.h*1/5), (0,self.REAL_RECT.h//2), center]
                pygame.draw.polygon(surface, YELLOW, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (0,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, CYAN, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w//2,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, GREEN, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w,self.REAL_RECT.h), center]
                pygame.draw.polygon(surface, MAGENTA, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w,self.REAL_RECT.h//2), center]
                pygame.draw.polygon(surface, RED, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                points = [points[1], (self.REAL_RECT.w,self.REAL_RECT.h*.25), center]
                pygame.draw.polygon(surface, BLUE, points)
                pygame.draw.polygon(surface, (0,0,0), points, int(self.ur(5, x=True)))

                mouth = pygame.transform.scale(mouth, (mouth.get_width(), mouth.get_height()*(1.25 - self.mouthShiftRatio*.25)))
                mouth.blit(surface, (5,10), None, pygame.BLEND_RGBA_MULT)

                pos = [self.REAL_RECT.left, self.REAL_RECT.top]
                self.screen.blit(mouth, pos)

        match self.currentEyes :
            case eyesState.DEFAULT :
                eyeMovement = self.ur([140,60], True,True)            
                
                pos = self.ur([367, 65], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.defaultLeftEyeImage, pos)

                pos = self.ur([880, 171], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.defaultRightEyeImage, pos)

            case eyesState.DOT :
                eyeMovement = self.ur([200,120], True,True)            

                pos = self.ur([466, 23], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/4
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/4
                self.screen.blit(self.dotLeftEyebrowImage, pos)

                pos = self.ur([829, 26], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/4
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/4
                self.screen.blit(self.dotRightEyebrowImage, pos)
                
                pos = self.ur([521, 276], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.dotEyeImage, pos)

                pos = self.ur([803, 276], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.dotEyeImage, pos)

            case eyesState.LINER :
                eyeMovement = self.ur([140,60], True,True)

                leftEye = self.linerLeftEyeImage.copy()
                rightEye = self.linerRightEyeImage.copy()

                pos = [self.linerIrisImage.get_width()/2 - self.linerPupilImage.get_width()/2, self.linerIrisImage.get_height()/2 - self.linerPupilImage.get_height()/2]
                pos[0] += self.eyeShiftRatioX * self.linerIrisImage.get_width()/4
                pos[1] += self.eyeShiftRatioY * self.linerIrisImage.get_height()/4
                pupil = self.linerIrisImage.copy()
                pupil.blit(self.linerPupilImage, pos)

                pos = self.ur([118, 340], True,True)
                pos[0] += self.eyeShiftRatioX * 60
                pos[1] += self.eyeShiftRatioY * 60
                leftEye.blit(pupil, pos)

                pos = self.ur([125,346], True,True)
                pos[0] += self.eyeShiftRatioX * 60 + self.eyeShiftRatioX * self.linerIrisImage.get_width()/4
                pos[1] += self.eyeShiftRatioY * 60 + self.eyeShiftRatioY * self.linerIrisImage.get_height()/4
                rightEye.blit(self.linerPupilImage, pos)

                pos = self.ur([414, 42], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(leftEye, pos)   

                pos = self.ur([834, 73], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(rightEye, pos)

            case eyesState.HAPPY :
                eyeMovement = self.ur([140,60], True,True)            

                pos = self.ur([169, 137], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/2
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/2
                self.screen.blit(self.happyLeftStarImage, pos)    

                pos = self.ur([1113, 42], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/2
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/2
                self.screen.blit(self.happyRightStarImage, pos)
                
                pos = self.ur([427, 78], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.happyLeftEyeImage, pos)

                pos = self.ur([801, 119], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.happyRightEyeImage, pos)

            case eyesState.CONFUSED :
                eyeMovement = self.ur([140,60], True,True)            

                pos = self.ur([347, 50], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/2
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/2
                self.screen.blit(self.confusedForeheadImage, pos)   

                pos = self.ur([62, 227], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/4
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/4
                self.screen.blit(self.confusedLeftSweatImage, pos)

                pos = self.ur([1415, 112], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]/4
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]/4
                self.screen.blit(self.confusedRightSweatImage, pos)

                pos = self.ur([296, 227], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.confusedLeftEyeImage, pos)

                pos = self.ur([827, 229], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.confusedRightEyeImage, pos)

            case eyesState.SMIRK :
                eyeMovement = self.ur([140,60], True,True) 

                leftEye = pygame.transform.flip(self.smirkLeftEyeImage, self.eyeShiftRatioX<-.1, False)
                rightEye = pygame.transform.flip(self.smirkRightEyeImage, self.eyeShiftRatioX<-.1, False)

                pos = self.ur([210, 42], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(leftEye, pos)

                pos = self.ur([802, 42], True,True)
                pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(rightEye, pos)

            case eyesState.SUNGLASSES :
                eyeMovement = self.ur([40,20], True,True)

                pos = [self.REAL_RECT.top, self.REAL_RECT.left]
                pos[0] += self.eyeShiftRatioX * eyeMovement[0]
                pos[1] += self.eyeShiftRatioY * eyeMovement[1]
                self.screen.blit(self.sunglassesImage, pos)

    def showVolume(self):
        pygame.draw.polygon(self.screen, (0, 207, 225), self.bgPolygon)
        self.screen.blit(self.volumeIconImage, self.ur((150,200), x=True, y=True))

        rect = self.volumeSliderRect
        pos1 = (rect.w, 0)
        pos2 = (0, rect.h)
        pos3 = (rect.w, rect.h)
        pos4 = (0, 0)

        pygame.draw.polygon(self.volumeSliderImage, (0,0,0), (pos1,pos2,pos3))

        newRect = pygame.Rect(0,0,rect.w * self.volumeRatio,rect.h)

        pygame.draw.rect(self.volumeSliderImage, (255,255,255), newRect)
        pygame.draw.lines(self.volumeSliderImage, (0,0,0), True, (pos1,pos2,pos3), 8)

        for i in range(1,12) :
            x = self.volumeSliderRect.w / 12 * i
            pygame.draw.line(self.volumeSliderImage, (0,0,0), [x,0],[x,self.volumeSliderRect.h],8)

        pygame.draw.polygon(self.volumeSliderImage, (0, 207, 225), (pos1,pos2,pos4))
        self.screen.blit(self.volumeSliderImage, self.volumeSliderRect)

    def showStatic(self):
        if not self.noiseVideo.active :
            self.noiseVideo.restart()

        self.noiseVideo.draw(self.screen, (0,0))

    def showStandBy(self):
        pygame.draw.polygon(self.screen, (146, 146, 146), self.bgPolygon)

        if random.randint(0,10) == 10 :
            self.standByDirection = [self.REAL_RECT.left + self.REAL_RECT.w/2 - self.standByImage.get_width()/2, self.REAL_RECT.top + self.REAL_RECT.h/2 - self.standByImage.get_height()/2]
            self.standByDirection[0] += random.randint(-30,30)
            self.standByDirection[1] += random.randint(-30,30)

        if self.standByDirection[0] > self.standByPos[0] :
            self.standByPos[0] += 2
        elif self.standByDirection[0] < self.standByPos[0] :
            self.standByPos[0] -= 2

        if self.standByDirection[1] > self.standByPos[1] :
            self.standByPos[1] += 1
        elif self.standByDirection[1] < self.standByPos[1] :
            self.standByPos[1] -= 1

        self.screen.blit(self.standByImage, self.standByPos)

    def showNoSignal(self):
        pygame.draw.polygon(self.screen, (2, 43, 255), self.bgPolygon)

        pos = (self.REAL_RECT.left + self.REAL_RECT.w/2 - self.noSignalImage.get_width()/2, self.REAL_RECT.top + self.REAL_RECT.h/2 - self.noSignalImage.get_height()/2)
        self.screen.blit(self.noSignalImage, pos)

    def showBlankLight(self):
        self.screen.fill((178, 174, 157))
        pos = (self.REAL_RECT.left + self.REAL_RECT.w/2 - self.gradientSurface.get_width()/2, self.REAL_RECT.top + self.REAL_RECT.h/2 - self.gradientSurface.get_height()/2)
        self.screen.blit(self.gradientSurface, pos)

    def showDisappointed(self):
        pos = self.ur((386,67), True, True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * 50
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * 25
        self.screen.blit(self.disappointedForeheadImage, pos)

        pos = self.ur((291,249), True, True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * (300 if self.eyeShiftRatioX > 0 else 250)
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * 100
        self.screen.blit(self.disappointedLeftEyeImage, pos)

        pos = self.ur((832,274), True, True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * (300 if self.eyeShiftRatioX < 0 else 250)
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * 100
        self.screen.blit(self.disappointedRightEyeImage, pos)

        mouthPos = [self.REAL_RECT.left + self.REAL_RECT.w//2 - self.disappointedMouthImage.get_width()//2, self.ur(650, y=True) + self.REAL_RECT.top]
        mouthPos[0] += self.eyeShiftRatioX * 100
        mouthPos[1] += self.eyeShiftRatioY * 50
        self.screen.blit(self.disappointedMouthImage, mouthPos)

        pos = [mouthPos[0] - self.disappointedLeftCheekImage.get_width(), self.ur(639, y=True) + self.REAL_RECT.top]
        pos[1] += self.eyeShiftRatioY * 50
        self.screen.blit(self.disappointedLeftCheekImage, pos)

        pos = [mouthPos[0] + self.disappointedMouthImage.get_width(), self.ur(650, y=True) + self.REAL_RECT.top]
        pos[1] += self.eyeShiftRatioY * 50
        self.screen.blit(self.disappointedRightCheekImage, pos)

        pos = self.ur((630, 704), True, True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * 100
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * 50
        self.screen.blit(self.disappointedLipImage, pos)

    def showRealistic(self):
        self.screen.blit(self.realisticImage, self.REAL_RECT)

    def showLilJimBob(self):
        eyeMovementX = 80
        eyeMovementY = 40

        # EYEBROWS
        pos = self.ur([258, 29], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY
        self.screen.blit(self.larryLeftEyebrowImage, pos)

        pos = self.ur([785, 35], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY
        self.screen.blit(self.larryRightEyebrowImage, pos)

        # EYES
        rightEye = self.larryRightEyeImage.copy()
        leftEye = self.larryLeftEyeImage.copy()

        pos = [self.larryLeftEyeImage.get_width()/2,self.larryLeftEyeImage.get_height()/2]
        pos[0] += -self.larryLeftPupilImage.get_width()/2 + self.eyeShiftRatioX * eyeMovementX * 2
        pos[1] += -self.larryLeftPupilImage.get_height()/2 + self.eyeShiftRatioY + self.eyeShiftRatioY * eyeMovementY * 2
        surface = leftEye.copy()
        surface.fill((255,255,255))
        surface.blit(self.larryLeftPupilImage, pos)
        leftEye.blit(surface, (0,0), None, pygame.BLEND_RGBA_MULT)

        pos = [self.larryRightEyeImage.get_width()/2,self.larryRightEyeImage.get_height()/2]
        pos[0] += -self.larryRightPupilImage.get_width()/2 + self.eyeShiftRatioX * eyeMovementX * 2
        pos[1] += -self.larryRightPupilImage.get_height()/2 + self.eyeShiftRatioY * eyeMovementY * 2
        surface = rightEye.copy()
        surface.fill((255,255,255))
        surface.blit(self.larryRightPupilImage, pos)
        rightEye.blit(surface, (0,0), None, pygame.BLEND_RGBA_MULT)

        pos = self.ur([278, 130], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY
        self.screen.blit(leftEye, pos)

        pos = self.ur([830, 130], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY
        self.screen.blit(rightEye, pos)

        # NOSE
        pos = self.ur([648, 304], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX / 2
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY / 2
        self.screen.blit(self.larryNoseImage, pos)

        # MOUTH
        pos = self.ur([376, 632], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX / 2
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY / 2
        self.screen.blit(self.larryUpLipImage, pos)

        pos = self.ur([361, 753], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX / 2
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY / 2
        self.screen.blit(self.larryLeftCheekImage, pos)

        mouth = self.larryMouthImage.copy()
        mouth = pygame.transform.scale(mouth, (mouth.get_width(),mouth.get_height()*5*self.mouthShiftRatio + mouth.get_height()))

        pos = self.ur([690, 771], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX / 2
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY / 2
        self.screen.blit(mouth, pos)

        pos = self.ur([1211, 753], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX / 2
        pos[1] += self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY / 2
        self.screen.blit(self.larryRightCheekImage, pos)

        pos = self.ur([589, 830], True,True)
        pos[0] += self.REAL_RECT.left + self.eyeShiftRatioX * eyeMovementX / 2
        pos[1] += mouth.get_height() + self.REAL_RECT.top + self.eyeShiftRatioY * eyeMovementY / 2
        self.screen.blit(self.larryDownLipImage, pos)

    def run(self):
        while self.isRunning :
            self.handling_events()
            self.update()
            self.display()

            self.clock.tick(60)
            # print(self.clock.get_fps())
            self.firstRun = False

    def ur(self, value, x=False, y=False):
        if self.screen.get_width() != 1920:
            ''' Universal Ratio from 1920 x 1080 to screen size '''
            if x:
                currentValue = value if not y else value[0] ## Au cas où si c'est une liste
                finalValue = (currentValue/1920) * self.screen.get_width()
                if not y : return finalValue
                else : second = finalValue
            if y:
                currentValue = value if not x else value[1] ## Au cas où si c'est une liste
                finalValue = (currentValue/1080) * self.screen.get_height()
                return finalValue if not x else [second, finalValue]
        else : return value

    def loadImage(self, url:str, pos:list) :
        element = pygame.image.load(url).convert_alpha()
        element = pygame.transform.scale(element, self.ur(pos, x=True, y=True))
        return element

x = get_monitors()[SCREEN].x
y = 0
os.environ['SDL_VIDEO_WINDOW_POS'] = f"{x},{y}"
pygame.init()

# à la fin faudra mettre (0,0) pour le fullscreen
# c'est en 16:9
# screen = pygame.display.set_mode((800, 450))
# screen = pygame.display.set_mode((1920, 1080))
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN, pygame.NOFRAME)
instance = Main(screen)     
instance.run()

pygame.quit()