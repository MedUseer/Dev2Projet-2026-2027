from model.Level import Level
from model.Grid import Grid
from model.ErrorManage import *
from view.GameInterface import GameInterface
from model.Program import Program
from model.Robot import Robot
from model.Instruction import Instruction
from presenter.player_presenter import build_level   # reset level
import model.ErrorManage as e
import utils as u
import json
import time
robot = None
initial_grid = None      
finished = False         
reference_count = None   

def record_level() -> None:
    if initial_grid is None:
        print("Le niveau n'est pas encore terminé, impossible de l'enregistrer.")
        return
    if reference_count is None:
        print("Réussis ton niveau au moins une fois avant de l'enregistrer (ça définit les étoiles).")
        return

    print("\nenregistrement en cours ...")
    time.sleep(5)
    with open('data/level_record.json','r') as jsonFile: # reading in json file
        data_level = json.loads(jsonFile.read())

    if any(level['title'] == current_level.title for level in data_level):
        print("Un niveau avec ce titre existe déjà, impossible d'enregistrer.")
        return

    live_grid = current_level.grid
    current_level.grid = [row[:] for row in initial_grid]   
    try:
        #formatage name mangling -> name normal
        data_level.append(u.construct_dico(current_level.__dict__))
    finally:
        current_level.grid = live_grid                       

    with open('data/level_record.json','w') as jsonFile: # wirting in json file
        jsonFile.write(json.dumps(data_level,indent=4))
    print("enregistrement réussi !!!")

def create_level(interface : GameInterface,level : Level) -> None:

    """ """
    
    global current_level, current_interface, robot, grid, prog, initial_grid, finished, reference_count
    current_level = level
    current_interface = interface
    reference_count = None
    
    #create of grid

    #create the title 
    title = str(input("Titre du niveau : "))
    
    #error manage missed

    current_level.title = title # update the model
    interface.window.after(0,interface.create_header,title,True,record_level,None) # update view

    while True:
        try:
            dimension = input("Dimensions pour la grille (ex. 5x5) : ").lower()
            if dimension.count('x') == 1:
                height,width = u.parsing(dimension,"x")
                grid = Grid(int(height),int(width)) # update the model
                grid.reset_grid()
                current_level.grid = grid.grid
                break
            else:
                raise e.ParserError()
        except ValueError:
            print("Veuillez entrer des nombres valides ex. 5x5")
        except ParserError:
            print("Veuillez entrer les nombres entre 'x' ex. 4x4 ")
        except TypeError:
            print("Veuillez entrer des nombres entier (ex. 5,7).")
        except WidthGridDimensionsError:
            print("Attention, le nombre de ligne doit être au minimum de 5 et au maximum de 10.")
        except HeightGridDimensionsError:
            print("Attention, le nombre de colonne doit être au minimum de 5 et au maximum de 10.")

    
    # set start_position and arrival_position in grid
    while True:
        try:
            
            start_position = input("Position de départ du robot (ex. 2,2) : ")
            if start_position.count(',') == 1:

                row_robot,col_robot = u.parsing(start_position,",")

                grid.put_element_at_element_position(int(row_robot),int(col_robot),"up") #update the model -> Grid class
                interface.window.after(0,interface.create_grid_main,grid.grid)
                current_level.grid=grid.grid
                robot = Robot((row_robot,col_robot),"up")
                break
            else:
                raise e.ParserError()
            
        except ParserError:
            print("Veuillez entrer les nombres entre ',' ex. 4,4 ")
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
            if arrival_position.count(',') == 1:
                row_robot_arrival,col_robot_arrival = u.parsing(arrival_position,",")
                grid.put_element_at_element_position(int(row_robot_arrival),int(col_robot_arrival),"arrival")
                current_level.grid = grid.grid
                interface.window.after(0,interface.create_grid_main,grid.grid,True)
                break
            else:
                raise ParserError()
        except ParserError:
            print("Veuillez entrer les nombres entre ',' ex. 4,4 ")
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
    while True:
        try:
            
            allowed_instructions = input("Instructions autorisée (a : avancer(tout droit), d : tourner à droite, g : tourner à gauche, r : répéter, s : condition, c : collecter des gemmes ) ex.(adgr -> tous; ad -> avancer et tourner à droite) : ")
            allowed_instructions = ",".join(allowed_instructions).split(',')
            instructions = Instruction()
            
            for instruction in allowed_instructions:
                instructions.add_instructions(instruction)
            allowed_instructions = instructions.allowed_instructions
            current_level.allowed_instructions = allowed_instructions #update model

            interface.window.after(0,interface.create_instructions_allowed_main,allowed_instructions)
            break
        except NotAllowedDomainError:
            print("Veuillez entrer une instructions valide (a,d,g,r,c,s) : \n")

    while True:
        try:
            max_instructions = int(input("Nombres d'instruction au maximum : "))
            current_level.max_instructions = max_instructions # update model
            interface.window.after(0,interface.create_header,current_level.title,True,record_level,max_instructions) # update view
            break
        except NegativeValueError:
            print("Attention, veuillez entrer un nombre entier supérieur à 0")
        except ValueError:
            print("Attention, veuillez entrer un nombre entier pas une chaîne !")

    # choose number of gems
   
    try:    
        gems_count = int(input("Nombres de gemmes à placer (ex. 3) : "))
    
        cell_available_count = grid.get_count_cell_available(None)

        if gems_count > cell_available_count:
            raise NotAvailableCell()

        for g in range(1,gems_count+1):
            while True:
                try:
                    position_gem = input(f"Position pour la gemme n°{g} (ex.1,2) : ")
                    if position_gem.count(',') == 1:
                        row_gem,col_gem = u.parsing(position_gem,',')
                        grid.put_element_at_element_position(int(row_gem),int(col_gem),"gem") # update the model
                        current_level.grid = grid.grid
                        interface.window.after(0,interface.create_grid_main,grid.grid)
                        break
                    else:
                        raise e.ParserError()
                except ParserError:
                    print("Veuillez entrer les nombres entre ',' ex. 4,4 ")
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
        walls_count = int(input("Nombres de murs à place (ex. 3) : "))
    
        cell_available_count = grid.get_count_cell_available(None)

        if walls_count > cell_available_count:
            raise NotAvailableCell()

        for w in range(1,walls_count+1):
            while True:
                try:
                    position_wall = input(f"Position pour le mur n°{w} (ex.1,2) : ")
                    if position_wall.count(',') == 1:

                        row_wall,col_wall = u.parsing(position_wall,',')
                        grid._put_element_at_element_position(int(row_wall),int(col_wall),"wall") # update the model
                        current_level.grid = grid.grid
                        interface.window.after(0,interface.create_grid_main,grid.grid)
                        break
                    else:
                        raise e.ParserError()
                except ParserError:
                    print("Veuillez entrer les nombres entre ',' ex. 4,4 ")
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

    initial_grid = [[cell.type_cell for cell in row] for row in grid.grid]
    finished = False

    prog = Program(robot, level)

    def get_robot() -> object:
        return robot

    print("Test du niveau")
    
    # code test level 
    # ....... 

    # create the footer with 2 buttons -> 'complete' and 'step_by_step'
    interface.window.after(5,interface.create_start_program_footer)


