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
            - height doit être compris entre 5 et 10 inclus.
            - width doit être compris entre 5 et 10 inclus.
        POST :
            - La hauteur de la grille est définie avec la valeur de height.
            - La largeur de la grille est définie avec la valeur de width.
            - La grille est initialisée comme une liste vide.
            - Une TypeError est levée si height ou width n'est pas un entier.
            - Une HeightGridDimensionsError est levée si height est inférieur à 5 ou supérieur à 10.
            - Une WidthGridDimensionsError est levée si width est inférieur à 5 ou supérieur à 10.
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
            - Toutes les cellules sont initialisées avec le type None.
            - Chaque cellule est un objet distinct.
            - Le contenu précédent de la grille est supprimé.
            - La méthode retourne None.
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
            - row doit être compris entre 0 et height - 1.
            - col doit être compris entre 0 et width - 1.
            - type_cell doit appartenir à TYPE_FOR_CELL.
            - La cellule ciblée doit être vide (None).

        POST :
            - La cellule située à la position (row, col) contient type_cell.
            - Les autres cellules restent inchangées.
            - Une TypeError est levée si row ou col n'est pas un entier.
            - Une NegativeValueError est levée si row ou col est négatif.
            - Une RowPositionError est levée si row dépasse les limites.
            - Une ColPositionError est levée si col dépasse les limites.
            - Une NotAllowedPosition est levée si la cellule est déjà occupée.
            - Une NotAllowedDomainError est levée si type_cell est invalide.
            - En cas d'exception, la grille reste inchangée.
        """       

        if type(row) is not int or type(col) is not int:
            raise TypeError("Row and column must be integers.")


        if row < 0 or col < 0:
            raise e.NegativeValueError()

        if row >= self.__height:
            raise e.RowPositionError()

        if col >= self.__width:
            raise e.ColPositionError()

        if self.__grid[row][col].type_cell != None:
            raise e.NotAllowedPosition()

        self.__grid[row][col].type_cell = type_cell

    def get_count_cell_available(self, cell_type: str | None) -> int:        
        """
        Compte le nombre de cellules correspondant à un type donné.
        
        PRE :
            - La grille doit être initialisée.
            - cell_type doit être une chaîne de caractères ou None.

        POST :
            - Retourne le nombre de cellules dont le type correspond à cell_type.
            - Retourne 0 si aucune cellule ne correspond au type demandé.
            - La grille reste inchangée.
            - La valeur retournée est un entier positif ou nul.
        """
        count = 0

        for row in self.__grid:
            for cell in row:
                if cell.type_cell == cell_type:
                    count += 1

        return count
