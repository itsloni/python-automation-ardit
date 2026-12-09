# Here we're gonna create QRcodes directly from url links such that the qrcode take the person who scans ot to the particular url
# for this we need  to import the qrcode library
# NOTE: we would also need another library that is used for image processing particular for qrcodes . it is 'pillow'. you simply do pip install Pillow
import qrcode
img = qrcode.make("https://google.com") # Here we're creating/making the image and adding the link to which the image should link to
img.save("qr1.png") # This generates the image and drops it in your current directory


