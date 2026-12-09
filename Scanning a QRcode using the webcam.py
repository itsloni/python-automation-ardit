# This script wil ten read the webcam video, scan the frames and then capture teh QRcode and then gives you
import cv2

video = cv2.VideoCapture(0) # What enters here is the path, it be 0/1 for webcam/secondary webcam or the path of teh video on you machine/system.

success, frame = video.read()

while success:
    cv2.imshow("recording", frame)

