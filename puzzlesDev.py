# https://github.com/octerry/tv-head
# Code by Octerry
# Made On Earth By Humans

import pygame, math, os, random
from screeninfo import get_monitors
from pyvidplayer2 import Video
from enum import Enum

SCREEN = 0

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
    U = 1 # :D
    CAT = 2 # :3
    V = 3 # :|
    DIAGONAL = 4 # :v

class globalState(Enum):
    DEFAULT = 0
    VOLUME = 1
    STATIC = 2
    PLEASE_STAND_BY = 3
    NO_SIGNAL = 4
    BLANK_LIGHT = 5
    DISAPPOINTED = 6
    REALISTIC = 7
    MR_WINKY_WHIPPY_LIPPY_JIBIDY = 8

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

        self.REAL_RECT = pygame.Rect(self.ur(50, x=True),self.ur(50, y=True),self.ur(1600, x=True),self.ur(1000,y=True))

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
        width = p * self.REAL_RECT.w

        self.screen.fill((max((1-(3*p)),0) * 200, max((1-(4*p)),0) * 200, (1-p) * 200))
        pygame.draw.rect(self.screen, (p * 240, p * 240, 240), (self.REAL_RECT.left,self. REAL_RECT.top, width, self.REAL_RECT.h))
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
        self.loadingImage = pygame.image.load("source/puzzles_loading.svg").convert_alpha()
        self.loadingImage = pygame.transform.scale(self.loadingImage, self.ur([200, 200], x=True, y=True))
        self.puzzleVisionLogo = pygame.image.load("source/puzzlevision.png").convert_alpha()
        self.puzzleVisionLogo = pygame.transform.scale(self.puzzleVisionLogo, self.ur([942, 300], x=True, y=True))

        self.importTechnicals()

        self.importDisappointed()

        self.importVideos()

    def importTechnicals(self):
        # ICON VOLUME
        self.volumeIconImage = pygame.image.load("source/puzzles_volume.svg").convert_alpha()
        self.volumeIconImage = pygame.transform.scale(self.volumeIconImage, self.ur([421, 386], x=True, y=True))

        # SLIDER VOLUME
        self.volumeSliderImage = pygame.Surface( self.ur((1100,300), x=True, y=True), pygame.SRCALPHA, 32 )
        self.volumeSliderRect = self.volumeSliderImage.get_rect()
        self.volumeSliderRect.topleft = self.ur((300,600), x=True, y=True)

        # STAND BY
        self.standByImage = pygame.image.load("source/puzzles_stand_by.svg").convert_alpha()
        self.standByImage = pygame.transform.scale(self.standByImage, self.ur([1160, 936], x=True, y=True))
        self.standByPos = [self.REAL_RECT.left + self.REAL_RECT.w/2 - self.standByImage.get_width()/2, self.REAL_RECT.top + self.REAL_RECT.h/2 - self.standByImage.get_height()/2]

        # NO SIGNAM
        self.noSignalImage = pygame.image.load("source/puzzles_no_signal.svg").convert_alpha()
        self.noSignalImage = pygame.transform.scale(self.noSignalImage, self.ur([972, 120], x=True, y=True))

        # BLANK LIGHT RADIAL GRADIANT
        self.gradientBounds = int(2 * self.REAL_RECT.w)
        self.gradientSurface = pygame.Surface((self.gradientBounds, self.gradientBounds), pygame.SRCALPHA)
        center = [self.gradientBounds / 2, self.gradientBounds / 2]
        for radius in range(self.gradientBounds // 2, 0, -1):
            opacity = 255 * (1 - radius / (self.gradientBounds // 2))
            color = (239, 238, 231, int(opacity))
            pygame.draw.circle(self.gradientSurface, color, center, radius)
            self.setLoadingScreenAt((self.gradientBounds//2 - radius) / (self.gradientBounds//2))

    def importDisappointed(self):
        # FOREHEAD
        self.disappointedForeheadImage = pygame.image.load("source/puzzles_disappointed_forehead.svg").convert_alpha()
        self.disappointedForeheadImage = pygame.transform.scale(self.disappointedForeheadImage, self.ur([825, 64], x=True, y=True))

        # EYES
        self.disappointedLeftEyeImage = pygame.image.load("source/puzzles_disappointed_lefteye.svg").convert_alpha()
        self.disappointedLeftEyeImage = pygame.transform.scale(self.disappointedLeftEyeImage, self.ur([534, 316], x=True, y=True))
        self.disappointedRightEyeImage = pygame.image.load("source/puzzles_disappointed_righteye.svg").convert_alpha()
        self.disappointedRightEyeImage = pygame.transform.scale(self.disappointedRightEyeImage, self.ur([270, 266], x=True, y=True))

        # MOUTH
        self.disappointedMouthImage = pygame.image.load("source/puzzles_disappointed_mouth.svg").convert_alpha()
        self.disappointedMouthImage = pygame.transform.scale(self.disappointedMouthImage, self.ur([1099, 19], x=True, y=True))
        self.disappointedLeftCheekImage = pygame.image.load("source/puzzles_disappointed_leftcheek.svg").convert_alpha()
        self.disappointedLeftCheekImage = pygame.transform.scale(self.disappointedLeftCheekImage, self.ur([50, 84], x=True, y=True))
        self.disappointedRightCheekImage = pygame.image.load("source/puzzles_disappointed_rightcheek.svg").convert_alpha()
        self.disappointedRightCheekImage = pygame.transform.scale(self.disappointedRightCheekImage, self.ur([22, 54], x=True, y=True))
        self.disappointedLipImage = pygame.image.load("source/puzzles_disappointed_lip.svg").convert_alpha()
        self.disappointedLipImage = pygame.transform.scale(self.disappointedLipImage, self.ur([308, 19], x=True, y=True))
    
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
                globals = [ globalState.DEFAULT, globalState.VOLUME, globalState.STATIC, globalState.PLEASE_STAND_BY, globalState.NO_SIGNAL, globalState.BLANK_LIGHT, globalState.DISAPPOINTED, globalState.REALISTIC, globalState.MR_WINKY_WHIPPY_LIPPY_JIBIDY]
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
                        else :
                            pass
                    case self.LEFT :
                        if self.currentState == globalState.VOLUME :
                            self.volumeRatio -= 1/24 if self.volumeRatio > 0 else 0
                        else :
                            pass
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

        # Afficher les changements
        pygame.display.update()

    def showBackground(self):
        # --- FOND BEIGE ---
        self.screen.fill((0,0,0))
        pygame.draw.polygon(self.screen, (239, 239, 231), self.bgPolygon)

    def showDefaultFace(self):
        pass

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
                else : second = finalValue;
            if y:
                currentValue = value if not x else value[1] ## Au cas où si c'est une liste
                finalValue = (currentValue/1080) * self.screen.get_height()
                return finalValue if not x else [second, finalValue]
        else : return value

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