def restart_level() -> None:
    """Put the level back to its initial state (to test it again)."""
    global grid, finished
    level_data = {
        'title': current_level.title,
        'grid': initial_grid,
        'allowed_instructions': current_level.allowed_instructions,
        'max_instructions': current_level.max_instructions,
        'reference_solution_instructions_count': 1,
    }
    new_level, grid = build_level(level_data)
    prog.reset(new_level)
    finished = False
    current_interface.create_grid_main(grid.grid)


def send_and_run(mode: str) -> None:
    global finished, reference_count
    if finished:                       
        restart_level()

    program = current_interface.get_instructions()
    if not program:
        return

    nb_instructions = prog.count_instructions(program)
    current_interface.window.after(0,current_interface.create_header,current_level.title,False,record_level,current_level.max_instructions,nb_instructions) # update view

    if nb_instructions > current_level.max_instructions:
        current_interface.show_too_many_instructions(current_level.max_instructions)
        return

    prog.set_instructions(program)
    print(program)

    if mode == "step":
        current_interface.highlight(prog.current_step)
        prog.run_step_by_step()
    else:
        current_interface.highlight(-1)
        prog.run_all()

    current_interface.create_grid_main(grid.grid)
    current_interface.window.update()  

    if prog.reached():
        finished = True
        # the shortest successful test becomes the reference of the level (3 stars)
        if reference_count is None or nb_instructions < reference_count:
            reference_count = nb_instructions
            current_level.reference_solution_instructions_count = reference_count
        current_interface.show_level_complete()
    elif prog.failed_step is not None:
        finished = True
        step_number = prog.failed_step + 1
        if prog.error_message == "Hit a wall !":
            current_interface.show_wall_hit(step_number)
        elif prog.error_message == "Out of the bounds !":
            current_interface.show_out_of_bounds(step_number)
    elif prog.current_step >= len(prog.instructions):   
        finished = True
        current_interface.show_not_arrived()