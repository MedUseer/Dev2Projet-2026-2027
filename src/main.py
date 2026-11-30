import threading as th
import model.Level as m
import presenter.level_presenter as p
import view.GameInterface as v

if __name__ =="__main__":
    def create_thread(reference_function,param1,param2) -> None:
        """
        """
        th.Thread(target=reference_function,args=[param1,param2],daemon=True).start()


    print("Bienvenu sur la création d'un niveau :) \n")
    interface = v.GameInterface() # create a object view
    interface.window.geometry("1000x900")# define the window size
    level = m.Level() # create a level object

    create_thread(p.create_level,interface,level)

    interface.window.mainloop() # start the window
