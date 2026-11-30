from model import Cell as c # import Cell module 

class Grid:
    """Represent a grid"""
    def __init__(self,height : int = 5,width : int = 5) -> None:
        self.__height = height
        self.__width = width
        self.grid = []
        
    @property
    def height(self) -> int:
        """
            PRE:
            POST:
        """
        return self.__height

    @property
    def width(self) -> int:
        """
            PRE:
            POST:
        """
        return self.__width


    def init_grid(self) -> None:
        """Init the grid with cell

            PRE:
            POST:
        """

        for row in range(self.__height):
            self.grid.append([])
            for col in range(self.__width):
                cell = c.Cell() # create a cell
                cell.type_cell = "empty" # type empty
                self.grid[row].append(cell)

    def set_element_grid(self, row :int, col:int, type_cell : dict) -> None:
        
        self.__grid[row][col].type_cell = type_cell
