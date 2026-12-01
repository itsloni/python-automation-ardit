import cv2
from pathlib import Path



video = cv2.VideoCapture("video1.mp4")
haar_cascade = cv2.CascadeClassifier("faces.xml")
success, frame = video.read()
height = frame.shape[0]
width = frame.shape[1]

output = cv2.VideoWriter("output.avi", cv2.VideoWriter.fourcc(*"DIVX"), 30, (width, height)) # This is the standard way to save/ output a your frames as a video

while success:
    faces = haar_cascade.detectMultiScale(frame, 1.1, 4)
    for (x,y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 255), 4 )
    output.write(frame) # Writing the frame inside the output and its typically the equivalent of teh "imwrite" which is for frames/images
    success, frame = video.read()

output.release() # This is  to then release the entire footage as a single video. you know it adds frames together for the video and all.
