from model.ErrorManage import *

dico_instructions = {
    "a": "forward",
    "d": "turn_right", 
    "g": "turn_left",
    "c": "collect",
    "r": "repeat",
    "s": "condition"
}
class Instruction:
    def __init__(self) -> None:
        self.__allowed_instructions = []
    
    @property
    def allowed_instructions(self):
        return self.__allowed_instructions

    def add_instructions(self,instruction : str):
        if instruction not in dico_instructions:
            raise NotAllowedDomainError()
        self.__allowed_instructions.append(instruction)

