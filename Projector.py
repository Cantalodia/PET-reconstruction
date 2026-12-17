class Projector:
    def __init__(self, method, grid_size: list, voxel_size):
        self.method = method
        self.grid_size = grid_size
        self.voxel_size = voxel_size

    def retrieve_endpoints(self, lor):
        """
        Retrieve the endpoints of the LOR within the grid.

        Parameters
        ----------
        lor : LOR
            The line of response for which to retrieve endpoints.

        Returns
        -------
        tuple
            A tuple containing the two endpoints of the LOR within the grid.
        """
        # Implement the logic to retrieve endpoints based on the method
        point = lor.point
        direction = lor.direction
        p1 = lor.point_at(-1000)  # Arbitrary large negative value
        p2 = lor.point_at(1000)   # Arbitrary large positive value

    def siddeon(self, lor):
        # Implement the Siddon algorithm for ray tracing
        # This is a placeholder for the actual implementation

        pass


    