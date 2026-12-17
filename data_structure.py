import numpy as np



class Sinogram:
    def __init__(self):
        self.s = []
        self.phi = []

    def accumulate(self,s,phi):
        self.s.append(s)
        self.phi.append(phi)
        return self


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

    def grid_endpoints(self, grid_size):
        """
        Calcule les points d'intersection de la LOR avec les bords de la grille.

        Parameters
        ----------
        grid_size : array-like, shape (2,)
            Dimensions de la grille (largeur, hauteur).

        Returns
        -------
        tuple
            Une paire de points représentant les intersections avec les bords de la grille.
        """
        grid_size = np.asarray(grid_size, dtype=float)
        t = np.arange(-256,256,1)
        points = self.point_at(t)
        xborder = (np.floor(points[:, 0]) == 0) | (np.floor(points[:, 0]) == grid_size[0])
        yborder = (np.floor(points[:, 1]) == 0) | (np.floor(points[:, 1]) == grid_size[1])
        out = xborder | yborder
        if np.all(out):
            return None  # La LOR ne traverse pas la grille
        else:
            return points[~out][0], points[~out][-1]  # Retourne les deux points d'intersection 
        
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



