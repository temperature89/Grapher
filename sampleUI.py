import tkinter as tk

root = tk.Tk()
canvas = tk.Canvas(root, width=300, height=200)
canvas.pack()

# 実線5ピクセル、空白3ピクセルの点線
canvas.create_line(50, 50, 250, 50, fill="blue", width=2, dash=(5, 3))

# 実線10ピクセル、空白5ピクセルの点線で描かれた四角形の輪郭
canvas.create_rectangle(50, 80, 250, 180, outline="red", width=3, dash=(10, 5))

# 実線と空白のパターンを変えることも可能 (例: 実線3, 空白5, 実線1, 空白5)
canvas.create_line(50, 10, 250, 10, fill="green", width=2, dash=(3, 5, 1, 5)) 

root.mainloop()