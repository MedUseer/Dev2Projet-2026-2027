import emoji

instructions_type = {
    "forward": emoji.emojize(":footprints:"),
    "turn_left": emoji.emojize(":left_arrow:"),
    "turn_right": emoji.emojize(":right_arrow:"),
    "collect": emoji.emojize(":raised_hand:"),
    "repeat": emoji.emojize(":counterclockwise_arrows_button:"),
}

dico_direction = {
    "up": emoji.emojize(":up_arrow:", variant="text_type"),
    "down": emoji.emojize(":down_arrow:", variant="text_type"),
    "right": emoji.emojize(":right_arrow:", variant="text_type"),
    "left": emoji.emojize(":left_arrow:", variant="text_type"),
}

dico_type_cells = {
        "gem": "\033[32m▪\033[0m", # code ANSI
        "wall" : emoji.emojize(":rock:"),
        "robot" : emoji.emojize(":robot:"),
        "arrival":emoji.emojize(":round_pushpin:"),
        "":"_"
} 

# temp MVP classes for testing
class Cell:
    """
    Temporary class Cell, used only for local testing of F-03; replace when merging the code
    """    
    def __init__(self, type_cell : str = "") -> None:
        self.__type_cell = type_cell

    #properties
    @property
    def type_cell (self) -> str:
        return self.__type_cell
    @type_cell.setter
    def type_cell(self, value: str) -> None:
        self.__type_cell = value

class Grid:
    """
    Temporary class Grid, used only for local testing of F-03; replace when merging the code
    """
    def __init__(self,width:int = 5,height:int = 5 ) -> None:

        self.__height = height
        self.__width = width
        self.grid = []

    #properties
    @property
    def height(self) -> int:
        return self.__height

    @property
    def width(self) -> int:
        return self.__width

    #methods
    def init_grid(self) -> None:
        """Init the grid with cell"""
        for row in range(self.__height):
            self.grid.append([])
            for col in range(self.__width):
                cell = Cell()  
                cell.type_cell = "" 
                self.grid[row].append(cell)

class Level:
    """
    Temporary class Level, used only for local testing of F-03; replace when merging the code
    """
    def __init__(self) -> None:
        self.grid = [[]]
        self.start_position = (4, 0)
        self.arrival_position = (0, 0)

    #properties
    @property
    def grid(self) -> list[list]:
        return self.__grid
    @grid.setter
    def grid(self, value: list[list]) -> None:
        self.__grid = value

    @property
    def start_position(self) -> tuple:
        return self.__start_position
    @start_position.setter
    def start_position(self, value: tuple) -> None:
        self.__start_position = value

    @property
    def arrival_position(self) -> tuple:
        return self.__arrival_position
    @arrival_position.setter
    def arrival_position(self, value: tuple) -> None:
        self.__arrival_position = value



