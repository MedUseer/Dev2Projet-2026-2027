import tkinter as tk
from tkinter import font as tf
from tkinter import ttk  
from model.Grid import Grid 
from model.Level import Level
import presenter.level_presenter as presenter
import emoji
class GameInterface:
    """Represent a GUI interface"""

    def __init__(self) -> None:

        self.window = tk.Tk()
        self.type_cells = {
            "empty": "",
            "robot": emoji.emojize(":robot:", language="alias"),
            "arrival": emoji.emojize(":checkered_flag:", language="alias"),
            "gem": emoji.emojize(":green_square:", language="alias"),
            "wall": emoji.emojize(":bricks:", language="alias")
        }

        self.instructions_match = {
            "a": emoji.emojize(":arrow_up:", language="alias"),
            "d": emoji.emojize(":arrow_right:", language="alias"),
            "g": emoji.emojize(":arrow_left:", language="alias"),
            "r": emoji.emojize(":repeat:", language="alias"),
            "s": "?",
            "c":'collect gem'
        }

        self.buttons_icons = {
            "complete": emoji.emojize(":arrow_forward:", language="alias"),
            "step": emoji.emojize(":gear:", language="alias")
        }
        self.frame_header = tk.Frame(self.window,relief="ridge",borderwidth=5,width=1000,height=200)
        self.frame_main = tk.Frame(self.window,relief="ridge",borderwidth=5,width=1000,height=600)
        self.frame_footer = tk.Frame(self.window,relief="ridge",borderwidth=5,width=1000,height=200)
        self.frame_instructions_allowed = tk.Frame(self.window,relief='ridge',borderwidth=6,width=300,height=400)
        self.frame_instructions = tk.Frame(self.window,relief='ridge',borderwidth=6,width=200,height=600)
        self.frame_instructions.is_zone = True  
        self.label_follow_mouse = None  # the label follow mouse


    def drag_start(self, event):
        self.label_follow_mouse = tk.Label(self.window, text=event.widget["text"], bg="green", pady=10) # copy label
        self.drag_motion(event) # place down mouse

    def drag_motion(self, event):
        self.label_follow_mouse.place(x=event.x_root - self.window.winfo_rootx(),
                         y=event.y_root - self.window.winfo_rooty())

    def drag_and_drop(self, event):
        self.label_follow_mouse.destroy() # delete the copy label
        zone_program = self.get_drop_zone(event.x_root, event.y_root) # what is the zone here?
        if zone_program is None:
            return  # make nothing quit the method

        selection = event.widget.selection  # 'a', 'd', 'g', 'r' ou 's'
        text = event.widget["text"]
        if selection == 'r':
            self.create_repeat(zone_program, text)
        elif selection == 's':
            self.create_if(zone_program)
        else:
            self.create_instruction_simple(zone_program, selection, text)

    def get_drop_zone(self, x, y):
        widget = self.window.winfo_containing(x, y)

        while widget:
            if getattr(widget, "is_zone", False):
                return widget

            widget = widget.master

        return None


    def create_instruction_simple(self, zone, selection : str, text : str) -> None:
        bloc = tk.Label(zone, text=text, bg="green", pady=10)
        bloc.selection = selection
        bloc.pack(fill="x", pady=10)
        bloc.bind("<Button-3>", lambda event: bloc.destroy())  # click right -> delete

    def create_repeat(self, zone, text : str) -> None:
        bloc = tk.Frame(zone, bg="gold")
        header = tk.Frame(bloc, bg="gold")
        header.pack(fill="x")
        title = tk.Label(header, text=text, bg="gold")
        title.pack(side="left")
        bloc.cpt = tk.Spinbox(header, from_=1, to=99, width=3)
        bloc.cpt.pack(side="right")
        bloc.corps = tk.Frame(bloc, bg="lightyellow", height=30)
        bloc.corps.pack(fill="x", padx=(25, 0))    # 25 px left and 0 px right
        bloc.corps.is_zone = True                 
        bloc.pack(fill="x", pady=10)
        for w in (header, title): # link delete for header and title no children instruction
            w.bind("<Button-3>", lambda event: bloc.destroy())

    def create_if(self, zone) -> None:
        bloc = tk.Frame(zone, bg="orange")

        header = tk.Frame(bloc, bg="orange")
        header.pack(fill="x")
        title = tk.Label(header, text="Si", bg="orange")
        title.pack(side="left")
        bloc.condition = ttk.Combobox(header, values=["gemme", "mur"], state="readonly", width=8)
        bloc.condition.current(0)
        bloc.condition.pack(side="left", padx=5)
        front_of = tk.Label(header, text="devant", bg="orange")
        front_of.pack(side="left")

        bloc.corps_instructions = tk.Frame(bloc, bg="lightyellow", height=30)
        bloc.corps_instructions.pack(fill="x", padx=(25, 0))
        bloc.corps_instructions.is_zone = True     

        else_bloc = tk.Label(bloc, text="Sinon", bg="red", anchor="w")
        else_bloc.pack(fill="x")

        bloc.corps_else = tk.Frame(bloc, bg="mistyrose", height=30)
        bloc.corps_else.pack(fill="x", padx=(25, 0))
        bloc.corps_else.is_zone = True            

        bloc.pack(fill="x", pady=10)

        for w in (header, title, front_of, else_bloc):
            w.bind("<Button-3>", lambda event: bloc.destroy())


    def create_header(self,title : str, record_level : str) -> None:
        title_font = tf.Font(family="TimesNewRoman",size=20)
        text_font = tf.Font(family="TimesNewRoman",size=12)
        self.frame_header.pack_propagate(False)
        self.frame_header.config(bg="PaleGreen2")

        btn_record_level = tk.Button(self.frame_header,text="enregistrer le niveau",command=record_level)#button for show the stateful of current level
        title = tk.Label(self.frame_header,text=title,font=title_font,bg="PaleGreen2",fg="white") # title
        instructions_count = tk.Label(self.frame_header,text="instructions en cours 0/10",font=text_font,bg="PaleGreen2",fg="white") #instructions ...

        #positionning
        self.frame_header.pack()#relx=0.5,rely=0,anchor="n",width=600,height=200
        btn_record_level.pack(pady=15,side="left")
        title.place(relx=0.5,rely=0.5,anchor="center")
        instructions_count.place(relx=1,rely=1,anchor="se")

    def create_grid_main(self,grid : Grid) -> None:

        self.frame_main.pack_propagate(False)
        self.frame_main.config(bg="MediumAquaMarine")
        frame_grid = tk.Frame(self.frame_main,relief="ridge",borderwidth=6) # create frame for the grid

        #positionning
        frame_grid.config(bg="MediumSeaGreen")
        self.frame_main.pack()#relx=0,rely=0.5,anchor="center",width=600,height=300
        frame_grid.place(relx=0,rely=0.5,anchor="w",x=10)

        for row in range(len(grid)):
            for col in range(len(grid[row])):

                cell = tk.Label(frame_grid,text=self.type_cells[grid[row][col].type_cell],width=6,height=3,relief="ridge") # create a cell
                cell.config(bg="white")
                cell.grid(row=row,column=col)


    def create_instructions_allowed_main(self,instructions_allowed : list[str]) -> None:
        self.frame_instructions.pack_propagate(False)
        self.frame_instructions.config(bg="MediumSeaGreen")
        self.frame_instructions.place(relx=0.5,rely=0.5,anchor="center",y=50)
        self.frame_instructions_allowed.config(bg="MediumSeaGreen")
        self.frame_instructions_allowed.place(relx=0.5,rely=0.5,anchor='center',x=315)

        for i in range(len(instructions_allowed)):
            label = tk.Label(self.frame_instructions_allowed, text=self.instructions_match[instructions_allowed[i]], bg="DarkOliveGreen",pady=10)
            label.selection = instructions_allowed[i]
            label.place(x=20, y=20 + i * 50)

            label.bind("<Button-1>", self.drag_start)
            label.bind("<B1-Motion>", self.drag_motion)
            label.bind("<ButtonRelease-1>",self.drag_and_drop)

    def create_start_program_footer(self) -> None:

        self.frame_footer.pack_propagate(False)
        self.frame_footer.config(bg="PaleGreen")

        button_run_complete = tk.Button(self.frame_footer,text=self.buttons_icons['complete'], command= lambda: presenter.send_and_run("all"))
        button_step_by_step = tk.Button(self.frame_footer,text=self.buttons_icons['step'], command= lambda: presenter.send_and_run("step"))
        button_run_complete.place(relx=0,rely=0.5,x=20,anchor='w')
        button_step_by_step.place(relx=0,rely=0.5,x=80,anchor='w')

        #positionning
        self.frame_footer.pack()

    def get_instructions(self, zone=None) -> list:
        if zone is None:
            zone = self.frame_instructions

        program = []

        for bloc in zone.winfo_children():
            # 1. Simple instruction ('a', 'd', 'g', 'c')
            if hasattr(bloc, "selection"):
                program.append(bloc.selection)

            # 2. Repeat block ('r') -> [3, "d", "c"]
            elif hasattr(bloc, "cpt"):
                count = int(bloc.cpt.get())
                body = self.get_instructions(bloc.corps)
                program.append([count, *body])

            # 3. If/Else block ('s')
            elif hasattr(bloc, "condition"):
                cond = bloc.condition.get()
                if_body = self.get_instructions(bloc.corps_instructions)
                else_body = self.get_instructions(bloc.corps_else)
                program.append([cond, if_body, else_body])

        return program