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
    grid.init_grid()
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
            if type_cell != "empty":
                grid.set_element_grid(row, col, type_cell)

    level = Level()                            # à adapter à ton constructeur
    level.title = level_data['title']
    level.grid = grid.grid
    level.allowed_instructions = level_data['allowed_instructions']
    level.max_instructions = level_data['max_instructions']
    level.reference_solution_instructions_count = level_data.get('reference_solution_instructions_count', 1)
    level.start_position = start_position      # utilisé par Program.reset()
    level.arrival_position = arrival_position
    return level, grid
    
def start_game(level : dict):
    print("level selected : ",level)
    # init game

    interface = GameInterface()
    interface.window
    interface.create_header(level['title'],False) # init header
    interface.create_grid_main(level['grid'],False)  # init grid
    interface.create_instructions_allowed_main(level['allowed_instructions']) # init instruction allowed
    interface.create_start_program_footer() # init footer
    interface.window.mainloop()
    