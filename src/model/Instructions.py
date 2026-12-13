dico_instructions = {
    "a": "forward",
    "d": "turn_right", 
    "g": "turn_left",
    "c": "collect",
    "r": "repeat",
    "s": "condition"
}
class Instructions:
    def __init__(self, instructions:dict) -> None:
        allowed_instructions = instructions