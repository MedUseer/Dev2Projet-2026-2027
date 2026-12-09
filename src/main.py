import model.Level as m
import presenter.level_presenter as p
import view.GameInterface as v
import utils as u

if __name__ =="__main__":

    print("Bienvenu sur la création d'un niveau :) \n")
    interface = v.GameInterface() # create a object view
    level = m.Level() # create a level object

    u.create_thread(p.create_level,interface,level)

    interface.window.mainloop() # start the window

def get_level(self) -> Level:
    return level