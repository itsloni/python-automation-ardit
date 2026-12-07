from mss import MSS, tools

with MSS() as screen:
    part = {"top" : 40, "left" : 100, "width" : 300, "height" : 300}  # Here we need to create and specify the part of the screen as a variable and it must be a dictionary
    image = screen.grab(part) # You see unlike the full screen shot here we used .grab() method which grabs just parts unlike .shot() that for entire screenshot.
    tools.to_png(image.rgb, image.size, output="output.png") # The image.rgb get the pixels in colour and in bytes too