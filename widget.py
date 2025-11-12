from tkinter import Tk, Canvas, X, TOP, LEFT, RIGHT
from tkinter import ttk
from dataclasses import dataclass

@dataclass
class Grapher:
    def c_delete(self):
        print("delete")

    def c_create(self):
        print("create")

    def c_import(self):
        print("import")


def create_buttons(frame):
    ttk.Label(frame, text="Grahper!").pack(side=LEFT)
    ttk.Button(frame, text="Delete", command=grapher.c_delete).pack(side=LEFT)
    ttk.Button(frame, text="Create", command=grapher.c_create).pack(side=LEFT)
    ttk.Button(frame, text="Import", command=grapher.c_import).pack(side=RIGHT)
    return frame


grapher = Grapher()
tk = Tk()
canvas = Canvas(tk, width=500, height=500)
canvas.pack(side=TOP)

frame = ttk.Frame(tk)
frame.pack(side=TOP, fill=X)
create_buttons(frame)

tk.mainloop()