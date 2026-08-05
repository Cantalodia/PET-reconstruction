import numpy as np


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
        return self.point + t * self.direction

    def __repr__(self):
        return (
            f"LOR(point={self.point}, "
            f"direction={self.direction})"
        )