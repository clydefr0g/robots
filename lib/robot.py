import random
from abc import ABC, abstractmethod


class Robot:
    def __init__(self, terrain, x_coordinate=None, y_coordinate=None, orientation=None, name = None):
        self._name = name \
        or "AMR-{}".format(random.randint(1000, 9999))
        
        self._terrain = terrain
        self._status = "NORMAL"
        self._x_coordinate = x_coordinate if x_coordinate else 0
        self._y_coordinate = y_coordinate if y_coordinate else 0
        self._orientation = orientation if orientation else "N"

        self._terrain.update_rover_position(self._x_coordinate, self._y_coordinate, self._orientation)

    @property
    def name(self):
        return self._name

    @property
    def coordinates(self):
        return (self._x_coordinate, self._y_coordinate)
    
    @property
    def orientation(self):
        return self._orientation

    @property
    def status(self):  
        return self._status

    def __str__(self):
        return "{} {} {} {}".format(self._x_coordinate, self._y_coordinate, self.orientation, self.status if self.status=='LOST' else "").strip()
    
    def set_orientation(self, orientation):
        self._orientation = orientation
        self._status = self._terrain.update_rover_position(self._x_coordinate, self._y_coordinate, self.orientation)

    def set_coordinates(self, x, y):
        no_go_directions = self._terrain.probe_for_sos(self._x_coordinate, self._y_coordinate)
        if self._orientation in no_go_directions:
            raise ValueError("Movement in this direction is blocked due to previous rover loss.")

        self._x_coordinate, \
        self._y_coordinate, \
        self._status = self._terrain.update_rover_position(x, y, self.orientation)
