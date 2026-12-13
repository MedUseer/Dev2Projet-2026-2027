from model.Level import Level

class LevelResult: 
    """represent the result of a level completed by a player"""

    def __init__(self, title: str = "", completed: bool = False, instructions_count: int = 0, stars_count: int = 0) -> None:

        self.__title = title
        self.__completed = completed
        self.__instructions_count = instructions_count
        self.__stars_count = stars_count

    @property 
    def title(self) -> str:
        return self.__title

    @property 
    def completed(self) -> bool:
        return self.__completed
   
    @completed.setter
    def completed(self, value: bool) -> None:
        self.__completed = value

    @property 
    def instructions_count(self) -> int:
        return self.__instructions_count

    @instructions_count.setter
    def instructions_count(self, value: int) -> None:
        self.__instructions_count = value

    @property 
    def stars_count(self) -> int:
        return self.__stars_count

    def calculate_stars(self, level: Level) -> int:
        
        """
        Calcule et enregistre le nombre d'étoiles obtenues par l'élève
        à la réussite d'un niveau, selon la règle RM-02.

        PRE:
            - Le niveau a été réussi : completed vaut True (RM-08).
            - level est un objet Level avec reference_solution_instructions_count
              entier >= 1 et max_instructions >= reference_solution_instructions_count.
            - instructions_count est un entier compris entre 1 et
              level.max_instructions inclus.

        POST:
            - Retourne 3 si instructions_count <= reference_solution_instructions_count.
            - Retourne 2 si reference_solution_instructions_count < instructions_count
              <= reference_solution_instructions_count + 2.
            - Retourne 1 si instructions_count > reference_solution_instructions_count + 2.
            - stars_count prend la valeur retournée.
            - L'objet level n'est pas modifié.
            - Lève une TypeError si level n'est pas un objet Level ou si
              instructions_count n'est pas un entier, une ValueError si
              completed vaut False ou si instructions_count est hors bornes.
        """
        
        if not isinstance(level, Level):
            raise TypeError("level doit être objet de Level") #check if level is an object of Level
        if not isinstance(self.__instructions_count, int):
            raise TypeError("instructions_count doit être un entier") #check if the isntructions_count is an int
        if not self.__completed:
            raise ValueError("Le niveau n'est pas réussi")
        if not 1 <= self.__instructions_count <= level.max_instructions: #check if the number of instructions is between 1 and the max level of isntructions
            raise ValueError("instructions_count est hors borne")
    
        reference  = level.reference_solution_instructions_count 

        if self.__instructions_count <= reference: 
            stars = 3
        elif self.__instructions_count <= reference + 2:
            stars = 2 
        else :
            stars = 1

        self.__stars_count = stars 
        return stars

    def is_better_than(self, other: "LevelResult") -> bool:
        """More stars is better; with the same stars, fewer instructions is better."""
        if self.__stars_count != other.stars_count:
            return self.__stars_count > other.stars_count
        return self.__instructions_count < other.instructions_count

    def to_dict(self) -> dict:
        return {
            "title": self.__title,
            "completed": self.__completed,
            "instructions_count": self.__instructions_count,
            "stars_count": self.__stars_count,
        }

    @staticmethod
    def from_dict(data: dict) -> "LevelResult":
        return LevelResult(data["title"], data["completed"], data["instructions_count"], data["stars_count"])