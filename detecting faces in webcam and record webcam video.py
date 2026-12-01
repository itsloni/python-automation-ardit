# We're gonna access the webcam of this system
import cv2
video = cv2.VideoCapture("video1.mp4")
success, frame = video.read()
haar_cascade = cv2.CascadeClassifier("faces.xml")


while True:
    faces = haar_cascade.detectMultiScale(frame, 1.1, 4)
