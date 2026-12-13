from model import Cell as c # import Cell module 
from model import ErrorManage as e
class Grid:
    """Represent a grid"""
    def __init__(self, height : int = 5, width : int = 5) -> None:

        if not (height >=5 and height<=10):
            raise e.HeightGridDimensionsError()
        if not(width >=5 and width<=10):
            raise e.WidthGridDimensionsError()

        self.__height = height
        self.__width = width
        self.__grid = []
    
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

    @property
    def grid(self) -> list[list]:
        return self.__grid

    def init_grid(self) -> None:
        """Init the grid with cell

            PRE:
            POST:
        """

        for row in range(self.__height):
            self.__grid.append([])
            for col in range(self.__width):
                cell = c.Cell() # create a cell
                cell.type_cell = "empty" # type empty
                self.__grid[row].append(cell)

    def set_element_grid(self, row :int, col:int, type_cell : dict) -> None:
        """
        
        PRE:
        POST:
        """

        if row > self.__height:
            raise e.RowPositionError()
        if col > self.__width:
            raise e.ColPositionError()
        
        if row < 0:
            raise NegativeValueError()
        if col < 0:
            raise NegativeValueError()
        if self.__grid[row][col].type_cell != "empty":
            raise e.NotAllowedPosition()
        

        self.__grid[row][col].type_cell = type_cell

    def get_count_cell_available(self,cell_type : c) -> int:
        """
        """
        sum_tot = 0

        for row in range(self.__height):

            for col in range(len(self.__grid[row])):

                if self.__grid[row][col].type_cell == cell_type:
                    sum_tot += 1
                
        return sum_tot