import Projector
import numpy as np



class Reconstructor:
    def __init__(self, system_matrix, sinogram,method="MLEM"):
        self.system_matrix = system_matrix
        self.sinogram = sinogram
        self.method = method

    def reconstruct(self,data, projector: Projector):
        estimate = np.ones((projector.grid_size[0][1]-projector.grid_size[0][0], projector.grid_size[1][1]-projector.grid_size[1][0]))

        # Implement the reconstruction algorithm here
        pass