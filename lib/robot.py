import random


class Robot:
    def __init__(self, terrain, x_coordinate=None, y_coordinate=None, orientation=None, name = None):
        self.name = name \
        or "AMR-{}".format(random.randint(1000, 9999))
        
        self.terrain = terrain
        self.status = "NORMAL"
        self.x_coordinate = x_coordinate if x_coordinate else 0
        self.y_coordinate = y_coordinate if y_coordinate else 0
        self.orientation = orientation if orientation else "N"

        self.terrain.update_rover_position(self.x_coordinate, self.y_coordinate, self.orientation)


    def __str__(self):
        return "{} {} {} {}".format(self.x_coordinate, self.y_coordinate, self.orientation, self.status if self.status=='LOST' else "").strip()

    
    def __move(self, distance = 1):
        no_go_directions = self.terrain.probe_for_sos(self.x_coordinate, self.y_coordinate)

        if self.orientation in no_go_directions:
            return

        self.terrain.visual_map[self.y_coordinate * self.terrain.width + self.x_coordinate].remove(self) if self in self.terrain.visual_map[self.y_coordinate * self.terrain.width + self.x_coordinate] else None

        new_x = self.x_coordinate
        new_y = self.y_coordinate

        if self.orientation == 'N':
            new_y += distance
        elif self.orientation == 'S':
            new_y -= distance
        elif self.orientation == 'E':
            new_x += distance
        elif self.orientation == 'W':
            new_x -= distance
        
        self.x_coordinate, self.y_coordinate, self.status = self.terrain.update_rover_position(new_x, new_y, self.orientation)

        
        
        self.terrain.visual_map[self.y_coordinate * self.terrain.width + self.x_coordinate].append(self)


    def __rotate(self, direction):
        orientations = ['N', 'E', 'S', 'W']
        idx = orientations.index(self.orientation)
        if direction == 'R':
            self.orientation = orientations[(idx + 1) % 4]
        elif direction == 'L':
            self.orientation = orientations[(idx - 1) % 4]

        self.x_coordinate, self.y_coordinate, self.status = self.terrain.update_rover_position(self.x_coordinate, self.y_coordinate, self.orientation)
    
    def instruct(self, command):
        for instr in command:
            if self.status == 'LOST':
                break
            if instr == 'L':
                self.__rotate(instr)
            elif instr == 'R':
                self.__rotate(instr)
            elif instr == 'F':
                self.__move()