from lib.robot import Robot
from lib.command import CommandSetV2, CommandSet
from lib.terrain import Terrain




INIT_TERRAIN_PROMT = "Maximum X,Y coordinates (e.g. 10 10) > "
INVALID_TERRAIN_INIT_MSG = "Invalid input. Please enter two integers separated by a space."
INIT_ROVER_PROMT = "Enter starting position and orientation for Rover {} (e.g., '0 0 N') > "
INVALID_INIT_MSG = "Invalid input. Please enter X Y and orientation (N, S, E, W)."
INVALID_COMMANDS_MSG = "Invalid commands. Please enter a sequence of L, R, F characters. Type EXIT to stop issuing commands for the current rover."
COMMANDS_PROMT = "Enter movement commands (L=left, R=right, F=move forwards or EXIT to stop issuing commands for the current rover) > "
REPEAT_PROMT = "Add another rover to fleet? (Y/N) > "


def validate_command_string(commands):    
    valid_commands = {'L', 'R', 'F'}
    for command in commands.upper():
        if command not in valid_commands and commands != 'EXIT':
            raise ValueError(INVALID_COMMANDS_MSG)  

def main():
    terrain_max_x = 0
    terrain_max_y = 0 

    print("Mars Rover Simulator")
    print("---------------------")
    print()
    print("Map out the surface of Mars:")
    
    input_fail = True
    while input_fail is True:
        try:
            terrain_max_x, terrain_max_y = input(INIT_TERRAIN_PROMT).split(" ")
            input_fail = False
        except ValueError:
            print(INVALID_TERRAIN_INIT_MSG)
            
    terrain = Terrain(int(terrain_max_x) + 1, int(terrain_max_y) + 1, "Mars Surface")
    print("Terrain [{}] initialized.  Width: {}, Height: {}".format(terrain.name, terrain.width, terrain.height))
    print()
    print("Deploy your Autonomous Rovers now!")
    
    end = False

    fleet = []

    while end is False:
        input_fail = True
        while input_fail is True:
            try:
                x, y, orientation = input(INIT_ROVER_PROMT).split(" ")
                input_fail = False
            except ValueError:
                print(INVALID_INIT_MSG)

        r = Robot(terrain, int(x), int(y), orientation.upper())
        
        print("Rover status:", r)
        commands = input(COMMANDS_PROMT)
        validate_command_string(commands)
        while commands.upper() != 'EXIT':
            command_set = CommandSet(r, commands).execute()
            # r.instruct(commands)
            print("Rover status:", r)
            commands = input(COMMANDS_PROMT)
        fleet.append(r)

        cont = (input(REPEAT_PROMT))
        while cont.upper() not in ['Y', 'N']:
            cont = input(REPEAT_PROMT)
        
        end = True if cont.upper() == 'N' else False
    

    print("Current Fleet Status:")
    for rover in fleet:
        print(rover)
      

if __name__ == "__main__":
    main()  

