from model import ErrorManage as e

TYPE_FOR_CELL = [None, "gem", "wall", "arrival", "up", "down", "left", "right"]


class Cell:

    def __init__(self, type_cell: str | None = None) -> None:
        if type_cell not in TYPE_FOR_CELL:
            raise e.NotAllowedDomainError()

        self.__type_cell = type_cell

    @property
    def type_cell(self) -> str | None:
        return self.__type_cell

    @type_cell.setter
    def type_cell(self, new_type_of_cell: str | None) -> None:
        if new_type_of_cell not in TYPE_FOR_CELL:
            raise e.NotAllowedDomainError()

        self.__type_cell = new_type_of_cell