import unittest
from lib.robot import Robot
from lib.terrain import Terrain


class TestRoverSamples(unittest.TestCase):
    def test_rover(self):
        
        terrain = Terrain(6, 4, "Test Terrain")

        rover1 = Robot(terrain, 1, 1, "E")
        rover1.instruct("RFRFRFRF")
        print(rover1)
        self.assertEqual(str(rover1), "1 1 E")

        rover2 = Robot(terrain, 3, 2, "N")
        rover2.instruct("FRRFLLFFRRFLL")
        print(rover2)
        self.assertEqual(str(rover2), "3 3 N LOST")

        rover3 = Robot(terrain, 0, 3, "W")
        rover3.instruct("LLFFFLFLFL")
        print(rover3)
        self.assertEqual(str(rover3), "2 3 S")
    
    
    if __name__ == '__main__':
        unittest.main()
