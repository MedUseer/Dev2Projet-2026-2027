from model.Robot import Robot
from model.Level import Level

class Program:
    
    def __init__(self, robot : Robot, level : Level):
        self.__robot = robot
        self.__level = level
        self.__instructions = []
        self.__failed_step = None
        self.__current_step = 0
        self.__error_message = ""
        self.__under_cell = "empty"
    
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
        
        match condition:
            case "wall":
                next_row, next_col = self.__robot.get_next_position()
                is_out_of_the_bounds = next_row < 0 or next_row >= len(grid) or next_col < 0 or next_col >= len(grid[0])
                if is_out_of_the_bounds:
                    return False
                return grid[next_row][next_col].type_cell == "wall"
            
            case "gem":
                #when robot step on gems, store the cell type in "under_cell"
                return self.__under_cell == "gem"
            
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
                            if self.__under_cell == "arrival":  # stop repeat when step on arrival
                                return True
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
                            if self.__under_cell == "arrival":  # stop when step on arrival
                                return True
                    return True
                    
            #if its a normal instruction            
            match action :
                case "forward" :
                    old_row, old_col = self.__robot.current_position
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
                    
                    # move forward the robot if all check passed
                    grid[old_row][old_col].type_cell = self.__under_cell    # Restore the cell when the robot is leaving (ex. uncollected "gem")
                    self.__under_cell = grid[next_row][next_col].type_cell  # Save the original type of the destination cell before overwriting it
                    
                    grid[next_row][next_col].type_cell = "robot"
                    self.__robot.move_forward()
                
                case "turn_left":
                    self.__robot.turn_left()
                    
                case "turn_right":
                    self.__robot.turn_right()
                    
                case "collect" :
                    if self.__robot.collect_gems(self.__under_cell):
                        self.__under_cell = "empty" #gem disapear after collect
                    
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
        #check if arrival
        if self.__under_cell == "arrival":
            return False
        #check current step
        if self.__current_step >= len(self.__instructions):
            return False
        instruction = self.__instructions[self.__current_step]
        
        run_ok = self.do_action(instruction)
        if not run_ok:
            return False
            
        self.__current_step += 1
        print(self.__current_step)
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
            if self.__under_cell == "arrival":  # stop when step on arrival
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
        self.__under_cell = "empty"
        
        if self.__robot is not None:
            self.__robot.current_position = self.__level.start_position
            self.__robot.direction = "up"
            self.__robot.reset_gems()

class Instructions:
    dico_instructions = {
        "a": "forward",
        "d": "turn_right", 
        "g": "turn_left",
        "c": "collect",
        "r": "repeat",
        "s": "condition"
    }