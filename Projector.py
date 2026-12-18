import numpy as np

class Projector:
    def __init__(self, grid_size=[[0,255],[0,255]], voxel_size=[1,1]):
        """
        Initialize the Projector.

        Parameters
        ----------
        method : str
            The method to use for projection.
        grid_size : list of list, optional
            The size of the grid. Default is [[0,255],[0,255]].
        voxel_size : list of float, optional
            The size of each voxel. Default is [1,1].
        """
        self.grid_size = grid_size
        self.voxel_size = voxel_size

    def grid_endpoints(self, lor):
        """
        Calculate the intersection points of the LOR with the grid boundaries.

        Parameters
        ----------
        lor : LOR
            The line of response for which to calculate grid endpoints.

        Returns
        -------
        tuple
            A tuple containing the two intersection points of the LOR with the grid boundaries.
        """
        O, d = lor.point, lor.direction
        xmin = self.grid_size[0][0]
        xmax = self.grid_size[0][1]
        ymin = self.grid_size[1][0]
        ymax = self.grid_size[1][1]
        # Intersection
        tx = [(xmin - O[0]) / d[0], (xmax - O[0]) / d[0]]
        ty = [(ymin - O[1]) / d[1], (ymax - O[1]) / d[1]]
        tmin = max(tx,ty)
        tmax = min(tx,ty)
        if tmin > tmax:
            return None  # No intersection
        p1 = O + tmin * d
        p2 = O + tmax * d
        return p1, p2

    def system_matrix(self, tumor):
        # Implement the system matrix calculation
        system_matrix = np.zeros((self.grid_size[0][1]-self.grid_size[0][0], self.grid_size[1][1]-self.grid_size[1][0]))
        for i in range(tumor.emitted):
            lor = tumor.emitted[i]
            indices, lengths = self.siddon(lor)
            # Accumulate system matrix with lengths for each voxel
            system_matrix[indices[:,0], indices[:,1]] += lengths

        return system_matrix

    def sensitivity_matrix(self,tumor):
        # Implement the sensitivity matrix calculation
        sensitivity_matrix = np.zeros((self.grid_size[0][1]-self.grid_size[0][0], self.grid_size[1][1]-self.grid_size[1][0]))
        for i in range(tumor.emitted):
            lor = tumor.emitted[i]
            indices, lengths = self.siddon(lor)
            # Accumulate sensitivity matrix with lengths for each voxel
            sensitivity_matrix[indices[:,0], indices[:,1]] += lengths

        return sensitivity_matrix

class Siddon(Projector):
    def __init__(self, grid_size=[[0,255],[0,255]], voxel_size=[1,1]):
        super().__init__(grid_size, voxel_size)

    def project(self, lor):
            # Implement the Siddon algorithm for ray tracing
            # This is a placeholder for the actual implementation
            p1,p2 = self.grid_endpoints(lor)
            if p1 is None or p2 is None:
                return []  # No intersection with the grid
            # Calculate the voxels intersected by the LOR
            d = (p2 - p1)/np.linalg.norm(p2 - p1)
            alpha_x = (np.arange(self.grid_size[0][0], self.grid_size[0][1]+self.voxel_size[0], self.voxel_size[0]) - p1[0])
            alpha_y = (np.arange(self.grid_size[1][0], self.grid_size[1][1]+self.voxel_size[1], self.voxel_size[1]) - p1[1])
            alpha = [alpha_x, alpha_y]
            for ax in range(2):
                if d[ax] == 0:
                    continue
                imin = (p1[ax] - self.grid_size[ax][0])/self.voxel_size[0]
                imax = (p2[ax] - self.grid_size[ax][1])/self.voxel_size[ax]
                if imin > imax:
                    imin, imax = imax, imin
                imin = int(np.floor(imin))
                imax = int(np.ceil(imax))
    
                for i in range(imin, imax):
                    xi = p1[ax] + i * self.voxel_size[ax]
                    alpha[ax][i] = (xi - p1[ax])/d[ax]
    
            # Sort alpha values and remove duplicates
            sorted_alpha = np.unique(np.sort(np.concatenate(alpha)))
            # system_mat = np.zeros((len(sorted_alpha)-1, 2))
            indices = np.zeros((len(sorted_alpha)-1, 2), dtype=int)
            lengths = np.zeros(len(sorted_alpha)-1)
    
            for i in range(len(sorted_alpha)-1):
                alpha_i = sorted_alpha[i]
                alpha_next = sorted_alpha[i+1]
                length = np.linalg.norm(p2-p1) * (alpha_next - alpha_i)
                mid = (alpha_next + alpha_i)/2
                idx_i = np.floor(p1[0] + mid * lor.direction[0])
                idx_j = np.floor(p1[1] + mid * lor.direction[1])
                indices[i] = [idx_i, idx_j]
                lengths[i] = length
                # Accumulate system matrix with calculated length for the voxel at (idx_i, idx_j)
                # system_mat[idx_i, idx_j] = length
    
    
            return indices, lengths