from model.Robot import Robot
from model.Level import Level
import model.Instructions as Instructions

class Program:
    
    def __init__(self, robot : Robot, level : Level):
        self.__robot = robot
        self.__level = level
        self.__instructions = []
        self.__failed_step = None
        self.__current_step = 0
        self.__error_message = ""
        self.__cell_under_robot = "empty"
        self.__pending_actions = [] # Queue of expanded actions waiting to be executed step by step
        
        # init for reset
        self.__start_position = robot.current_position if robot is not None else None
        self.__start_direction = robot.direction if robot is not None else "up"
        self.__initial_grid = []    # snapshot of grid
        if level is not None and level.grid:
            for row in level.grid:
                new_row = []

                for cell in row:
                    new_row.append(cell.type_cell)

                self.__initial_grid.append(new_row)
    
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

    def set_instructions(self, game_instructions: list):
        self.instructions.clear()
        if len(game_instructions) == 0:
            return False

        condition_map = {
            "gemme": "gem",
            "mur": "wall",
            "gem": "gem",
            "wall": "wall",
        }
        
        def parse(instructions):
            result = []
            for instr in instructions:
                if isinstance(instr, list):
                    # process the list in a list
                    result.append(parse(instr))
                elif isinstance(instr, int):
                    result.append(instr)
                elif instr in Instructions.dico_instructions:
                    result.append(Instructions.dico_instructions[instr])
                elif instr in condition_map:
                    result.append(condition_map[instr])
            return result

        self.instructions = parse(game_instructions)
        return True

    def count_instructions(self, game_instructions: list):
        self.count = 0
        def parse(list_instructions):
            for instruction in list_instructions:
                if isinstance(instruction, list):
                    self.count += 1
                    parse(instruction)
                elif instruction in Instructions.dico_instructions:
                    self.count += 1
        parse(game_instructions)
        return self.count



    def check_condition(self, condition: str) -> bool:
        """ """
        grid = self.__level.grid
        next_row, next_col = self.__robot.get_next_position()
        is_out_of_the_bounds = (
            next_row < 0
            or next_row >= len(grid)
            or next_col < 0
            or next_col >= len(grid[0])
        )
        if is_out_of_the_bounds:
            return False

        match condition:
            case "wall":
                return grid[next_row][next_col].type_cell == "wall"

            case "gem":
                return grid[next_row][next_col].type_cell == "gem"

            case _:
                return False
    
    def do_action(self, action: str) -> bool : 
            """ """          
            match action :
                case "forward" :
                    old_row, old_col = self.__robot.current_position
                    next_row, next_col = self.__robot.get_next_position()
                    grid = self.__level.grid
                    
                    # check if its out of the bounds
                    out_of_the_bouds = next_row < 0 or next_row >= len(grid) or next_col < 0 or next_col >= len(grid[0])
                    if out_of_the_bouds:
                        self.__error_message = "Out of the bounds !"
                        self.__failed_step = self.__current_step
                        print(self.__error_message)     # message out_of_the_bouds here
                        return False
                    
                    # check if it hits a wall
                    hit_a_wall = grid[next_row][next_col].type_cell == "wall"
                    if hit_a_wall :
                        self.__error_message = "Hit a wall !"
                        self.__failed_step = self.__current_step
                        print(self.__error_message)     # message hit_a_wall here
                        return False
                    
                    # move forward the robot if all check passed
                    grid[old_row][old_col].type_cell = self.__cell_under_robot    # Restore the cell when the robot is leaving (ex. uncollected "gem")
                    self.__cell_under_robot = grid[next_row][next_col].type_cell  # Save the original type of the destination cell before overwriting it
                    print(self.__robot.direction)
                    grid[next_row][next_col].type_cell = self.__robot.direction
                    self.__robot.move_forward()
                
                case "turn_left":
                    self.__robot.turn_left()
                    row, col = self.__robot.current_position
                    self.__level.grid[row][col].type_cell = self.__robot.direction
                    print(self.__robot.direction)
                    
                case "turn_right":
                    self.__robot.turn_right()
                    row, col = self.__robot.current_position
                    self.__level.grid[row][col].type_cell = self.__robot.direction
                    print(self.__robot.direction)
                    
                case "collect" :
                    if self.__robot.collect_gems(self.__cell_under_robot):
                        self.__cell_under_robot = "empty" # gem disapear after collect
                    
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
        if not isinstance(self.__current_step, int) or isinstance(self.__current_step, bool):
            raise TypeError("current_step must be an integer.")
        if self.__robot is None or self.__level is None:
            raise TypeError("Robot and level not initialized.")
        
        # check if robot already on arrival
        if self.reached():
            print("robot already on arrival")
            return False
        
        # check current step bounds
        if self.__current_step < 0 or (self.__current_step >= len(self.__instructions)):
            return False
        
        # 1. load the instructioon at current_step if the pending queue is empty
        if not self.__pending_actions:
            self.__pending_actions.append(self.__instructions[self.__current_step])
        
        # 2. unpack repeat or if-else blocks at the front of the queue until a basic action is reached
        while self.__pending_actions and isinstance(self.__pending_actions[0], list):
            block = self.__pending_actions.pop(0)
            
            if len(block) < 2:
                self.__error_message = f"Invalid block : {block}"
                self.__failed_step = self.__current_step
                self.__pending_actions.clear()
                return False

            # if is a repeat block [count, action1, action2, ...]
            if isinstance(block[0], int):
                repeat_count = block[0]
                sub_actions = block[1:]

                new_queue = []
                for _ in range(repeat_count):
                    new_queue.extend(sub_actions)
                new_queue.extend(self.__pending_actions)
                self.__pending_actions = new_queue

            # if is a if-else block [condition, [if_actions], [else_actions]]
            elif isinstance(block[0], str):
                condition = block[0]
                # check if it has if_actions and else_actions
                if len(block) == 3 and isinstance(block[1], list) and isinstance(block[2], list):
                    if_actions = block[1]
                    else_actions = block[2]
                else:
                    if_actions = block[1:]
                    else_actions = []

                new_queue = []
                if self.check_condition(condition):
                    new_queue.extend(if_actions)
                else:
                    new_queue.extend(else_actions)
                new_queue.extend(self.__pending_actions)
                self.__pending_actions = new_queue

            else:
                self.__error_message = f"Invalid block : {block}"
                self.__failed_step = self.__current_step
                self.__pending_actions.clear()
                return False
        
        # complete the current step if the selected __pending_actions is empty
        if not self.__pending_actions:
            self.__current_step += 1
            print(self.current_step)
            return True
        
        # 3. pop and execute only 1 basic action from the front of the queue
        action = self.__pending_actions.pop(0)
        run_ok = self.do_action(action)
        if not run_ok:
            # reset robot position, grid and current_step after error is printed
            self.reset()
            return False
        
        # clear queue and stop when step on arrival
        if self.reached():
            print("reached !")
            self.reset()
            return True
        
        # 4. current_step +1 only after all actions in the current block have finished
        if not self.__pending_actions:
            self.__current_step += 1
            
        print(self.current_step)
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
            if self.reached():  # stop when step on arrival
                print("reached !")
                return True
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
                - Raises ValueError if level is not initialized (None).
        """
        if self.__robot is None or self.__robot.current_position is None:
            raise TypeError("The robot's position is undefined.")
        if self.__level is None : 
            raise ValueError("No arrival point!")
        
        return self.__cell_under_robot == "arrival"
    
    def reset(self) -> None:
        """
        Reset the level grid, robot state, and execution progress while keeping instructions.
        
        PRE:
            -
        POST:
            - 
        """
        # reset grid
        if self.__level is not None and self.__initial_grid:
            for r in range(len(self.__initial_grid)):
                for c in range(len(self.__initial_grid[r])):
                    self.__level.grid[r][c].type_cell = self.__initial_grid[r][c]
                  
        self.__current_step = 0
        self.__failed_step = None
        self.__error_message = ""
        self.__cell_under_robot = "empty"
        self.__pending_actions.clear()
        
        # reset robot status (position, direction and collected_gems)
        if self.__robot is not None:
            if self.__start_position is not None:
                self.__robot.current_position = self.__start_position
            self.__robot.direction = "up"
            self.__robot.reset_gems()