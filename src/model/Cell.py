TYPE_FOR_CELL = ["empty","gem","wall","robot","arrival"] # constant variable

class Cell:
    """Represent one cell of the grid."""
    
    def __init__(self,type_cell : TYPE_FOR_CELL = "empty") -> None:
        if type_cell not in TYPE_FOR_CELL:
            raise NotAllowedDomainError()
        self.__type_cell = type_cell 
    
    @property
    def type_cell(self) -> str:
        """return type of cell
            PRE: nothing
            POST: return a String which is the type of cell
        """
        return self.__type_cell

    @type_cell.setter
    def type_cell(self,new_type_of_cell : str) -> None:
        self.__type_cell = new_type_of_cell