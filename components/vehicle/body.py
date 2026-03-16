"""
body.py
"""

import numpy as np
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).absolute().parent) + "/../array")
from components.array.xy_array import XYArray

class Body: 
    """
    Vehicle Body class
    """

    def __init__(self, spec):
        """
        Constructor
        spec: object of VehicleSpecification class
        """

        self.spec = spec

        contour = np.array([[self.spec.f_edge_m, -self.spec.r_edge_m, -self.spec.r_edge_m, self.spec.f_edge_m, self.spec.f_edge_m], 
                            [self.spec.width_m, self.spec.width_m, -self.spec.width_m, -self.spec.width_m, self.spec.width_m]])
        self.array = XYArray(contour)

    def draw(self, axes, pose, elems):
        """
        Funtion to plot vehicle's body lines
        axes: Axes object of the figure
        pose: Vehicle's pose vector
        elems: List of plot objects
        """
        transformed_array = self.array.homogenous_transformation(pose[0, 0], pose[1, 0], pose[2, 0])
        body_plot,  = axes.plot(transformed_array.get_x_data(), transformed_array.get_y_data(), lw=self.spec.line_w, color=self.spec.color, ls=self.spec.line_type)
        elems.append(body_plot)