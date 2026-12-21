import tkinter as tk
from tkinter import font as tf
from PIL import Image, ImageTk   # pip install pillow
from tkinter import ttk 
from tkinter import PhotoImage
from model.Grid import Grid 
from model.Level import Level
from tkinter import messagebox
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "img"))
CELL_SIZE = 40   

import emoji
class GameInterface:
    """Represent a GUI interface"""

    def __init__(self) -> None:

        if tk._default_root is None:  
            self.window = tk.Tk()
        else:                          
            
            self.window = tk.Toplevel()
        self.run_callback = None       

        self.window.geometry("1400x850")   
        self.window.minsize(1100, 700)

        self.font_block = tf.Font(root=self.window, family="TimesNewRoman", size=12)   
        self.font_cell = tf.Font(root=self.window, family="TimesNewRoman", size=18)    

        self.type_cells = {
            "empty":   "",
            "up":      self.load_img("robot_back.png"),
            "down":    self.load_img("robot_face.png"),
            "right":   self.load_img("robot_right.png"),
            "left":    self.load_img("robot_left.png"),
            "arrival": emoji.emojize(":checkered_flag:", language="alias"),
            "gem":     emoji.emojize(":green_square:", language="alias"),
            "wall":    emoji.emojize(":bricks:", language="alias"),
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

        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(0, weight=0)   # header 
        self.window.rowconfigure(1, weight=1)   # main 
        self.window.rowconfigure(2, weight=0)   # footer 

        self.frame_header = tk.Frame(self.window,relief="ridge",borderwidth=5,height=90)
        self.frame_main = tk.Frame(self.window,relief="ridge",borderwidth=5)
        self.frame_footer = tk.Frame(self.window,relief="ridge",borderwidth=5,height=70)
        self.frame_header.grid(row=0, column=0, sticky="ew")
        self.frame_main.grid(row=1, column=0, sticky="nsew")
        self.frame_footer.grid(row=2, column=0, sticky="ew")

        self.frame_main.columnconfigure(0, weight=3, uniform="main")
        self.frame_main.columnconfigure(1, weight=2, uniform="main")
        self.frame_main.columnconfigure(2, weight=1, uniform="main")
        self.frame_main.rowconfigure(0, weight=1)

        self.frame_instructions_allowed = tk.Frame(self.frame_main,relief='ridge',borderwidth=6)
        self.frame_instructions = tk.Frame(self.frame_main,relief='ridge',borderwidth=6)
        self.label_follow_mouse = None  # the label follow mouse

    def load_img(self, name: str) -> ImageTk.PhotoImage:
        """Load an image and resize it to a cell."""
        path = os.path.join(IMG_DIR, name)
        img = Image.open(path).resize((CELL_SIZE, CELL_SIZE))
        return ImageTk.PhotoImage(img, master=self.window)

    def drag_start(self, event):
        self.label_follow_mouse = tk.Label(self.window, text=event.widget["text"], bg="green", pady=4, font=self.font_block) # copy label
        self.drag_motion(event) # place down mouse

    def drag_motion(self, event):
        self.label_follow_mouse.place(x=event.x_root - self.window.winfo_rootx(),
                         y=event.y_root - self.window.winfo_rooty())

    def drag_and_drop(self, event):
        self.label_follow_mouse.destroy() # delete the copy label
        emplacement = self.get_drop_zone(event.x_root, event.y_root) # what is the emplacement here?
        if emplacement is None or emplacement.winfo_children():
            return  # hors zone, or zone is not available

        selection = event.widget.selection  # 'a', 'd', 'g', 'r', 's' ou 'c'
        text = event.widget["text"]
        if selection == 'r':
            self.create_repeat(emplacement, text)
        elif selection == 's':
            self.create_if(emplacement)
        else:
            self.create_instruction_simple(emplacement, selection, text)

        container = emplacement.container
        if container.pack_slaves()[-1] is emplacement:
            self.create_instruction_emplacement(container)

    def get_drop_zone(self, x, y):
        widget = self.window.winfo_containing(x, y)

        while widget:
            if getattr(widget, "is_zone", False):
                return widget

            widget = widget.master

        return None

    def create_instruction_emplacement(self, container) -> None:
        emplacement = tk.Frame(container, bg="white", relief="groove", borderwidth=2, height=32)
        emplacement.pack(fill="x", pady=3)
        emplacement.is_zone = True
        emplacement.container = container


    def create_instruction_simple(self, zone, selection : str, text : str) -> None:
        bloc = tk.Label(zone, text=text, bg="cyan2", pady=4, font=self.font_block)
        bloc.selection = selection
        bloc.pack(fill="x")
        bloc.bind("<Button-3>", lambda event: bloc.destroy())  # click right -> delete

    def create_repeat(self, zone, text : str) -> None:
        bloc = tk.Frame(zone, bg="deepskyblue2")
        header = tk.Frame(bloc, bg="deepskyblue2")
        header.pack(fill="x")
        title = tk.Label(header, text=text, bg="deepskyblue2", font=self.font_block)
        title.pack(side="left")
        bloc.cpt = tk.Spinbox(header, from_=1, to=99, width=3)
        bloc.cpt.pack(side="right")
        bloc.corps = tk.Frame(bloc, bg="lightyellow")
        bloc.corps.pack(fill="x", padx=(25, 0))    # 25 px left and 0 px right
        self.create_instruction_emplacement(bloc.corps)
        bloc.pack(fill="x")
        for w in (header, title): # link delete for header and title no children instruction
            w.bind("<Button-3>", lambda event: bloc.destroy())

    def create_if(self, zone) -> None:
        bloc = tk.Frame(zone, bg="deepskyblue2")

        header = tk.Frame(bloc, bg="deepskyblue2")
        header.pack(fill="x")
        title = tk.Label(header, text="Si", bg="deepskyblue2", font=self.font_block)
        title.pack(side="left")
        bloc.condition = ttk.Combobox(header, values=["gemme", "mur"], state="readonly", width=8)
        bloc.condition.current(0)
        bloc.condition.pack(side="left", padx=5)
        front_of = tk.Label(header, text="devant", bg="deepskyblue2", font=self.font_block)
        front_of.pack(side="left")

        bloc.corps_instructions = tk.Frame(bloc, bg="lightyellow")
        bloc.corps_instructions.pack(fill="x", padx=(25, 0))
        self.create_instruction_emplacement(bloc.corps_instructions)

        else_bloc = tk.Label(bloc, text="Sinon", bg="cadetblue1", anchor="w", font=self.font_block)
        else_bloc.pack(fill="x")

        bloc.corps_else = tk.Frame(bloc, bg="mistyrose")
        bloc.corps_else.pack(fill="x", padx=(25, 0))
        self.create_instruction_emplacement(bloc.corps_else)

        bloc.pack(fill="x")

        for w in (header, title, front_of, else_bloc):
            w.bind("<Button-3>", lambda event: bloc.destroy())


    def create_header(self, title : str,mode : bool, record_level : str | None = None, max_instructions : int | None = None, count_instructions : int = 0,) -> None:
        title_font = tf.Font(root=self.window, family="TimesNewRoman",size=25)
        text_font = tf.Font(root=self.window, family="TimesNewRoman",size=20)
        self.frame_header.pack_propagate(False)
        self.frame_header.config(bg="cyan3")
        if mode:
            btn_record_level = tk.Button(self.frame_header,text="enregistrer le niveau",command=record_level)#button for show the stateful of current level
            btn_record_level.place(relx="0.0",rely="0.0",anchor="nw")

        if max_instructions is not None:
            instructions_count = tk.Label(self.frame_header,text=f"instructions en cours {count_instructions}/{max_instructions}",bg='cyan3',font=text_font,fg="darkslategray") #instructions ...
            instructions_count.place(relx=1,rely=1,anchor="se")

        title = tk.Label(self.frame_header,text=title,font=title_font,bg="cyan3",fg="darkslategray") # title

        #positionning
        title.place(relx=0.5,rely=0.5,anchor="center")


    def create_grid_main(self, grid: Grid, mode: bool = True) -> None:

        self.frame_main.config(bg="SeaGreen1")
        frame_grid = tk.Frame(self.frame_main, relief="ridge", borderwidth=6,
                              bg="honeydew")
        frame_grid.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        for row in range(len(grid)):
            frame_grid.rowconfigure(row, weight=1, uniform="row")
        for col in range(len(grid[0])):
            frame_grid.columnconfigure(col, weight=1, uniform="col")

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if mode:
                    value = self.type_cells[grid[row][col].type_cell]
                else:
                    value = self.type_cells[grid[row][col]]

                cell = tk.Label(frame_grid, relief="ridge",
                                font=self.font_cell, bg="white")

                if isinstance(value, ImageTk.PhotoImage):
                    cell.config(image=value)          # image of robot
                else:
                    cell.config(text=value, width=2, height=1)   # emoji or empty


                cell.grid(row=row, column=col, sticky="nsew")

    def create_instructions_allowed_main(self, instructions_allowed: list[str]) -> None:
        self.frame_instructions.pack_propagate(False)
        self.frame_instructions.config(bg="palegreen")
        self.frame_instructions.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        canvas = tk.Canvas(self.frame_instructions, bg="palegreen", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.frame_instructions, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        self.frame_instructions_inner = tk.Frame(canvas, bg="palegreen")
        window_id = canvas.create_window((0, 0), window=self.frame_instructions_inner, anchor="nw")

        self.frame_instructions_inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(window_id, width=e.width))

        self.create_instruction_emplacement(self.frame_instructions_inner)

        self.frame_instructions_allowed.config(bg="paleturquoise")
        self.frame_instructions_allowed.grid(row=0, column=2, sticky="nsew", padx=10, pady=10)

        for i in range(len(instructions_allowed)):
            label = tk.Label(self.frame_instructions_allowed, text=self.instructions_match[instructions_allowed[i]], bg="cyan3", pady=6, font=self.font_block)
            label.selection = instructions_allowed[i]
            label.pack(fill="x", padx=10, pady=5)

            label.bind("<Button-1>", self.drag_start)
            label.bind("<B1-Motion>", self.drag_motion)
            label.bind("<ButtonRelease-1>", self.drag_and_drop)

    def send(self, mode:str):
        if self.run_callback is not None:          # mode player
            self.run_callback(mode)
        else:                                      # mode level create
            import presenter.level_presenter as presenter
            presenter.send_and_run(mode)

    def create_start_program_footer(self) -> None:

        self.frame_footer.pack_propagate(False)
        self.frame_footer.config(bg="cyan3")

        button_run_complete = tk.Button(self.frame_footer,text=self.buttons_icons['complete'], command= lambda: self.send("all"))
        button_step_by_step = tk.Button(self.frame_footer,text=self.buttons_icons['step'], command= lambda: self.send("step"))
        button_run_complete.place(relx=0,rely=0.5,x=20,anchor='w')
        button_step_by_step.place(relx=0,rely=0.5,x=80,anchor='w')

    def get_instructions(self, zone=None) -> list:
        if zone is None:
            zone = self.frame_instructions_inner

        program = []

        for emplacement in zone.winfo_children():
            if not getattr(emplacement, "is_zone", False):
                continue

            children = emplacement.winfo_children()
            if not children:
                continue  # Empty drop-zone slot

            bloc = children[0]

            # 1. Simple instruction ('a', 'd', 'g', 'c')
            if hasattr(bloc, "selection"):
                program.append(bloc.selection)

            # 2. Repeat block ('r') -> [count, ...body]
            elif hasattr(bloc, "cpt"):
                raw_count = bloc.cpt.get().strip()
                count = int(raw_count) if raw_count.isdigit() else 1
                body = self.get_instructions(bloc.corps)
                program.append([count, *body])

            # 3. If/Else block ('s') -> [cond, if_body, else_body]
            elif hasattr(bloc, "condition"):
                cond = bloc.condition.get()
                if_body = self.get_instructions(bloc.corps_instructions)
                else_body = self.get_instructions(bloc.corps_else)
                program.append([cond, if_body, else_body])

        return program
    
    #messages boxes
    def show_level_complete(self, stars: int | None = None) -> None:
        """Show a message when the level is completed (with the stars if given)."""
        message = "Bravo ! Tu as complété le niveau !"

        if stars is not None:
            stars = max(0, min(stars, 3))
            message += "\n\n" + "★" * stars + "☆" * (3 - stars)

        messagebox.showinfo("Niveau terminé", message, parent=self.window)
    def show_wall_hit(self, step: int | None = None) -> None:
            """Show a message when the robot hits a wall."""
            message = "Le robot s'est cogné dans un mur"
            if step is not None:
                message += f" à l'étape {step}"
            messagebox.showwarning("Aïe !", f"{message}", parent=self.window)

    def show_out_of_bounds(self, step: int | None = None) -> None:
            """Show a message when the robot goes out of the grid."""
            message = "Le robot a essayé de sortir de la grille"
            if step is not None:
                message += f" à l'étape {step}"
            messagebox.showwarning("Aïe !", f"{message} !", parent=self.window)

    def show_not_arrived(self) -> None:
            """Show a message when the program is finished but the robot is not on the arrival."""
            messagebox.showinfo("Pas encore !", "Ton programme est fini mais le robot n'est pas arrivé. Réessaie !", parent=self.window)

    def show_too_many_instructions(self, maximum: int) -> None:
            """Show a message when the program uses more instructions than allowed."""
            messagebox.showwarning("Trop d'instructions", f"Ton programme dépasse la limite de {maximum} instructions.", parent=self.window)
    
    def highlight(self, number: int) -> None:
        """surround the instruction with a red color (it's surbrillance :)) )"""
        blocs = []
        for zone in self.frame_instructions_inner.winfo_children():
            blocs.extend(zone.winfo_children())  

        for i, bloc in enumerate(blocs):
            color = "red" if i == number else bloc["bg"]
            bloc.config(highlightthickness=3, highlightbackground=color, highlightcolor=color)