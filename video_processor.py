import cv2
import os
import pyramids
import time
from pathlib import Path

class Video:
    def __init__(self, file_name, progressFrame):
        self.getCam(file_name)
        self.currentframe = 0
        self.progressFrame = progressFrame
        self.createOutputFolder()
        self.startTime = time.time()
        self.prevTime = self.startTime

    def getCam(self, file_name):
        current_dir = Path.cwd()
        file_path = current_dir / "input" / file_name
        self.cam = cv2.VideoCapture(file_path)
        self.frameCount = self.cam.get(cv2.CAP_PROP_FRAME_COUNT)

    def createOutputFolder(self):
        try:
            if not os.path.exists('output'):
                os.makedirs('output')
        except:
            print("couldn't make output folder")

    def showProgress(self):
        currTime = time.time()
        if self.currentframe % self.progressFrame == 0:
            print(f"Frame: {self.currentframe}")
            deltaTime = currTime-self.prevTime
            timeRemaining = (self.frameCount - self.currentframe) / self.progressFrame * deltaTime
            timeCompleted = currTime - self.startTime
            totalTime = timeCompleted + timeRemaining
            percentage = timeCompleted/totalTime * 100 
            print(f"Time: {timeRemaining/3600} hours, percentage done: {percentage}%") #3600=1h
            self.prevTime = currTime

    def getMovement(self):
        while(True):
            ret,frame = self.cam.read()
            if ret:
                grayscaleImg = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                resized_image = cv2.resize(grayscaleImg, (512, 256))
                pyramids.getMovementVector(resized_image)
            self.currentframe += 1
            self.showProgress()
        cam.release()
        cv2.destroyAllWindows()