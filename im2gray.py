import numpy as np
from PIL import Image

img = Image.open("data/kenichi.png")


# Convert to gray scale
gray_scale = img.convert("L")

# Resize and save 
gray_scale.resize([256,256]).save("data/kenichi_gray.png")
