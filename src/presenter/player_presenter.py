from view.GameInterface import GameInterface
from model.Grid import Grid
from model.Level import Level
from model.Robot import Robot
from model.Program import Program
from model.LevelResult import LevelResult
from model.result_storage import save_result

ROBOT_CELLS = ("up", "down", "left", "right")


def build_level(level_data: dict):
    """Rebuild a fresh (Level, Grid) from the dict stored in level_record.json."""
    rows = len(level_data['grid'])
    cols = len(level_data['grid'][0])

    grid = Grid(rows, cols)
    grid.reset_grid()
    start_position = None
    arrival_position = None
    for row in range(rows):
        for col in range(cols):
            type_cell = level_data['grid'][row][col]
            if type_cell in ROBOT_CELLS:      # the cell where the robot starts
                start_position = (row, col)
                type_cell = "up"
            elif type_cell == "arrival":      # the cell of the arrival
                arrival_position = (row, col)
            if type_cell != None:
                grid.put_element_at_element_position(row, col, type_cell)

    level = Level()                            
    level.title = level_data['title']
    level.grid = grid.grid
    level.allowed_instructions = level_data['allowed_instructions']
    level.max_instructions = level_data['max_instructions']
    level.reference_solution_instructions_count = level_data.get('reference_solution_instructions_count', 1)
    level.start_position = start_position      
    level.arrival_position = arrival_position
    return level, grid
    
def start_game(level_data: dict, pseudo: str) -> None:
    print("level selected : ", level_data)

    interface = GameInterface()
    level, grid = build_level(level_data)
    robot = Robot(level.start_position, "up")
    prog = Program(robot, level)
    finished = False        # True when the current attempt is over (arrival or failure)

    def send_and_run(mode: str) -> None:
        nonlocal level, grid, finished

        if finished:            # previous attempt is over -> fresh level, same instructions
            level, grid = build_level(level_data)
            prog.reset(level)
            interface.create_grid_main(grid.grid)
            finished = False

        program = interface.get_instructions()
        if not program:
            return

        nb_instructions = prog.count_instructions(program)
        interface.window.after(0,interface.create_header,level.title,False,None,level.max_instructions,nb_instructions) # update view

        if nb_instructions > level.max_instructions:     # too many instructions: not run
            interface.show_too_many_instructions(level.max_instructions)
            return

        prog.set_instructions(program)
        print(program)
        if mode == "step":
            interface.highlight(prog.current_step)
            prog.run_step_by_step()
        else:
            interface.highlight(-1)     # remove the red color
            prog.run_all()
        interface.create_grid_main(grid.grid)
        interface.window.update()          # draw the grid before the message

        if prog.reached():
            finished = True
            result = LevelResult(level_data['title'], True, nb_instructions)
            stars = result.calculate_stars(level)        # 3, 2 or 1 star
            save_result(pseudo, result)
            interface.show_level_complete(stars)
        elif prog.failed_step is not None:
            finished = True 
            step_number = prog.failed_step + 1 
            if prog.error_message == "Hit a wall !":
                interface.show_wall_hit(step_number)
            elif prog.error_message == "Out of the bounds !":
                interface.show_out_of_bounds(step_number)
        elif prog.current_step >= len(prog.instructions):   # program finished without arrival
            finished = True
            interface.show_not_arrived()

    interface.run_callback = send_and_run      # the buttons of the footer will call it
    interface.create_header(level_data['title'], False,None,level.max_instructions,0)
    interface.create_grid_main(grid.grid)
    interface.create_instructions_allowed_main(level_data['allowed_instructions'])
    interface.create_start_program_footer()