import tkinter as tk
import json
import presenter.player_presenter as pp

if __name__ == "__main__":
    window = tk.Tk()
    window.geometry("500x700")

    title = tk.Label(window, text="Bienvenue sur le Launcher !!!", fg="blue")
    field_pseudo = tk.Label(text="Votre pseudo : ", fg="red")
    pseudonyme = tk.Entry(window)
    field_pseudo.place(relx=0, rely=0, anchor='nw', y=77, x=10)
    pseudonyme.place(relx=0.5, rely=0, anchor='n', y=80)
    title.place(relx=0.5, rely=0, anchor='n', y=10)
    all_level = tk.Listbox(window, height=15, width=20)

    with open('data/level_record.json', 'r') as levelFile:
        levels = json.loads(levelFile.read())  # convert JSON file to python value (here is a list)
        for level in levels:
            all_level.insert(tk.END, level['title'])

    all_level.place(relx=0.5, rely=0.5, anchor='center')

    def select_level() -> None:
        selected = all_level.curselection()
        pseudo = pseudonyme.get().strip()

        if not selected or not pseudo:    # no level selected or no pseudo
            return

        title = all_level.get(selected[0])
        for level in levels:
            if level['title'] == title:
                all_level.selection_clear(0, tk.END)  # clear the selection
                pp.start_game(level, pseudo)
                break

    button = tk.Button(window, text="Jouer", command=select_level)
    button.place(relx=0.5, rely=0.5, y=215, anchor="s")

    window.mainloop()