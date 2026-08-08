import im2gray
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from data_structure import LOR,sinogram
import random
from matplotlib.widgets import Slider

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
            # Slider
        ax_slider = plt.axes([0.2, 0.05, 0.6, 0.03])

        slider = Slider(
        ax=ax_slider,
        label="LOR",
        valmin=0,
        valmax=len(self.emitted) - 1,
        valinit=0,
        valstep=1,
    )
        lor = self.emitted[0]

        p = np.asarray(lor.point)
        d = np.asarray(lor.direction)

        t = np.linspace(-500,500, 100)
        points = p + t[:, None] * d

        line, = ax.plot(points[:, 0], points[:, 1])
        ax.imshow(self.img)
        plt.imshow(self.img)
        circle = patches.Circle(tuple(self.center), radius=self.radius, edgecolor='g', facecolor='red', linewidth=2)
        ax.add_patch(circle)

        def update(val):
            i = int(slider.val)

            lor = self.emitted[i]
            p = np.asarray(lor.point)
            d = np.asarray(lor.direction)
            t = np.linspace(-500,500,100)   
            points = p + t[:, None] * d

            line.set_data(points[:, 0], points[:, 1])

            ax.set_title(f"LOR {i} / {len(self.emitted)-1}")
            fig.canvas.draw_idle()

        # for lor in self.emitted:
        #     p = lor.point
        #     d = lor.direction
        #     t = np.linspace(-500,500,100)
        #     r = lor.point + t[:,None] * lor.direction
        slider.on_changed(update)

        ax.set_title(f"LOR 0 / {len(self.emitted)-1}")
        plt.show()
        
    def create_tumor(self,img):
        self.img = img
        self.center = [70,200]
        self.radius = 10
        
        
    def simulate_emission(self,n_event):
        emitted = []
        for i in range(n_event):
            theta = random.uniform(0, 2 * np.pi)
            rho = self.radius * np.sqrt(random.uniform(0,1))
            xg = self.center[0] + rho * np.cos(theta)
            yg = self.center[1] + rho * np.sin(theta)
            dir = [random.uniform(0,1),random.uniform(0,1)]
            emitted.append(LOR(np.array([xg,yg]),dir))
        self.emitted = emitted


if __name__=="__main__":
    # im2gray()
    img = plt.imread("data/kenichi_gray.png")
    tumor = disease()
    tumor.create_tumor(img)
    tumor.simulate_emission(1000)
    tumor.visualize_with_lor()