import cv2

video = cv2.VideoCapture("video.mp4")
# print(video.read()) # .read returns a tuple which contains a boolean which shows that 'true' the frame has been found, and if after the 90th time u use the .read() then it shows false, and a numpy array list which contains
# gets the first first and then when teh .read is repeated gets the next frame in line and so on. so repeating this exact line "print(video.read())" below and read prints the second frame of the
# 90 frames in the array, and if u keep on repeating it it prints the next frame in line which is the 3rd frame.

success, frame = video.read()

count = 1
while success:
    cv2.imwrite(f"Extracted-Frames-from-video/{count}.jpg", frame)
    success, frame = video.read()
    count += 1