#   ===== Execution Classes =====
class Robot:  
    
    def __init__(self, current_position : tuple[int, int], direction : str = "up") -> None:
        if direction not in dico_direction :
            raise ValueError(f"Direction invalide : {direction}")
        self.__current_position = current_position
        self.__direction = direction
        self.__collected_gems = 0
    
    #properties
    @property
    def current_position(self) -> tuple[int, int]:
        return self.__current_position
    @current_position.setter
    def current_position(self, new_position: tuple[int, int]) -> None:
        self.__current_position = new_position
    
    @property
    def direction(self) -> str:
        return self.__direction
    @direction.setter
    def direction(self, new_direction: str) -> None:
        if new_direction not in dico_direction:
            raise ValueError(f"Direction invalide : {new_direction}")
        self.__direction = new_direction
    
    @property
    def collected_gems(self) -> int:
        return self.__collected_gems
    
    #methods
    def get_direction_symbol(self) -> str:
        return dico_direction[self.__direction]
    
    def get_next_position(self) -> tuple[int, int]:
        """
        Calculate the robot's next coordinates.
        
        PRE:
            - self.__current_position is a valid (row, col) tuple of integers.
            - self.__direction is a valid key in dico_direction ("up", "down", "left", "right").
        POST:
            - Returns the target (row, col) tuple one cell ahead in the current direction.
            - Does not modify self.__current_position (used for collision/bounds pre-checking).
        """
        row, col = self.__current_position  

        match self.__direction :
            case "up" :
                row -= 1
            case "down":
                row += 1
            case "left" :
                col -= 1
            case "right" :
                col += 1
            
        return (row, col)
    
    def move_forward(self) -> bool:
        """
        Move the robot one cell forward in its current direction. (EF-03.3)
        
        PRE:
            - The target position has already been validated (within grid bounds and not a wall).
        POST:
            - Updates self.__current_position to the coordinates returned by get_next_position().
            - Leaves self.__direction unchanged.
            - Returns True.
        """
        self.__current_position = self.get_next_position()
        return True

    def turn_left(self) -> bool:
        """
        Rotate the robot 90 degrees to the left. (EF-03.4)
        
        PRE:
            - self.__direction is initialized.
        POST:
            - Updates self.__direction counterclockwise (up -> left -> down -> right -> up).
            - Leaves self.__current_position unchanged.
            - Returns True if the direction is valid and updated, False otherwise.
        """
        match self.__direction:
            case "up":
                self.__direction = "left"
            case "left":
                self.__direction = "down"
            case "down":
                self.__direction = "right"
            case "right":
                self.__direction = "up"
            case _:
                return False
        return True

    def turn_right(self) -> bool:
        """
        Rotate the robot 90 degrees to the right. (EF-03.5)
        
        PRE:
            - self.__direction is initialized.
        POST:
            - Updates self.__direction clockwise (up -> right -> down -> left -> up).
            - Leaves self.__current_position unchanged.
            - Returns True if the direction is valid and updated, False otherwise.
        """
        match self.__direction:
            case "up":
                self.__direction = "right"
            case "right":
                self.__direction = "down"
            case "down":
                self.__direction = "left"
            case "left":
                self.__direction = "up"
            case _:
                return False
        return True

    def collect_gems(self, type_cells: str) -> bool:
        """
        Try to collect a gem based on the current cell's type (RM-07).

        PRE:
            - type_cells is a string representing the type of the robot's current cell.
        POST:
            - If type_cells == "gem", increments self.__collected_gems by 1 and returns True.
            - Otherwise, leaves self.__collected_gems unchanged and returns False.
            - Does not modify the grid cell itself.
        """
        if type_cells == "gem":
            self.__collected_gems += 1
            return True
        return False
    
    def reset_gems(self) -> None:
        self.__collected_gems = 0

