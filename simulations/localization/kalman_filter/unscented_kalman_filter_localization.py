"""
unscented_kalman_filter_localization.py
"""

# import path setting
import sys
from pathlib import Path

abs_dir_path = str(Path(__file__).absolute().parent)
relative_path = "/../../../components/"

"""sys.path.append(abs_dir_path + relative_path + "visualization")
sys.path.append(abs_dir_path + relative_path + "state")
sys.path.append(abs_dir_path + relative_path + "vehicle")
sys.path.append(abs_dir_path + relative_path + "course/cubic_spline_course")
sys.path.append(abs_dir_path + relative_path + "control/pure_pursuit")
sys.path.append(abs_dir_path + relative_path + "sensors")
sys.path.append(abs_dir_path + relative_path + "sensors/gnss")
sys.path.append(abs_dir_path + relative_path + "localization/kalman_filter")"""


# import component modules
from components.visualization.global_xy_visualizer import GlobalXYVisualizer
from components.visualization.min_max import MinMax
from components.visualization.time_parameters import TimeParameters
from components.vehicle.vehicle_specification import VehicleSpecification
from components.state.state import State
from components.vehicle.four_wheels_vehicle import FourWheelsVehicle
from components.course.cubic_spline_course.cubic_spline_course import CubicSplineCourse
from components.control.pure_pursuit.pure_pursuit_controller import PurePursuitController
from components.sensors.sensors import Sensors
from components.sensors.gnss.gnss import Gnss
from components.localization.kalman_filter.unscented_kalman_filter_localizer import UnscentedKalmanFilterLocalizer


# flag to show plot figure
# when executed as unit test, this flag is set as false
show_plot = True


def main():
    """
    Main process function
    """
    
    # set simulation parameters
    x_lim, y_lim = MinMax(-5, 55), MinMax(-20, 25)
    vis = GlobalXYVisualizer(x_lim, y_lim, TimeParameters(span_sec=30), gif_name="Unscented_kalman_filter_localization.gif")

    # create course data instance
    course = CubicSplineCourse([0.0, 10.0, 25, 40, 50],
                               [0.0, 4, -12, 20, -13],
                               20)
    vis.add_object(course)

    # create vehicle's spec instance
    spec = VehicleSpecification(area_size=20.0)
    
    # create vehicle's state instance
    state = State(color='b')
    
    # create controller instance
    pure_pursuit = PurePursuitController(spec, course, color='m')

    # create vehicle instance
    # set state, spec, controller, sensors and localizer instances as arguments
    gnss = Sensors(gnss=Gnss(x_noise_std=1.0, y_noise_std=1.0))
    ukf = UnscentedKalmanFilterLocalizer()
    vehicle = FourWheelsVehicle(state, spec, controller=pure_pursuit, sensors=gnss, localizer=ukf)
    vis.add_object(vehicle)

    # plot figure is not shown when executed as unit test
    if not show_plot: vis.not_show_plot()

    # show plot figure
    vis.draw()

# execute main process
if __name__ == "__main__":
    main()