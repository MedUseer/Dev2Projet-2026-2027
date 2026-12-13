from model.Level import Level
from model.Grid import Grid
from model.ErrorManage import *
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
    

    
    #create of grid

    #create the title 
    title = str(input("Titre du niveau : "))
    
    #error manage missed

    current_level.title = title # update the model
    interface.window.after(0,interface.create_header,title,True,record_level) # update view

    while True:
        try:
            dimension = input("Dimensions pour la grille (ex. 5x5) : ").lower()
            height,width = u.parsing(dimension,"x")
            grid = Grid(int(height),int(width)) # update the model
            grid.init_grid()
            current_level.grid = grid.grid
            break
        except ValueError:
            print("Veuillez entrer des nombres entier (ex. 5,7).")
        except WidthGridDimensionsError:
            print("Attention, le nombre de ligne doit être au minimum de 5 et au maximum de 10.")
        except HeightGridDimensionsError:
            print("Attention, le nombre de colonne doit être au minimum de 5 et au maximum de 10.")

    
    # set start_position and arrival_position in grid
    while True:
        try:
            start_position = input("Position de départ du robot (ex. 2,2) : ")
            row_robot,col_robot = u.parsing(start_position,",")

            grid.set_element_grid(int(row_robot),int(col_robot),"robot") #update the model -> Grid class
            interface.window.after(0,interface.create_grid_main,grid.grid)
            current_level.grid=grid.grid
            robot = Robot((row_robot,col_robot),"up")
            break
        except ValueError:
            print("Veuillez entrer des nombres entiers (ex. 2,4).")
        except RowPositionError:
            print(f"Attention, le n° de ligne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid)-1} ? ") 
        except ColPositionError:
            print(f"Attention, le n° de colonne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid[0])-1} ? ")
        except NotAllowedPosition:
            print("Attention la case est déjà occupée, veuillez choisir un autre emplacement.")
        except NegativeValueError:
            print("Attention, veuillez entrer un nombre entier supérieur ou égal à 0")

    while True:
        try:
            arrival_position = input("Position d'arriver du robot (ex. 0,0) : ")
            row_robot_arrival,col_robot_arrival = u.parsing(arrival_position,",")
            grid.set_element_grid(int(row_robot_arrival),int(col_robot_arrival),"arrival")
            current_level.grid = grid.grid
            interface.window.after(0,interface.create_grid_main,grid.grid,True)
            break
        except ValueError:
            print("Veuillez entrer des nombres entiers (ex. 2,4).")
        except NotAllowedPosition:
            print("Attention la case est déjà occupée, veuillez choisir un autre emplacement.")
        except RowPositionError:
            print(f"Attention, le n° de ligne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid)-1} ? ") 
        except ColPositionError:
            print(f"Attention, le n° de colonne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid[0])-1} ? ") 
        except NegativeValueError:
            print("Attention, veuillez entrer un nombre entier supérieur ou égal à 0")
    
    # choose allowed_instructions 
    
    allowed_instructions = input("Instructions autorisée (a : avancer(tout droit), d : tourner à droite, g : tourner à gauche, r : répéter, s : condition, c : collecter des gemmes ) ex.(adgr -> tous; ad -> avancer et tourner à droite) : ")
    allowed_instructions = ",".join(allowed_instructions).split(',')
    current_level.allowed_instructions = allowed_instructions #update model

    interface.window.after(0,interface.create_instructions_allowed_main,allowed_instructions)
    while True:
        try:
            max_instructions = int(input("Nombres d'instruction au maximum : "))
            current_level.max_instructions = max_instructions # update model
            break
        except NegativeValueError:
            print("Attention, veuillez entrer un nombre entier supérieur à 0")
        except ValueError:
            print("Attention, veuillez entrer un nombre entier pas une chaîne !")

    # choose number of gems
   
    try:    
        gems_count = int(input("Nombres de gemmes à placer (ex. 3) : "))
    
        cell_available_count = grid.get_count_cell_available('empty')

        if gems_count > cell_available_count:
            raise NotAvailableCell()

        for g in range(1,gems_count+1):
            while True:
                try:
                    position_gem = input(f"Position pour la gemme n°{g} (ex.1,2) : ")
                    row_gem,col_gem = u.parsing(position_gem,',')

                    grid.set_element_grid(int(row_gem),int(col_gem),"gem") # update the model
                    current_level.grid = grid.grid
                    interface.window.after(0,interface.create_grid_main,grid.grid)
                    break
                except NotAllowedPosition:
                    print("Attention la case est déjà occupée, veuillez choisir un autre emplacement.")
                except RowPositionError:
                    print(f"Attention, le n° de ligne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid)-1} ? ") 
                except ColPositionError:
                    print(f"Attention, le n° de colonne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid[0])-1} ? ")
                except NegativeValueError:
                    print("Attention, veuillez entrer un nombre entier supérieur ou égal à 0")

    except ValueError:
        print("Veuillez entrer des nombres entiers (ex. 2,4).")
    except NotAvailableCell:
        print(f"Attention, veuillez entrer un nombre de gemme inférieur ou égal au nombre de case disponible ici {cell_available_count} case sont disponible.")
    # choose number of walls
    
    try:    
        walls_count = int(input("Nombres de murs à place (ex. 2): "))
    
        cell_available_count = grid.get_count_cell_available('empty')

        if walls_count > cell_available_count:
            raise NotAvailableCell()

        for w in range(1,walls_count+1):
            while True:
                try:
                    position_wall = input(f"Position pour le mur n°{w} (ex.1,2) : ")
                    row_wall,col_wall = u.parsing(position_wall,',')

                    grid.set_element_grid(int(row_wall),int(col_wall),"wall") # update the model
                    current_level.grid = grid.grid
                    interface.window.after(0,interface.create_grid_main,grid.grid)
                    break

                except NotAllowedPosition:
                    print("Attention la case est déjà occupée, veuillez choisir un autre emplacement.")
                except RowPositionError:
                    print(f"Attention, le n° de ligne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid)-1} ? ") 
                except ColPositionError:
                    print(f"Attention, le n° de colonne est en dehors, voulez-vous peut être mettre cet valeur {len(current_level.grid[0])-1} ? ")
                except NegativeValueError:
                    print("Attention, veuillez entrer un nombre entier supérieur ou égal à 0")
    except ValueError:
        print("Veuillez entrer des nombres entiers (ex. 2,4).")
    except NotAvailableCell:
        print(f"Attention, veuillez entrer un nombre de mur inférieur ou égal au nombre de case disponible ici {cell_available_count} case sont disponible.")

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
    print(program)
    if(mode == "step"):
        prog.run_step_by_step()
    else:
        prog.run_all()
    current_interface.create_grid_main(grid.grid)