import im2gray
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from data_structure import LOR, Sinogram
import random
from matplotlib.widgets import Slider
from disease import disease
np.random.seed(42)


if __name__=="__main__":
    # im2gray()
    img = plt.imread("data/kenichi_gray.png")
    
    tumor = disease()
    tumor.create_tumor(img)
    tumor.simulate_emission(1000)
    tumor.visualize_with_lor()
    input("Press Enter to continue...")
    sinogram = tumor.generate_sinogram()
    sinogram.visualize()
    
    