from model.Robot import Robot
from model.Level import Level
import model.Instruction as Instruction

class Program:
    
    def __init__(self, robot : Robot, level : Level):
        self.__robot = robot
        self.__level = level
        self.__instructions = []
        self.__failed_step = None
        self.__current_step = 0
        self.__error_message = ""
        self.__cell_under_robot = None
        self.__pending_actions = [] # Queue of expanded actions waiting to be executed step by step
    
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
                elif instr in Instruction.dico_instructions:
                    result.append(Instruction.dico_instructions[instr])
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
                elif instruction in Instruction.dico_instructions:
                    self.count += 1
        parse(game_instructions)
        return self.count



    def check_condition(self, condition: str) -> bool:
        """
        Check whether the cell in front of the robot matches the given condition if-else ("wall" or "gem").
        """
        grid = self.__level.grid
        next_row, next_col = self.__robot.get_next_position()
        is_out_of_the_bounds = next_row < 0 or next_row >= len(grid) or next_col < 0 or next_col >= len(grid[0])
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
            """ 
            Exécute une instruction atomique de base du robot sur la grille du niveau
            (avancer, tourner à gauche, tourner à droite ou ramasser une gemme).
            
            PRE:
                - Le robot et le niveau associés au programme sont initialisés.
                
            POST:
                - Si action vaut "forward" (EF-03.3, RM-04) : fait avancer le robot d'une case et retourne True.
                - Si le déplacement sort de la grille (RM-01, EF-04.2) ou heurte un mur (RM-06, EF-04.1) : le robot ne bouge pas, l'erreur et l'étape d'échec sont enregistrées, et retourne False.
                - Si action vaut "turn_left" (EF-03.4) ou "turn_right" (EF-03.5) : fait pivoter le robot de 90° sur place et retourne True.
                - Si action vaut "collect" (RM-07) : ramasse la gemme si la case en contient une, et retourne True.
                - Pour toute autre valeur de action : ne modifie rien sur le robot ni la grille, enregistre l'erreur et l'étape d'échec, et retourne False.
            """          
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
                        self.__cell_under_robot = None # gem disapear after collect
                    
                case _:
                    self.__error_message = f"instructions failed : {action}"
                    self.__failed_step = self.__current_step
                    return False
    
            return True
    
    def run_step_by_step(self) -> bool:
        """
        Exécute une seule action de base à partir de l'étape courante du programme (EF-03.2, RM-03).

        PRE :
            - Aucune.
            
        POST :
            - Si le robot est déjà sur la case d'arrivée (RM-08) : ne modifie rien et retourne False.
            - Si l'étape courante est négative ou hors de la liste d'instructions : ne modifie rien et retourne False.
            - Si l'instruction courante est un bloc (répétition ou condition si/sinon, RM-04), exécute une seule action de base à la fois.
            - Passe à l'étape suivante uniquement lorsque l'instruction ou le bloc courant est terminé (ou vide), puis retourne True.
            - Si le robot atteint l'arrivée (RM-08), arrête le bloc courant et retourne True.
            - En cas de bloc invalide, collision avec un mur (RM-06) ou sortie de grille (RM-01) : enregistre l'erreur et l'étape d'échec, ne passe pas à l'étape suivante et retourne False.

        Exceptions :
            - TypeError si l'étape courante n'est pas un entier (ou est un booléen).
            - TypeError si le robot ou le niveau vaut None.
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
            
            if len(block) == 0:
                self.__error_message = f"Invalid block : {block}"
                self.__failed_step = self.__current_step
                self.__pending_actions.clear()
                return False

            # if is a repeat block [count, action1, action2, ...]
            if isinstance(block[0], int) and not isinstance(block[0], bool):
                repeat_count = block[0]
                sub_actions = block[1:]

                new_queue = []
                for _ in range(repeat_count):
                    new_queue.extend(sub_actions)
                new_queue.extend(self.__pending_actions)
                self.__pending_actions = new_queue

            # if is a if-else block [condition, [if_actions], [else_actions]]
            elif isinstance(block[0], str):
                # re-check if is a valid block
                if len(block) < 2:
                    self.__error_message = f"Invalid block : {block}"
                    self.__failed_step = self.__current_step
                    self.__pending_actions.clear()
                    return False
                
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
            # clear queue when hit a woll or out of the bounds
            self.__pending_actions.clear()
            return False
        
        # clear queue and stop when step on arrival
        if self.reached():
            print("reached !")
            self.__pending_actions.clear()
            return True
        
        # 4. current_step +1 only after all actions in the current block have finished
        if not self.__pending_actions:
            self.__current_step += 1
            
        print(self.current_step)
        return True
    
    def run_all(self) -> bool:
        """
        Exécute toutes les instructions du programme dans l'ordre (EF-03.1, RM-03).

        PRE :
            - Aucune.

        POST :
            - Si la liste d'instructions est vide : ne modifie rien et retourne False.
            - Exécute les instructions les unes après les autres jusqu'à la fin.
            - S'arrête immédiatement et retourne False dès qu'une erreur survient (mur RM-06, sortie de grille RM-01, bloc ou action invalide) ; l'erreur et l'étape d'échec sont enregistrées (EF-04.3, EF-04.4).
            - S'arrête immédiatement et retourne True dès que le robot atteint la case d'arrivée (RM-08).
            - Retourne True si toutes les instructions se terminent sans erreur.

        Exceptions :
            - TypeError si le robot ou le niveau vaut None.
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
        """
        if self.__robot is None or self.__robot.current_position is None:
            raise TypeError("The robot's position is undefined.")
        if self.__level is None : 
            raise ValueError("No arrival point!")
        
        return self.__cell_under_robot == "arrival"
    
    def reset(self, new_Level : Level) -> None:
        """
        Reset the level, robot position/state, and execution progress while keeping instructions.
        """
        self.__level = new_Level
        self.__current_step = 0
        self.__failed_step = None
        self.__error_message = ""
        self.__cell_under_robot = None
        self.__pending_actions.clear()
        
        if self.__robot is not None:
            self.__robot.current_position = self.__level.start_position
            self.__robot.direction = "up"
            self.__robot.reset_gems()