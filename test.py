import unittest
from lib.robot import Robot
from lib.command import CommandSetV2, CommandSet
from lib.terrain import Terrain


class TestRoverSamples(unittest.TestCase):
    def test_rover(self):
        
        terrain = Terrain(6, 4, "Test Terrain")

        rover1 = Robot(terrain, 1, 1, "E")
        CommandSet(rover1, "RFRFRFRF").execute()
        print(rover1)
        self.assertEqual(str(rover1), "1 1 E")

        rover2 = Robot(terrain, 3, 2, "N")
        CommandSet(rover2, "FRRFLLFFRRFLL").execute()
        print(rover2)
        self.assertEqual(str(rover2), "3 3 N LOST")

        rover3 = Robot(terrain, 0, 3, "W")
        CommandSet(rover3, "LLFFFLFLFL").execute()
        print(rover3)
        self.assertEqual(str(rover3), "2 3 S")
    
        # added a new command set that includes backward movement for fun
        # uses the first rover's starting position and moveset, adding in an extra BF, that should cancel each other out and leave the rover in the same position
        rover4 = Robot(terrain, 1, 1, "E")
        CommandSetV2(rover4, "RFRBFFRFRF").execute()
        print(rover4)
        self.assertEqual(str(rover4), "1 1 E")


    if __name__ == '__main__':
        unittest.main()
