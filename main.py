import im2gray
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import lor

class tumor:
    def __init__(self,center=None,radius=None,img=None):
        self.center = center
        self.radius = radius
        self.img = img
    
    def visualize(self):
        fig,ax = plt.subplots()
        ax.imshow(self.img)
        plt.imshow(self.img)
        circle = patches.Circle(tuple(self.center), radius=self.radius, edgecolor='g', facecolor='none', linewidth=2)
        ax.add_patch(circle)
        plt.show()
        
    def create_tumor(self,img):
        self.img = img
        self.center = [70,200]
        self.radius = 10
        
        
    def simulate_emission(self):
        

if "__name__"=="__main__":
    im2gray()

    pass