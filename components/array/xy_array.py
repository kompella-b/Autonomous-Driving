"""
xy_array.py
"""

from math import sin, cos
import numpy as np

class XYArray:
    def __init__(self, data):
        """
        constructor
        data: np.array([[x1, x2, ..., xn], [y1, y2, ..., yn]])
        """

        self.data = data

    def homogenous_transformation(self, x, y, angle_rad):
        """
        Function for homogenous transformation
        x: amount of x-axis translation
        y: amount of y-axis translation
        angle_rad: rotation angle[rad]
        return transformed XYArray object
        """

        angle_cos = cos(angle_rad)
        angle_sin = sin(angle_rad)

        rotation_matrix = np.array([[angle_cos, -angle_sin], [angle_sin, angle_cos]])
        
        rotation_data = rotation_matrix @ self.data

        translated_data = rotation_data + np.ones(rotation_data.shape) * np.array([[x], [y]])

        return XYArray(translated_data)
    
    def get_data(self):
        """
        Return array data
        Type is ndarray object
        """
        return self.data
    
    def get_x_data(self):
        """
        Return x array data
        type is ndarray object
        """
        return self.data[0, :]
    
    def get_y_data(self):
        """
        Return y array data
        type is ndarray object
        """
        return self.data[1, :]
    
    def get_dimension(self):
        """
        Return x-y array data's dimesion value
        """

        return self.data.ndim
    