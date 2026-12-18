import numpy as np
import matplotlib.pyplot as plt


class Sinogram:
    def __init__(self):
        self.s = []
        self.phi = []

    def accumulate(self,s,phi):
        self.s.append(s)
        self.phi.append(phi)
        return self
    
    def visualize(self):
        plt.figure(figsize=(8, 6))
        plt.scatter(self.s, self.phi, s=1)
        plt.xlabel('Distance from origin')
        plt.ylabel('Angle (radians)')
        plt.title('Sinogram')
        plt.grid()
        plt.show()


class LOR:
    def __init__(self, point, direction):
        """
        Parameters
        ----------
        point : array-like, shape (2,)
            Point appartenant à la LOR.

        direction : array-like, shape (2,)
            Vecteur directeur de la LOR.
        """
        self.point = np.asarray(point, dtype=float)

        direction = np.asarray(direction, dtype=float)

        norm = np.linalg.norm(direction)

        if norm == 0:
            raise ValueError(
                "Le vecteur directeur ne peut pas être nul."
            )

        # Normalisation pour avoir un vecteur unitaire
        self.direction = direction / norm

    def point_at(self, t):
        """
        Renvoie le point de la LOR correspondant au paramètre t.

        r(t) = point + t * direction
        """
        if isinstance(t, int):
            return self.point + t * self.direction
        elif isinstance(t, (list, np.ndarray)):
            t = np.asarray(t)
            return self.point + t[:, None] * self.direction

        
    def bin_sinogram(self):
        theta = np.arccos(np.dot(self.direction,np.array([1,0])))
        n = np.ones(2)
        n[0] = -self.direction[1]
        n[1] = self.direction[0]
        s = np.dot(n,self.point)
        return (s,theta)

    def __repr__(self):
        return (
            f"LOR(point={self.point}, "
            f"direction={self.direction})"
        )



