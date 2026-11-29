import cv2
from pathlib import Path
import numpy  # This allows u create multidimensional arrays

columns = 3
rows = 2

horizontal_margin = 40
vertical_margin = 20

dir_images = Path("image-collage-folder")
images_path = list(dir_images.glob("**/*")) # This was in a list cause the for loop in the script used it more than once . The list made it reusable
print("HELLOO")
print(images_path)
images_list = []
for image in images_path:
    images_list.append(image)

img_objects = [cv2.imread(image) for image in images_path]
print(img_objects)
shape = cv2.imread(images_list[0]).shape
print(shape)

# Here we have to create white background image so we cann set uo the collage and we use numpy for that as below but also note that 'numpy.zeros()' arraye gets 2 ARGUMENTS TEH DIMENSIONS AND THE :
big_image = numpy.zeros((shape[0] * rows + horizontal_margin * (rows +1), shape[1] * columns + vertical_margin * (columns + 1), shape[2]), numpy.uint8)
big_image.fill(255)
# cv2.imwrite("new_bg.jpeg", big_image) # Her we see that the image was black cause the big_image has its pixels set to 0, 0, 0. but we can easily change that by using the .fill() method on big_image. but that must be doen befor ethis line.

positions= [(x, y) for x in range(columns) for y in range(rows)]
print(positions)

for (pos_x, pos_y), image in zip(positions, img_objects):
    x = pos_x * (shape[1] + vertical_margin) + vertical_margin
    y = pos_y * (shape[0] + horizontal_margin) + horizontal_margin
    big_image[y:y + shape[0], x: x + shape[1]] = image

cv2.imwrite("new_bg.jpeg", big_image)

