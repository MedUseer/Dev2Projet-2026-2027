import tkinter as tk
import json
import presenter.player_presenter as pp
from functools import partial

if __name__=="__main__":
    window = tk.Tk()
    window.geometry("500x700")

    title = tk.Label(window,text="Bienvenue sur le Launcher !!!",fg="blue")
    field_pseudo = tk.Label(text="Votre pseudo : ",fg="red")
    pseudonyme = tk.Entry(window)
    field_pseudo.place(relx=0,rely=0,anchor='nw',y=77,x=10)
    pseudonyme.place(relx=0.5,rely=0,anchor='n',y=80)
    title.place(relx=0.5,rely=0,anchor='n',y=10)
    all_level = tk.Listbox(window, height=15,width=20)


    with open('data/level_record.json','r') as levelFile:
        levels = json.loads(levelFile.read()) # convert JSON file to python value(here is a list)
        for level in levels:
            all_level.insert(tk.END, level['title'])

    all_level.place(relx=0.5,rely=0.5,anchor='center')

    def select_level() -> None:
        selected = all_level.curselection()
        pseudo = pseudonyme.get()
        i = 0

        if selected:
            while i<len(levels):
                if levels[i]['title'] == all_level.get(selected[0]):

                    with open('data/player_record.json','r') as playerFile:
                        player_datas = json.loads(playerFile.read())# convert json format to python data
                        if pseudo in player_datas:
                            for levelObject in player_datas[pseudo]:

                                if levelObject['title'] == all_level.get(selected[0]):
                                    break
                                else:
                                    player_datas[pseudo].append(levels[i])
                        else:
                            player_datas[pseudo] = [levels[i]]

                    with open('data/player_record.json','w') as playerFile:
                        print(player_datas)
                        playerFile.write(json.dumps(player_datas,indent=4))
                    all_level.selection_clear(0, tk.END) # clear the selection
                    pp.start_game(levels[i])
                    break # because the next tour -> i = 1 and the comparaison failed (error in console !!!)
                i+=1

    button = tk.Button(window, text="Jouer",command=select_level)
    button.place(relx=0.5,rely=0.5,y=215,anchor="s")

    window.mainloop()
    
