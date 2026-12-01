import cv2

video = cv2.VideoCapture(0)
success, frame = video.read()
height = frame.shape[0]
width = frame.shape[1]
haar_cascade = cv2.CascadeClassifier("faces.xml")
output = cv2.VideoWriter("live_cam.avi", cv2.VideoWriter.fourcc(*"DIVX"), 15, (width, height))

while success:
    faces = haar_cascade.detectMultiScale(frame, 1.1, 4)
    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 255), 4)
    cv2.imshow("Recording", frame) # This is the line you use to add the live  videos. it shows in realtime each frame after drawing the rectangle.
    key = cv2.waitKey(1) # THod line is important cause it is what tells yputr system wait a millisecond so you system doesnt glitch as it give s teh video in real time.
    if key == ord('q'): #c This line actually allows you to just cancel or end the live once yu press "q"
        break
    output.write(frame)
    success, frame = video.read()


output.release()