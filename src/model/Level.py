from model import ErrorManage as e
class Level:
    """Represent a level"""

    def __init__(self, title : str = "", grid : list[list] = [[]], start_position : tuple = (),
    arrival_position : tuple = (),
    allowed_instructions : list = [], max_instructions : int = 1, 
    reference_solution_instructions_count : int = 1) -> None:
    

        if max_instructions <=0 or reference_solution_instructions_count <=0:
            raise e.NegativeValueError()
        
        self.__title = title
        self.__grid = grid
        self.__start_position = start_position
        self.__arrival_position = arrival_position
        self.__allowed_instructions = allowed_instructions
        self.__max_instructions = max_instructions
        self.__reference_solution_instructions_count = reference_solution_instructions_count
        
    @property
    def title(self) -> str:
        return self.__title
    @title.setter
    def title(self, value) -> None:
        self.__title = value

    @property
    def grid(self) -> list[list]:
        return self.__grid
    @grid.setter
    def grid(self, value : list[list]) -> None:
        self.__grid = value
    @property
    def start_position(self) -> tuple:
        return self.__start_position
    @start_position.setter
    def start_position(self, value : tuple) -> None:
        self.__start_position = value

    @property
    def arrival_position(self) -> tuple:
        return self.__arrival_position
    @arrival_position.setter
    def arrival_position(self, value : tuple) -> None:
        self.__arrival_position = value

    @property
    def allowed_instructions(self) -> list[list]:
        return self.__allowed_instructions
    @allowed_instructions.setter
    def allowed_instructions(self,value : list) -> None:
        self.__allowed_instructions = value
    
    @property
    def max_instructions(self) -> int:
        return self.__max_instructions
    @max_instructions.setter
    def max_instructions(self, value : int) -> None:
        if value <=0:
            raise e.NegativeValueError()
        self.__max_instructions = value

    @property
    def reference_solution_instructions_count(self) -> int:
        return self.__reference_solution_instructions_count
    @reference_solution_instructions_count.setter
    def reference_solution_instructions_count(self, value : int) -> None:
        if value <=0:
            raise e.NegativeValueError()
        self.__reference_solution_instructions_count = value

    
    def __repr__(self) -> str:
        return "\nstate of object Level\n"+f"\n title : {self.__title}"+f"\ngrid : {self.__grid}"+f"\nallowed_instructions : {self.__allowed_instructions}"+f"\nmax_instructions : {self.__max_instructions}"+f"\nreference_solution_instructions_count: {self.__reference_solution_instructions_count}"