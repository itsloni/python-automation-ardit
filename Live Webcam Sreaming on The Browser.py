# Here we're going to use python to start the computer webcam and use a flask webcam to stream the
# video being captured form the computer webcam.
# So Basically we'll access the webapp from teh same network.
import cv2

video = cv2.VideoCapture(0)

def get_frame():
    success, frame = video.read()
    cv2.imencode # We're encoding because we want to display it on a web app not on the
    # laptop. so that means if it was just to view it on our system we DO NOT USE encode.


















