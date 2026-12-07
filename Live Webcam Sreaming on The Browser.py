# Here we're going to use python to start the computer webcam and use a flask webcam to stream the
# video being captured form the computer webcam.
# So Basically we'll access the webapp from teh same network.
import cv2

video = cv2.VideoCapture(0)

def get_frame(): # This is a generator function because at the bottom we use yield NOT return
    success, frame = video.read()
    encoded_success, encoded_image = cv2.imencode(".jpg", frame) # We're encoding because we want to display it on a web app not on the
    # laptop. so that means if it was just to view it on our system we DO NOT USE encode. # The output here is in a tuple which give success
    # and the frame we want only the frame
    frame = encoded_image.tobytes() # Then we create a new variable that converts the frame to bytes.
    yield(b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame + b'\r\n') #Here we use yield to create the header of
    # the image cause the image is in byte then we add the frame which is a byte and then a break line.

















