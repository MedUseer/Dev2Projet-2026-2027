from view.GameInterface import GameInterface

def start_game(level : dict):
    print("level selected : ",level)
    # init game

    interface = GameInterface()
    interface.window
    interface.create_header(level['title'],False) # init header
    interface.create_grid_main(level['grid'],False)  # init grid
    interface.create_instructions_allowed_main(level['allowed_instructions']) # init instruction allowed
    interface.create_start_program_footer() # init footer
    interface.window.mainloop()
    