class Program:
    
    def __init__(self, robot : Robot, level : Level, instructions: list = None):
        self.__robot = robot
        self.__level = level
        if instructions is not None:
            self.__instructions = instructions
        else :
            self.__instructions = []
        self.__failed_step = None
        self.__current_step = 0
        self.__error_message = ""
    
    #properties
    @property
    def robot(self) -> Robot:
        return self.__robot
    
    @property
    def level(self) -> Level:
        return self.__level
    
    @property
    def instructions(self) -> list:
        return self.__instructions
    @instructions.setter
    def instructions(self, new_instructions: list):
        self.__instructions = new_instructions
    
    @property
    def failed_step(self):
        return self.__failed_step
    
    @property
    def current_step(self) -> int:
        return self.__current_step
    @current_step.setter
    def current_step(self, step: int):
        self.__current_step = step
        
    @property
    def error_message(self) -> str:
        return self.__error_message   
    @error_message.setter
    def error_message(self, message: str):
        self.__error_message = message
    
    #methods
    def check_condition(self, condition: str) -> bool:
        """ """
        grid = self.__level.grid
        
        match condition:
            case "wall":
                next_row, next_col = self.__robot.get_next_position()
                is_out_of_the_bounds = next_row < 0 or next_row >= len(grid) or next_col < 0 or next_col >= len(grid[0])
                if is_out_of_the_bounds:
                    return False
                return grid[next_row][next_col].type_cell == "wall"
            
            case "gem":
                row, col = self.__robot.current_position
                return grid[row][col].type_cell == "gem"
            
            case _ :
                return False
    
    def do_action(self, action: str) -> bool : 
            """ """
            #if its a repeat or a if-else instruction (list)
            if isinstance(action, list):
                
                if len(action) < 2:
                    self.__error_message = f"Invalid block : {action}"
                    self.__failed_step = self.__current_step
                    return False
                
                # in case repeat
                if isinstance(action[0], int):
                    repeat_count = action[0]
                    sub_actions = action[1:]  
    
                    for _ in range(repeat_count):
                        for sub in sub_actions:
                            run_ok = self.do_action(sub)
                            if not run_ok:
                                return False
                    return True
                            
                #in case if-else
                if isinstance(action[0], str):
                    condition = action[0]
                    if_actions = action[1:]
                    
                    if self.check_condition(condition):
                        for sub in if_actions:
                            run_ok = self.do_action(sub)
                            if not run_ok:
                                return False
                    return True
                    
            #if its a normal instruction            
            match action :
                case "forward" :
                    next_row, next_col = self.__robot.get_next_position()
                    grid = self.__level.grid
                    
                    # check if its out of the bounds
                    if next_row < 0 or next_row >= len(grid) or next_col < 0 or next_col >= len(grid[0]):
                        self.__error_message = "Out of the bounds !"
                        self.__failed_step = self.__current_step
                        return False
                    
                    # check if it hits a wall
                    if grid[next_row][next_col].type_cell == "wall" :
                        self.__error_message = "Hit a wall !"
                        self.__failed_step = self.__current_step
                        return False
                    
                    # move forward if all check passed
                    self.__robot.move_forward()
                
                case "turn_left":
                    self.__robot.turn_left()
                    
                case "turn_right":
                    self.__robot.turn_right()
                    
                case "collect" :
                    row, col = self.__robot.current_position
                    cell = self.__level.grid[row][col]
                    if self.__robot.collect_gems(cell.type_cell):
                        cell.type_cell = "" #gem disapear after collect
                    
                case _:
                    self.__error_message = f"instructions failed : {action}"
                    self.__failed_step = self.__current_step
                    return False
    
            return True
    
    def run_step_by_step(self) -> bool:
        """
        Execute a single program instruction at the current step (current_step).

        PRE:
            - current_step must be a valid integer between 0 and len(self.instructions) - 1 (inclusive).
            - The robot and level are initialized.
        POST:
            - Executes the instruction pointed to by self.current_step (RM-03).
            - Increments self.current_step by 1 if instruction execution succeeds.
            - Updates failed_step and error_message if a collision (RM-06) or going out of bounds occurs.
            - Returns True if the step succeeds, False if blocked or on failure.
        """
        #check current step
        if self.__current_step >= len(self.__instructions) :
            return False
        
        instruction = self.__instructions[self.__current_step]
        
        run_ok = self.do_action(instruction)
        if not run_ok:
            return False
            
        self.current_step += 1
        return True
    
    def run_all(self) -> bool:
        """
        Execute all program instructions in order until completion or an error occurs.

        PRE:
            - self.instructions is a list of instructions (may be empty).
            - The associated robot and level (grid, walls, gems, goal) are properly initialized.
        POST:
            - Sequentially executes all instructions in the program (RM-03).
            - Updates the robot's state (current_position, direction) and execution state (current_step, failed_step, error_message).
            - Stops immediately if the robot hits a wall (RM-06) or goes out of bounds of the grid (RM-01).
            - Returns True if all instructions succeed.
            - Returns False if the instruction list is empty (CA-03.4) or if an error occurs.
            Exceptions:
                - Raises TypeError if robot or level is None.
        """
        if self.__robot is None or self.__level is None:
            raise TypeError("Robot and level not initialized.")
        if not self.__instructions:
            return False
        
        while self.__current_step < len(self.__instructions):
            # Execute the current step and check if it succeeded
            step_succeeded = self.run_step_by_step()
            if not step_succeeded :
                return False
        return True
    
    def reached(self) -> bool:
        """
        Check whether the robot has reached the level's goal position (arrival_position).

        PRE:
            - The level has a defined goal cell (arrival_position / RM-08).
            - The robot's current position (robot.current_position) is initialized.
        POST:
            - Compares the robot's current position with the level's goal cell (D-01.3).
            - Returns True if the coordinates match exactly, False otherwise.
            Excptions:
                - Raises TypeError if robot or robot.current_position is not defined (None).
                - Raises ValueError if level has no arrival_position configured (None).
        """
        if self.__robot is None or self.__robot.current_position is None:
            raise TypeError("The robot's position is undefined.")
        if self.__level is None or self.__level.arrival_position is None:
            raise ValueError("No arrival point!")
        
        return self.__robot.current_position == self.__level.arrival_position
    
    def reset(self, new_Level : Level) -> None:
        """
        Reset the level, robot position/state, and execution progress while keeping instructions.
        
        PRE:
            - new_Level is a re-loaded/initialized Level instance with a valid start_position.
        POST:
            - Replaces self.__level with new_Level.
            - Resets execution state: current_step = 0, failed_step = None, error_message = "".
            - If self.__robot is not None, resets its position to start_position, direction to "up", and collected_gems to 0.
            - Preserves self.__instructions unchanged so the player can edit and re-run the program.
        """
        self.__level = new_Level
        self.__current_step = 0
        self.__failed_step = None
        self.__error_message = ""
        
        if self.__robot is not None:
            self.__robot.current_position = self.__level.start_position
            self.__robot.direction = "up"
            self.__robot.reset_gems()

