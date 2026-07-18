""" 
FACIAL RECOGNITION ATTENDANCE -- SIMPLE CLASSROOM DEMO
======================================================== 
One file. Runs top to bottom. Three things it does:

1. REGISTER -- capture face photos of a student from the webcam 
2. TRAIN -- teach the model what each registered student looks like 
3. ATTEND -- recognise faces live and log attendance to a CSV

Run it with: 
"python simple_facial_recognition_demo.py"

A menu appears. Choose 1, 2, or 3. 

Requires: pip install opencv-contrib-python 
"""

import cv2
import os
import numpy as np
import csv
from datetime import datetime

#______________________________________________________________________
# CONFIGURATION -- everything the script needs to know in one place
#______________________________________________________________________
PHOTOS_FOLDER = "student_photos"  # where to save student photos
MODEL_FILE = "trained_model.yml" # where to save the trained model
ATTENDANCE_FILE = "attendance.csv" # where to log attendance
FACE_SIZE = (200,200) # size to which faces are resized for training and recognition
CONFIDENCE_LIMIT = 80 # threshold for recognition/comparison for embedded faces(Binaries) #lower is usually better, but may cause false positives. Adjust as needed.

CAMERA_INDEX = 0 # which camera to use (0 is usually the default webcam)
CAMERA_BACKENDS = [cv2.CAP_DSHOW, cv2.CAP_MSMF, cv2.CAP_ANY] # try these backends in order until one works for your camera

face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def open_camera():
    """ Opens the webcam, trying several connection methods in order until one of them actually produces a real picture. Why this is necessary: cv2.VideoCapture(0) alone sometimes connects to a camera "successfully" (isOpened() returns True) but then hands back nothing but black frames forever -- particularly common on Windows laptops that have a hidden infrared camera (for Windows Hello face-unlock) sharing camera index 0 alongside the ordinary colour camera. If that happens here, run camera_test.py on its own first -- it checks every index and backend and tells you exactly which combination to use, which you can then set in CAMERA_INDEX and reorder in CAMERA_BACKENDS above. """
    for backend in CAMERA_BACKENDS:
        cam = cv2.VideoCapture(CAMERA_INDEX, backend)
        #checks if camera is opened successfully
        if not cam.isOpened():
            cam.release()
            continue
        
        # Warm-up the camera by reading a few frames (10 frames is usually enough)
        for i in range(10):
            cam.read() # read and discard the first 10 frames to allow the camera to adjust to lighting conditions
            print(f" throwing away dummy frames {i}") 

        boolean, MatPixel = cam.read()
        if boolean and MatPixel is not None and MatPixel.std() > 5:
            # Successfully read the first 10 frames, so we can assume the camera is working
            return cam # this returns a cv2.VideoCapture object that can be used to read frames from the camera 
        cam.release() # release the camera and try the next backend if we can't read a frame but since it is opened, we should release it before trying that backend.
        
open_camera() # call the function to open the camera and get a cv2.VideoCapture object

#call function to open the camera and get a cv2.VideoCapture 
my_camera = open_camera()

#check if we have a valid camera working, if not print("Error: Could not open camera. please check your camera settings and try again")
if my_camera:
    print("Camera opened successfully.")

# Start a continous while loop to read frames from the camera and display them in a window as a live feed video. This is useful for testing the camera and making sure it is working properly before proceeding with the facial recognition tasks.
while True:
    #Grab the current frame from the camera
    successful_boolean, frame = my_camera.read()
    if successful_boolean:
        print("Successfully grabbed a frame from the camera.")

    # Display the frame in a window called camera_feed
    cv2.imshow("camera_live_feed", frame)

    # Wait for 1 millisecond for a key press, and if the "q" key is pressed, break the loop and exit the program
    #This sentence literally means:"Pause for a millisecond to draw the video frame. If the clean number code of the key the user just pressed matches the number code for 'q' (113), break out of this infinite while-loop and stop the video stream!"
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release the camera and close all openCv windows when the program is exited
my_camera.release()
cv2.destroyAllWindows()
print("Camera released and all windows closed. Exiting the program.")
