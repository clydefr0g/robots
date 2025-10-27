from abc import ABC, abstractmethod
from lib.robot import Robot

class BaseCommandSet(ABC):
    def __init__(self, robot: Robot, command: str) -> None:
        self._move_distance = 1
        self._robot = robot
        self._command = command
        self.validate()
    
    @abstractmethod
    def validate(self):
        raise NotImplementedError("Subclasses must implement this method.")
    
    def execute(self):
        for instr in self._command:
            self.do_instruction(instr)

    @abstractmethod
    def do_instruction(self, instruction: str):
        raise NotImplementedError("Subclasses must implement this method.")


class CommandSet(BaseCommandSet):
    
    def __init__(self, Robot: Robot, command: str) -> None:
        super().__init__(Robot, command)

    def validate(self):
        valid_commands = {'L', 'R', 'F'}
        for command in self._command.upper():
            if command not in valid_commands:
                raise ValueError("Invalid command in sequence.")    

    def execute(self):
        return super().execute()
    
    def do_instruction(self, instruction: str):
        if self._robot.status == 'LOST':
            return "Unable to execute instruction. Rover appears to be lost."
                
        command_methods = {
            'L': self._rotate,
            'R': self._rotate,
            'F': self._move
        }

        if instruction in command_methods:
            if instruction in ['L', 'R']:
                command_methods[instruction](instruction)
            else:
                command_methods[instruction]()  

    def _rotate(self, direction):
        orientations = ['N', 'E', 'S', 'W']
        o = self._robot.orientation
        idx = orientations.index(o)
        if direction == 'R':
            o = orientations[(idx + 1) % 4]
        elif direction == 'L':
            o = orientations[(idx - 1) % 4]

        self._robot.set_orientation(o)
    
    def _move(self):

        new_x, new_y = self._robot.coordinates
        orientation = self._robot.orientation

        if orientation == 'N':
            new_y += self._move_distance
        elif orientation == 'S':
            new_y -= self._move_distance
        elif orientation == 'E':
            new_x += self._move_distance
        elif orientation == 'W':
            new_x -= self._move_distance

        try:
            self._robot.set_coordinates(new_x, new_y)
        except ValueError:
            print("Movement blocked due to previous rover loss.")


class CommandSetV2(CommandSet):
    def __init__(self, robot: Robot, command: str) -> None:
        super().__init__(robot, command)
        
    def validate(self):
        valid_commands = {'L', 'R', 'F', 'B'}
        for command in self._command.upper():
            if command not in valid_commands:
                raise ValueError("Invalid command in sequence.")
    
    def do_instruction(self, instruction: str):
        if self._robot.status == 'LOST':
            return "Unable to execute instruction. Rover appears to be lost."
                
        command_methods = {
            'L': self._rotate,
            'R': self._rotate,
            'F': self._move,
            'B': self._move
        }

        if instruction in command_methods:
            if instruction in ['L', 'R']:
                command_methods[instruction](instruction)
            else:
                command_methods[instruction](backward=(instruction=='B'))


    def _move(self, backward=False):

        new_x, new_y = self._robot.coordinates
        orientation = self._robot.orientation

        move_distance = -self._move_distance if backward else self._move_distance

        if orientation == 'N':
            new_y += move_distance
        elif orientation == 'S':
            new_y -= move_distance
        elif orientation == 'E':
            new_x += move_distance
        elif orientation == 'W':
            new_x -= move_distance

        try:
            self._robot.set_coordinates(new_x, new_y)
        except ValueError:
            print("Movement blocked due to previous rover loss.")