#demo
if __name__ == "__main__":

    grid = Grid(5, 5)
    grid.init_grid()
    grid.grid[3][0].type_cell = "gem"
    grid.grid[3][1].type_cell = "arrival"
    grid.grid[2][0].type_cell = "wall"

    level = Level()
    level.grid = grid.grid
    level.start_position = (4, 0)
    level.arrival_position = (3, 1)

    robot = Robot(current_position=level.start_position, direction="up")

    def robot_status(r: Robot) -> str:
        return f"{r.current_position} {r.get_direction_symbol()}"

    robot = Robot(current_position=(4, 0), direction="up")
    prog = Program(
        robot=robot,
        level=level,
        instructions=["turn_right", [2, "forward"], "turn_left", [2, "forward"]]
    )

    while prog.current_step < len(prog.instructions):
        ok = prog.run_step_by_step()
        print(f"step={prog.current_step} | ok={ok} | pos={robot_status(robot)}")
        if not ok:
            print("failed_step:", prog.failed_step, "| error:", prog.error_message)
            break

    print("\n=== Test: Nested (repeat + if) ===")
    robot1 = Robot(current_position=(4, 0), direction="up")
    # repeat twice: if (wall): turn right > forward; if(gem) then collect
    # round 1 : (4,0) no wall forward -> (3,0) -> theres gems -> collect
    # round 2: (3,0)forward is (2,0) its a wall -> turn right -> forward to (3,1), no gems here and arrive
    prog1 = Program(
        robot=robot1,
        level=level,
        instructions=[
            [2, ["wall", "turn_right"], "forward", ["gem", "collect"]]
        ]
    )

    ok = prog1.run_step_by_step()
    print(f"ok={ok} | pos={robot_status(robot1)} | gems={robot1.collected_gems} | reached={prog1.reached()}")
    # --> ok=True | pos=(3, 1) ➡︎ | gems=1 | reached=True