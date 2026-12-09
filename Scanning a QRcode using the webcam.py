# This script wil ten read the webcam video, scan the frames and then capture teh QRcode and then gives you
import cv2
import webbrowser
detector = cv2.QRCodedetector()
video = cv2.VideoCapture(0) # What enters here is the path, it be 0/1 for webcam/secondary webcam or the path of teh video on you machine/system.

success, frame = video.read()
while success:
    url, coord, pixels = detector.detectAndDEcode(frame) # using the .detectAndDecode() method to scan each frame as they pass.
    if url:
        webbrowser.open(url)
        break
    cv2.imshow("recording", frame)
    if cv2.waitKey(1) == ord("q"):
        break
    success, frame = video.read()

video.release()
cv2.destroyAllWindows()
