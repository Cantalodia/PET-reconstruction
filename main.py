import im2gray
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import lor


np.random.seed(42)
class disease:
    def __init__(self,center=None,radius=None,img=None):
        self.center = center
        self.radius = radius
        self.img = img
        self.emitted = None
    
    def visualize(self):
        fig,ax = plt.subplots()
        ax.imshow(self.img)
        plt.imshow(self.img)
        circle = patches.Circle(tuple(self.center), radius=self.radius, edgecolor='g', facecolor='red', linewidth=2)
        ax.add_patch(circle)
        plt.show()
        
    def visualize_with_lor(self):
        fig,ax = plt.subplots()
        ax.imshow(self.img)
        plt.imshow(self.img)
        circle = patches.Circle(tuple(self.center), radius=self.radius, edgecolor='g', facecolor='red', linewidth=2)
        ax.add_patch(circle)
        plt.show()
        
    def create_tumor(self,img):
        self.img = img
        self.center = [70,200]
        self.radius = 10
        
        
    def simulate_emission(self,n_event):
        emitted = []
        for i in range(n_event):
            xg = np.random.randint(self.center[0]-self.radius,self.center[0]+self.radius)
            yg = np.random.randint(self.center[1]-self.radius,self.center[1]+self.radius)
            dir = np.random.random(2)
            emitted.append(lor(np.array([xg,yg]),dir))
        self.emitted = emitted


if __name__=="__main__":
    # im2gray()
    img = plt.imread("data/kenichi_gray.png")
    tumor = disease()
    tumor.create_tumor(img)
    tumor.visualize()