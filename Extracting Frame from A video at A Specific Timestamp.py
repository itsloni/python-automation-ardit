import cv2

video = cv2.VideoCapture("video1.mp4")

number_frames = video.get(cv2.CAP_PROP_FRAME_COUNT)
fps = video.get(cv2.CAP_PROP_FPS)
#print(number_frames,fps)
timestamp = "00:00:02.75"
timestamp_list = timestamp.split(":")
timestamp_float_list = [float(i) for i in timestamp_list]
hours, minutes, seconds = timestamp_float_list
print(hours, minutes, seconds)

frame_number = hours * 3600 * fps + minutes * 60 * fps + seconds * fps
print(frame_number)
video.set(1, frame_number) # The 1 is just a secret Id that says current position of frame Every
# video property in OpenCV has a secret ID number (0 = current position in milliseconds, 1 = current position in
# frame numbers, 3 = video width, 4 = video height
success, frame = video.read()
print(success)
cv2.imwrite(f"video-frame-time-extraction/frame at {hours}:{minutes}:{seconds}.jpeg", frame)

