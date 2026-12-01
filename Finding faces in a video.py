import cv2
from pathlib import Path



video = cv2.VideoCapture("video1.mp4")
haar_cascade = cv2.CascadeClassifier("faces.xml")

success, frame = video.read()
faces = haar_cascade.detectMultiScale(frame, 1.1, 4)
count = 1
while success:

    for (x,y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 255), 4 )
    cv2.imwrite(f"Extracted-Frames-from-video/{count}.jpeg", frame)
    success, frame = video.read()
    count += 1