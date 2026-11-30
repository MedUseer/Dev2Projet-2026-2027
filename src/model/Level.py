class Level:
    """Represent a level"""

    def __init__(self) -> None:
    
        self.__title = ""
        self.__grid = [[]]
        self.__allowed_instructions = []
        self.__max_instructions = 10
        self.__reference_solution_instructions_count = 5
        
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
        self.__max_instructions = value

    @property
    def reference_solution_instructions_count(self) -> int:
        return self.__reference_solution_instructions_count
    @reference_solution_instructions_count.setter
    def reference_solution_instructions_count(self, value : int) -> None:
        self.__reference_solution_instructions_count = value

    
    def __repr__(self) -> str:
        return "\nstate of object Level\n"+f"\n title : {self.__title}"+f"\ngrid : {self.__grid}"+f"\nallowed_instructions : {self.__allowed_instructions}"+f"\nmax_instructions : {self.__max_instructions}"+f"\nreference_solution_instructions_count: {self.__reference_solution_instructions_count}"