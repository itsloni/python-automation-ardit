import cv2

video = cv2.VideoCapture(0)
success, frame = video.read()
height = frame.shape[0]
width = frame.shape[1]
haar_cascade = cv2.CascadeClassifier("faces.xml")
output = cv2.VideoWriter("live_cam.avi", cv2.VideoWriter.fourcc(*"DIVX"), 15, (width, height)) # To save the webcam video as output

while success:
    faces = haar_cascade.detectMultiScale(frame, 1.1, 4)
    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 255), 4)
    cv2.imshow("Recording", frame) # is strictly for displaying an image or live video feed in a desktop pop-up window.
    key = cv2.waitKey(1) # THod line is important cause it is what tells yputr system wait a millisecond so you system doesnt glitch as it give s teh video in real time.
    if key == ord('q'): #c This line actually allows you to just cancel or end the live once yu press "q"
        break
    output.write(frame)
    success, frame = video.read()


output.release()
video.release() #  You add this line whe using the "imshow()" method in cv2 . It unlocks your physical webcam so other apps can use it.So when doing
# live webcam this line is important to release the webcam and make it free for your system to use it when you are done else oit will be on in background.
cv2.destroyAllWindows() # You add this line whe using the "imshow()" method in cv2 also why?  forces the pop-up preview window to close instead of freezing or crashing.

## NOTE: If you just want live face detection on your screen, simply
# remove every line with output (cv2.VideoWriter, output.write(), and output.release()).

