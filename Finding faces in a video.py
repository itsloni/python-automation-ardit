import cv2
from pathlib import Path



video = cv2.VideoCapture("video1.mp4")
# image = cv2.imread("safari.jpeg")
# number_frames = video.get(cv2.CAP_PROP_FRAME_COUNT)
haar_cascade = cv2.CascadeClassifier("faces.xml")
frame = video.read()

faces = haar_cascade.detectMultiScale(frame, 1.1, 4)
print(faces)

success, frame = video.read()
count = 1
while success:
    cv2.imwrite(f"Extracted-Frames-from-video/{count}", frame)
    success, frame = video.read()
    count += 1