# Here we're going to use python to start the computer webcam and use a flask webcam to stream the
# video being captured form the computer webcam.
# So Basically we'll access the webapp from teh same network.
import cv2
from flask import Flask, render_template, Response
video = cv2.VideoCapture(0)

def get_frame():
    while True:# This is a generator function because at the bottom we use yield NOT return
        success, frame = video.read()
        encoded_success, encoded_image = cv2.imencode(".jpg", frame) # We're encoding because we want to display it on a web app not on the
        # laptop. so that means if it was just to view it on our system we DO NOT USE encode. # The output here is in a tuple which give success
        # and the frame we want only the frame
        frame = encoded_image.tobytes() # Then we create a new variable that converts the frame to bytes.
        yield(b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame + b'\r\n') #Here we use yield to create the header of
        # the image cause the image is in byte then we add the frame which is a byte and then a break line.


app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")


@app.route("/video_feed_url")
def video_feed():
    return Response(get_frame(), mimetype='multipart/x-mixed-replace; boundary=frame')


# if __name__ == '__main__':
#     app.run(debug=True, use_reloader=False) # This particular line involves accessing the live webcam on your computer within your sepcific network

# To have oen where you can now access the live webcam on another device within the same specific network you have to replace line 25 and 26  with teh line below:
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, host="0.0.0.0", port=5001)















