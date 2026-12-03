from view.GameInterface import GameInterface

def start_game(level : dict):
    print("level selected : ",level)
    # init game

    interface = GameInterface()
    interface.window
    interface.create_header(level['title'],False)
    interface.create_grid_main(level['grid'],False)
    interface.create_instructions_allowed_main(level['allowed_instructions'])
    interface.create_start_program_footer()
    interface.window.mainloop()
    