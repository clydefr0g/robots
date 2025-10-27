
class Terrain:
    def __init__(self, terrain_width, terrain_height, name=None,):
        self.name = name or "Unknown Terrain"
        self.width = terrain_width
        self.height = terrain_height
        self.max_x = terrain_width - 1
        self.max_y = terrain_height - 1
        self.__map = ["*" for _ in range(terrain_width * terrain_height)]
        self.visual_map = [[] for _ in range(terrain_width * terrain_height)]


    def __check_terrain_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height


    def __set_coordinate(self, x, y, symbol):
        if self.__check_terrain_bounds(x, y):
            if self.__map[y * self.width + x] != "L":
                self.__map[y * self.width + x] = symbol
    

    def __drop_sos_beacon(self, x, y):
        if x < 0 or x >= self.width:
            last_seen_x = max(0, min(x, self.width - 1))
            self.__set_coordinate(last_seen_x, y, "L")
            return last_seen_x, y, "LOST"

        if y < 0 or y >= self.height:
            last_seen_y = max(0, min(y, self.height - 1))
            self.__set_coordinate(last_seen_y, x, "L")
            return x, last_seen_y, "LOST"


    def update_rover_position(self, x, y, orientation):
        if self.__check_terrain_bounds(x, y) is True:
            self.__set_coordinate(x, y, self.__get_orientation_symbol(orientation))
            return x, y, "NORMAL"
        else:
            return self.__drop_sos_beacon(x, y)


    def probe_for_sos(self, x, y):
        denied_directions = []
        if self.__map[y * self.width + x] == "L":
            if y == 0:
                denied_directions.append('S')
            if y == self.height - 1:
                denied_directions.append('N')
            if x == 0:
                denied_directions.append('W')
            if x == self.width - 1:
                denied_directions.append('E')
        
        return denied_directions
    

    def __get_orientation_symbol(self, orientation):
        symbols = {
            'N': '^',
            'E': '>',
            'S': 'v',
            'W': '<'
        }
        return symbols.get(orientation.upper(), '?')