from tkinter import Tk, Canvas
from tkinter.filedialog import askopenfilename
from tkinter.messagebox import showinfo
from tkinter.colorchooser import askcolor
from dataclasses import dataclass

@dataclass
class Grapher:
    def handle_f_key(self, ev):
        filename = askopenfilename(initialdir=".")
        print(filename)
        showinfo(message=filename if filename else "No file specified!!")

    def handle_c_key(self, ev):
        color = askcolor()
        print(color)
        showinfo(message=color if color else "No color specified!!")
        canvas.create_oval(100,100,200,200,fill=color[1])


grapher = Grapher()
tk = Tk()
canvas = Canvas(tk, width=500, height=500)
canvas.pack()
canvas.bind_all("<KeyPress-f>", grapher.handle_f_key)
canvas.bind_all("<KeyPress-c>", grapher.handle_c_key)
tk.mainloop()