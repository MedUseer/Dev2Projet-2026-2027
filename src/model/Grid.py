from model import Cell as c
from model import ErrorManage as e


class Grid:
    """Represent the game grid."""

    def __init__(self, height: int = 5, width: int = 5) -> None:
        """
        Initialise une nouvelle grille.

        PRE :
            - Aucune.

        POST :
            - Si height et width sont des entiers (int) compris entre 5 et 10 inclus :
              la propriété height vaut height, la propriété width vaut width
              et la propriété grid vaut une liste vide.
            - Sinon, une exception est levée et aucune grille n'est créée.
              Les vérifications se font dans cet ordre :
                1. TypeError si height ou width n'est pas un int (bool refusé).
                2. HeightGridDimensionsError si height < 5 ou height > 10.
                3. WidthGridDimensionsError si width < 5 ou width > 10.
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
        Réinitialise la grille avec des cellules vides.

        PRE :
            - Aucune.

        POST :
            - grid contient exactement height lignes.
            - Chaque ligne contient exactement width cellules.
            - Toutes les cellules ont un type_cell égal à None.
            - Chaque cellule est un objet Cell distinct.
            - Le contenu précédent de la grille est supprimé.
            - height et width restent inchangés.
            - La méthode retourne None.
        """
        self.__grid = []

        for row in range(self.__height):
            line = []

            for col in range(self.__width):
                line.append(c.Cell())

            self.__grid.append(line)

    def put_element_at_element_position(self, row: int, col: int, type_cell: str | None) -> None:
        """
        Place un élément dans la grille.

        PRE :
            - La grille a été initialisée avec reset_grid().

        POST :
            - Si les paramètres sont valides et la cellule (row, col) est vide :
              cette cellule contient type_cell et les autres sont inchangées.
            - Sinon, une exception est levée et la grille reste inchangée.
              Les vérifications se font dans cet ordre :
                1. TypeError si row ou col n'est pas un int (bool refusé).
                2. NegativeValueError si row < 0 ou col < 0.
                3. RowPositionError si row >= height.
                4. ColPositionError si col >= width.
                5. NotAllowedPosition si la cellule est déjà occupée.
                6. NotAllowedDomainError si type_cell n'est pas dans TYPE_FOR_CELL.
        """

        if type(row) is not int or type(col) is not int:
            raise TypeError("Row and column must be integers.")


        if row < 0 or col < 0:
            raise e.NegativeValueError()

        if row >= self.__height:
            raise e.RowPositionError()

        if col >= self.__width:
            raise e.ColPositionError()

        if self.__grid[row][col].type_cell is not None:
            raise e.NotAllowedPosition()

        self.__grid[row][col].type_cell = type_cell

    def get_count_cell_available(self, cell_type: str | None) -> int:
        """
        Compte le nombre de cellules correspondant à un type donné.

        PRE :
            - cell_type est une chaîne de caractères ou None.

        POST :
            - Retourne le nombre (int >= 0) de cellules dont le type_cell vaut
              cell_type (None : cellules vides).
            - Retourne 0 si aucune cellule ne correspond, ou si la grille
              n'a pas encore été initialisée.
            - La grille reste inchangée.
        """
        count = 0

        for row in self.__grid:
            for cell in row:
                if cell.type_cell == cell_type:
                    count += 1

        return count