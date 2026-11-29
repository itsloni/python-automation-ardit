# Here we still use Opencv to process video types and we'll do :
# extracting single frames,
# removing background of the video
# replacing background with something else
# resizing video with python all these with opencv

# To work on the video we first off need teh information like the resolution size, extracting the number of
# frames, and also frames per seconds eg like 30fps etc and resolution is basically the number pixels horizontally and
# vertically.

import cv2

video = cv2.VideoCapture("video.mp4") #Note: just like .imread/imwrite etc for videos we use .videoCapture() and it accepts arguments such as path or the location of the webcam of your system, and then '1' if its secondary camera or '0' if its your local webcam

width = video.get(cv2.CAP_PROP_FRAME_WIDTH) # This will give you the width of the video
height = video.get(cv2.CAP_PROP_FRAME_HEIGHT) # Height is the resolution of the video
num_of_frames = video.get(cv2.CAP_PROP_FRAME_COUNT) # Gives TOTAL number of frames
fps = video.get(cv2.CAP_PROP_FPS) # Gives the number of frames per second

print(width, height, num_of_frames, fps)
