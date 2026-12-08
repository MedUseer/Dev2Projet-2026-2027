from model.Level import Level
from model.Grid import Grid
from view.GameInterface import GameInterface
from model.Program import Program
from model.Robot import Robot
import utils as u
import json
import time as t

robot = None

def record_level() -> None:
    print("\nenregistrement en cours ...")
    t.sleep(5)
    with open('data/level_record.json','r') as jsonFile: # reading in json file
        data_level = json.loads(jsonFile.read())

        for w in range(len(current_level.grid)): # serialiser the objet Cell
            for h in range(len(current_level.grid[w])):
                current_level.grid[w][h] = current_level.grid[w][h].type_cell
        
        #formatage name mangling -> name normal
        data_level.append(u.construct_dico(current_level.__dict__))
        
        with open('data/level_record.json','w') as jsonFile: # wirting in json file
            jsonFile.write(json.dumps(data_level,indent=4))
            print("enregistrement réussi !!!")

def create_level(interface : GameInterface,level : Level) -> None:

    """ """
    
    global current_level, current_interface, robot, grid, prog
    current_level = level
    current_interface = interface
    
    #create the title 
    title = str(input("Titre du niveau : "))
    
    #error manage missed

    current_level.title = title # update the model
    interface.window.after(0,interface.create_header,title,record_level) # update view
    
    #create of grid

    dimension = input("Dimensions pour la grille (ex. 5x5) : ").lower()
    #error manage missed
    width,height = u.parsing(dimension,"x")

    grid = Grid(width,height) # update the model
    grid.init_grid()
    current_level.grid = grid.grid

    interface.window.after(0,interface.create_grid_main,grid.grid)
    
    # set start_position and arrival_position in grid

    start_position = input("Position de départ du robot (ex. 2,2) : ")
    #error manage missed
    row_robot,col_robot = u.parsing(start_position,",")

    grid.grid[row_robot][col_robot].type_cell = "robot" #update the model -> Grid class
    interface.window.after(0,interface.create_grid_main,grid.grid)
    current_level.grid=grid.grid
    robot = Robot((row_robot,col_robot),"up")


    arrival_position = input("Position d'arriver du robot (ex. 0,0) : ")
    #error manage missed
    row_robot_arrival,col_robot_arrival = u.parsing(arrival_position,",")

    grid.grid[row_robot_arrival][col_robot_arrival].type_cell = "arrival"
    current_level.grid = grid.grid
    interface.window.after(0,interface.create_grid_main,grid.grid)
    
    # choose allowed_instructions 
    
    allowed_instructions = input("Instructions autorisée (a : avancer(tout droit), d : tourner à droite, g : tourner à gauche, r : répéter, s : condition, c : collecter des gemmes ) ex.(adgr -> tous; ad -> avancer et tourner à droite) : ")
    allowed_instructions = ",".join(allowed_instructions).split(',')
    current_level.allowed_instructions = allowed_instructions #update model

    interface.window.after(0,interface.create_instructions_allowed_main,allowed_instructions)
    
    # choose number of gems
    gems_count = int(input("Nombres de gemmes à placer (ex. 3) : "))
    #error manage missed
    for g in range(1,gems_count+1):
        position_gem = input(f"Position pour la gemme n°{g} (ex.1,2) : ")
        row_gem,col_gem = u.parsing(position_gem,',')
        #error manage missed
        grid.grid[row_gem][col_gem].type_cell = "gem" # update the model
        current_level.grid = grid.grid
        interface.window.after(0,interface.create_grid_main,grid.grid)

    # choose number of walls
    walls_count = int(input("Nombres de murs à place (ex. 2,3) : "))
    #error manage missed
    for w in range(1,walls_count+1):
        position_wall = input(f"Position pour la gemme n°{w} (ex.1,2) : ")
        row_wall,col_wall = u.parsing(position_wall,',')
        #error manage missed
        grid.grid[row_wall][col_wall].type_cell = "wall"
        current_level.grid = grid.grid
        interface.window.after(0,interface.create_grid_main,grid.grid)

    current_level.grid = grid.grid # update the model

    prog = Program(robot, level)

    def get_robot() -> object:
        return robot

    print("Test du niveau")
    
    # code test level 
    # ....... 

    # create the footer with 2 buttons -> 'complete' and 'step_by_step'
    interface.window.after(5,interface.create_start_program_footer)


def send_and_run(mode: str) -> None:
    program = current_interface.get_instructions()
    prog.set_instructions(program)
    if(mode == "step"):
        prog.run_step_by_step()
    else:
        prog.run_all()
    current_interface.create_grid_main(grid.grid)