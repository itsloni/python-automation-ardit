import cv2
import numpy as np
foreground = cv2.imread("giraffe.jpeg")
background = cv2.imread("safari.jpeg")

#SO TO check what pixels are available or rather the colour of the pixel u want to remove you check lik below
print(foreground[40, 40]) # remember this was how watermarking an image started . basically it showed us that the pixel for the green was [ 28 255  76] so thats what we k o wis the green
width = foreground.shape[1]
height = foreground.shape[0]
# Then we iterate through foreground basically iterating over each pixels in the image along the width
# Understand this that for each of these for loop it is like the y,x plane in a graph you need the 2 coordinates to know a point.
#SEE undrstand this below :
# Quick Cheat Sheet for OpenCV's Coordinate Flip
# Width FIRST (x, y) or (width, height) -Used in OpenCV functions:
# cv2.resize(image, (new_width, new_height))
# cv2.rectangle(image, (x, y), (x + w, y + h), ... )
# cv2.putText(image, "text", (x, y), ... )
# Height FIRST [y, x] or (height, width) -Used on the image array itself:
# image.shape returns (height, width, channels)
# image[y:, x:] slices [rows, columns] = [height, width]
resized_background = cv2.resize(background, (width, height))# This is important to size the background image to foreground size


for x in range(width):
    for y in range(height):
        pixel = foreground[y, x] # so that is why y which is the height is first. Now the coordinates represent the pixels
        if np.any(pixel == [1, 255, 0]): # Now this line is very strict and u know some of the colors un the border of the animals may not be exactly the pixel colour, so we 'import numpy as np' and then add the 'np.any()' method.
            foreground[y, x] = resized_background[y, x]

cv2.imwrite("new_giraffe_bg.jpeg", foreground)

