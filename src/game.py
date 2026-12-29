import json
import os
import sys
import tkinter as tk
import presenter.player_presenter as pp
from model.result_storage import load_result

# folder of the executable (or of this file when run with Python)
BASE_DIR = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))


def prepare_data() -> None:
    """Work next to the program and create the data files if they are missing."""
    os.chdir(BASE_DIR)
    os.makedirs("data", exist_ok=True)
    for path, empty in (("data/level_record.json", []), ("data/player_record.json", {})):
        if not os.path.exists(path):
            with open(path, "w") as f:
                json.dump(empty, f)


if __name__ == "__main__":
    prepare_data()
    window = tk.Tk()
    window.geometry("500x700")

    title_label = tk.Label(window, text="Bienvenue sur le Launcher !!!", fg="blue")
    field_pseudo = tk.Label(window, text="Votre pseudo : ", fg="red")
    pseudonyme = tk.Entry(window)
    field_pseudo.place(relx=0, rely=0, anchor='nw', y=77, x=10)
    pseudonyme.place(relx=0.5, rely=0, anchor='n', y=80)
    title_label.place(relx=0.5, rely=0, anchor='n', y=10)
    all_level = tk.Listbox(window, height=15, width=20, exportselection=False)
    all_pseudos = tk.Listbox(window, height=15, width=20, exportselection=False)

    with open('data/level_record.json', 'r') as levelFile:
        levels = json.loads(levelFile.read())
        for level in levels:
            all_level.insert(tk.END, level['title'])

    all_level.place(relx=0.5, rely=0.5, x=30, anchor='center')
    all_pseudos.place(relx=0.0, rely=0.5, x=20, anchor='w')

    def init_pseudos() -> None:
        all_pseudos.delete(0, tk.END)
        try:
            with open("data/player_record.json", "r") as f1:
                for p in json.loads(f1.read()).keys():
                    all_pseudos.insert(tk.END, p)
        except (FileNotFoundError, json.JSONDecodeError):
            pass  # none player recorder

    def refresh(event=None) -> None:
        """Display the result if the player has already completed the selected level."""
        info.config(text="")
        button.config(text="Jouer")
        next_button.place_forget()

        selected = all_level.curselection()
        pseudo = pseudonyme.get().strip()
        if not selected or not pseudo:
            return

        index = selected[0]
        result = load_result(pseudo, all_level.get(index))
        if result is None:
            return

        stars = "★" * result.stars_count + "☆" * (3 - result.stars_count)
        info.config(text=f"Bravo, niveau réussi ! {stars}")
        button.config(text="Rejouer")
        if index + 1 < len(levels):
            next_button.place(relx=0.5, rely=0.5, y=290, anchor="s")

    def select_pseudo(event) -> None:
        selected = all_pseudos.curselection()
        if selected:
            pseudonyme.delete(0, tk.END)
            pseudonyme.insert(0, all_pseudos.get(selected[0]))
            refresh()

    def play() -> None:
        selected = all_level.curselection()
        pseudo = pseudonyme.get().strip()
        if not selected or not pseudo:
            return

        level = levels[selected[0]]
        all_level.selection_clear(0, tk.END)
        refresh()
        pp.start_game(level, pseudo)

    def play_next() -> None:
        selected = all_level.curselection()
        if selected:
            index = selected[0] + 1
            all_level.selection_clear(0, tk.END)
            all_level.selection_set(index)
            play()

    info = tk.Label(window, fg="green")
    info.place(relx=0.5, rely=0.5, y=250, anchor="s")
    button = tk.Button(window, text="Jouer", command=play)
    button.place(relx=0.5, rely=0.5, y=215, anchor="s")
    next_button = tk.Button(window, text="Niveau suivant", command=play_next)

    all_pseudos.bind("<<ListboxSelect>>", select_pseudo)
    all_level.bind("<<ListboxSelect>>", refresh)
    pseudonyme.bind("<KeyRelease>", refresh)

    init_pseudos()
    window.mainloop()