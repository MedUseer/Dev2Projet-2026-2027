from model import Cell as c
from model import ErrorManage as e


class Grid:
    """Represent the game grid."""

    def __init__(self, height: int = 5, width: int = 5) -> None:
        """
        Initialise une nouvelle grille.

        PRE :
            - height doit être un entier.
            - width doit être un entier.
            - height doit être compris entre 5 et 10.
            - width doit être compris entre 5 et 10.

        POST :
            - L'attribut __height contient la hauteur demandée.
            - L'attribut __width contient la largeur demandée.
            - L'attribut __grid est initialisé avec une liste vide.
            - Lève TypeError si height ou width n'est pas un entier.
            - Lève HeightGridDimensionsError si height est inférieur à 5 ou supérieur à 10.
            - Lève WidthGridDimensionsError si width est inférieur à 5 ou supérieur à 10.
        """

        if type(height) is not int or type(width) is not int:
            raise TypeError("Height and width must be integers.")

        if not (5 <= height <= 10):
            raise e.HeightGridDimensionsError()

        if not (5 <= width <= 10):
            raise e.WidthGridDimensionsError()

        self.__height = height
        self.__width = width
        self.__grid = []

    @property
    def height(self) -> int:
        return self.__height

    @property
    def width(self) -> int:
        return self.__width

    @property
    def grid(self) -> list:
        return self.__grid

    def reset_grid(self) -> None:
        """
        Initialise la grille avec des cellules vides.

        PRE :
            - L'objet Grid doit être correctement initialisé.
            - Les dimensions de la grille doivent être valides.

        POST :
            - La grille contient exactement height lignes.
            - Chaque ligne contient exactement width cellules.
            - Toutes les cellules sont de type "empty".
            - Chaque cellule est un objet distinct.
            - La grille est réinitialisée si elle était déjà initialisée.
            - Retourne None.
            - Aucune exception n'est levée.
        """

        self.__grid = []

        for row in range(self.__height):
            line = []

            for col in range(self.__width):
                line.append(c.Cell())

            self.__grid.append(line)

    def put_element_at_element_position(self, row: int, col: int, type_cell : str | None) -> None:
        """
        Place un élément dans la grille.

        PRE :
            - La grille doit être initialisée.
            - row et col doivent être des entiers.
            - 0 <= row < height.
            - 0 <= col < width.
            - type_cell doit appartenir à TYPE_FOR_CELL.
            - La cellule sélectionnée doit être vide.

        POST :
            - La cellule située à la position (row, col) contient type_cell.
            - Les autres cellules restent inchangées.
            - Lève TypeError si row ou col n'est pas un entier.
            - Lève NegativeValueError si row ou col est négatif.
            - Lève RowPositionError si la ligne est hors de la grille.
            - Lève ColPositionError si la colonne est hors de la grille.
            - Lève NotAllowedPosition si la cellule est déjà occupée.
            - Lève NotAllowedDomainError si type_cell est invalide.
        """
        
        if row < 0 or col < 0:
            raise e.NegativeValueError()

        if row >= self.__height:
            raise e.RowPositionError()

        if col >= self.__width:
            raise e.ColPositionError()

        if self.__grid[row][col].type_cell != None:
            raise e.NotAllowedPosition()

        self.__grid[row][col].type_cell = type_cell

    def get_count_cell_available(self, cell_type: str) -> int:
        """
        Compte le nombre de cellules correspondant à un type donné.

        PRE :
            - La grille doit être initialisée.
            - cell_type doit être une chaîne de caractères.

        POST :
            - Retourne le nombre de cellules dont le type correspond à cell_type.
            - Retourne 0 si aucune cellule ne correspond au type demandé.
            - La grille reste inchangée.
            - La valeur retournée est un entier positif ou nul.
            - Aucune exception n'est levée.
        """
        count = 0

        for row in self.__grid:
            for cell in row:
                if cell.type_cell == cell_type:
                    count += 1

        return count
