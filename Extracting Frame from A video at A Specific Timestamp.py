import cv2
from datetime import datetime

video = cv2.VideoCapture("video1.mp4")

number_frames = video.get(cv2.CAP_PROP_FRAME_COUNT)
fps = video.get(cv2.CAP_PROP_FPS)

timestamp = "00:00:02.74"
timestamp_list = timestamp.split(":")
timestamp_float_list = [float(i) for i in timestamp_list]
print(timestamp_float_list)
hours, minutes, seconds = timestamp_float_list

frame_number = hours * 3600 * fps + minutes * 60 + fps+ seconds * fps

video.set(1, frame_number)
success, frame = video.read()
cv2.imshow(F"video-frame-time-extraction/frame at {hours}:{minutes}:{seconds}.jpeg", frame)

