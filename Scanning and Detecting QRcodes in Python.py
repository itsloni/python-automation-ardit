import webbrowser
import cv2


image = cv2.imread("qr.png")
detector = cv2.QRCodeDetector()

url, coords, pixels = detector.detectAndDecode(image)

print(url) #  So this gives you the details for the qrcode
webbrowser.open(url) # It will then open the url in your default browser. You will have to go to your webbrowser to then find the tab or webpage opened automatically.


