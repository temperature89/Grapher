from dataclasses import *
import csv
import tkinter as tk
from tkinter import X, TOP, LEFT, RIGHT
from tkinter import ttk
import tkinter.simpledialog as simpledialog
from tkinter.colorchooser import askcolor
import math

DEFAULT_COLOR = "#0000ff"

@dataclass
class Figure:
    color:str
    x:int
    y:int
    
    # 追加の初期化メソッドでidを指定
    def __post_init__(self):
        global UNUSED_ID
        self.id = UNUSED_ID.pop(0)
        UNUSED_ID.sort()
    
    def show(self):
        return f"位置:x={self.x}, y={self.y}"
    
    def list_rep(self):
        raise NotImplementedError
    
    def draw(self):
        pass
    
    def move(self, dx, dy):
        self.x += dx
        self.y += dy
    
    def scale(self):
        pass

# 各クラスのlist_lepメソッドの戻り値に図形名を追加
@dataclass
class Circle(Figure):
    radius: int
    
    def show(self):
        loc = super().show()
        return f"円(id:{self.id},半径:{self.radius},{loc})"
    
    def list_rep(self):
        return ["Circle", self.color, self.x, self.y, self.radius]
    
    def scale(self, dr):
        self.radius += dr
    
    def draw(self, outline_pattern, dash_pattern):
        canvas.create_oval(self.x, self.y, self.x + 2 * self.radius, self.y + 2 * self.radius, fill=self.color, outline=outline_pattern, dash=dash_pattern, width=2)

@dataclass
class Rectangle(Figure):
    width: int
    height: int
    
    def show(self):
        loc = super().show()
        return f"長方形(id:{self.id},幅:{self.width},高さ:{self.height},{loc})"
    
    def list_rep(self):
        return ["Rectangle", self.color, self.x, self.y, self.width, self.height]
    
    def scale(self, dw, dh):
        self.width += dw
        self.height += dh
    
    def draw(self, outline_pattern, dash_pattern):
        canvas.create_rectangle(self.x, self.y, self.x + self.width, self.y + self.height, fill=self.color, outline=outline_pattern, dash=dash_pattern, width=2)

@dataclass
class Grapher:
    width: int
    height: int
    selected: int
    figures: list[Figure]
    startx: int
    starty: int
    
    def __init__(self):
        self.width = 1000
        self.height = 800
        self.selected = None
        # self.figures = list()
        self.figures = [
            Circle(color="#0000ff", x=100,y=200,radius=100),
            Rectangle(color="#0000ff", x=400,y=200,width=100,height=150),
        ]
        self.startx = 0
        self.starty = 0
        
    # 図形を描画するメソッド
    # 選択された図形は枠が黒く表示される
    def draw_figures(self):
        canvas.delete("all")
        for figure in self.figures:
            if figure.id == self.selected:
                figure.draw("#707070", (10, 5))
            else:
                figure.draw("", "")
            
    # IDを引数に取り、そのIDを選択済みにしIDを持つオブジェクトを返すメソッド
    def select(self, n):
        for figure in self.figures:
            if figure.id == n:
                self.selected = n
                return figure
    
    # 描画されている図形の情報全てを出力するメソッド
    def c_show_all(self):
        for figure in self.figures:
            print(figure.show())
    
    # 入力したIDの図形の情報を返すメソッド
    def c_show(self):
        for figure in self.figures:
            canvas.create_text(figure.x - 15, figure.y - 15, text=figure.id, fill="black", font="Helvetica 24")
    
    def c_color(self):
        color = askcolor()
        figure = self.select(self.selected)
        figure.color = color[1]
        self.draw_figures()
        
    # csvから読み込む関数を1つに統合
    def c_import_(self):
        added = list()
        filename = self.create_dialog("Import","ファイル名")
        # 図形別の期待される列の数のリスト
        EXPECTED_COLUMNS = {"Circle":5, "Rectangle":4}
        with open(filename, newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                # 期待されている列の数と一致しない場合例外処理
                if len(row) != EXPECTED_COLUMNS[row[0]]:
                    raise ValueError(f"列の長さが{len(row)}です。{EXPECTED_COLUMNS[row[0]]}でなければなりません")
                # 図形名別にオブジェクトを作成
                if row[0] == "Circle":
                    figure = Circle(int(row[1]), int(row[2]), int(row[3]), int(row[4]))
                elif row[0] == "Rectangle":
                    figure = Rectangle(int(row[1]), int(row[2]), int(row[3]), int(row[4]), int(row[5]))
                added.append(figure)
        self.figures.extend(added)
        self.draw_figures()
    
    # ファイルに書き出すメソッド
    def c_export(self):
        filename = self.create_dialog("Export","ファイル名")
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            for figure in self.figures:
                writer.writerow(figure.list_rep())
            
    # オブジェクトを生成するメソッド
    def c_create(self):
        command_str = self.create_dialog("Create","図形のコマンドを入力してください")
        tokens = command_str.split(",")
        if tokens[0] == "Circle":
            self.figures.append(Circle(DEFAULT_COLOR, int(tokens[1]), int(tokens[2]), int(tokens[3])))
        elif tokens[0] == "Rectangle":
            self.figures.append(Rectangle(DEFAULT_COLOR, int(tokens[1]), int(tokens[2]), int(tokens[3]), int(tokens[4])))
        self.draw_figures()

    def delete(self, id):
        n = 0
        for figure in self.figures:
            if figure.id == id:
                UNUSED_ID.append(figure.id)
                UNUSED_ID.sort()
                del self.figures[n]
            n += 1

    # オブジェクトを削除するメソッド
    def c_delete(self):
        self.delete(self.selected)
        self.draw_figures()
    
    # IDを選択しコマンドを実行するメソッド
    def c_select(self, tokens):
        figure = self.select(int(tokens[1]))
        if tokens[2] == "show":
            print(figure.show())
        elif tokens[2] == "move":
            figure.move(int(tokens[3]), int(tokens[4]))
        elif tokens[2] == "scale":
            if isinstance(figure, Circle):
                figure.scale(int(tokens[3]))
            elif isinstance(figure, Rectangle):
                figure.scale(int(tokens[3]), int(tokens[4]))
        elif tokens[2] == "delete": 
            self.delete(self.selected)
            
    # 選択済みのIDの図形を描画する関数
    def c_selected(self, tokens):
        figure = self.select(self.selected)
        if tokens[1] == "show":
            print(figure.show())
        elif tokens[1] == "move":
            figure.move(int(tokens[2]), int(tokens[3]))
        elif tokens[1] == "scale":
            if isinstance(figure, Circle):
                figure.scale(int(tokens[2]))
            elif isinstance(figure, Rectangle):
                figure.scale(int(tokens[2]), int(tokens[3]))
        elif tokens[1] == "delete": 
            self.delete()
    
    # コマンドの評価をするメソッド
    def execute(self):
        command_str = self.create_dialog()
        tokens = command_str.split(",")
        
        if tokens[0] == "show_all":
            self.c_show_all()
            
        elif tokens[0] == "show":
            self.c_show(tokens)
            
        elif tokens[0] == "import":
            self.c_import_(tokens)
            
        elif tokens[0] == "export":
            self.c_export(tokens)
        
        elif tokens[0] == "create":
            self.c_create(tokens)
            
        elif tokens[0] == "delete":
            self.c_delete(tokens)
            
        elif tokens[0] == "select":
            self.c_select(tokens)
            
        elif tokens[0] == "selected":
            self.c_selected(tokens)
        
        else:
            raise Exception(f"command not found : {tokens}")
    
    # 左クリックで図形を選択するメソッド
    def select_on_click(self, event):
        self.selected = None
        for figure in self.figures:
            if isinstance(figure, Circle):
                if math.sqrt(((figure.x + figure.radius) - event.x) ** 2 + ((figure.y + figure.radius) - event.y) ** 2) <= figure.radius:
                    self.selected = figure.id
            elif isinstance(figure, Rectangle):
                if (figure.x <= event.x <= (figure.x + figure.width)) and (figure.y <= event.y <= (figure.y + figure.height)):
                    self.selected = figure.id
        self.startx = event.x
        self.starty = event.y
        self.draw_figures()
    
    # ドラッグの処理
    def on_drag(self, event):
        if self.selected is None:
            return
        dx = event.x - self.startx
        dy = event.y - self.starty
        figure = self.select(self.selected)
        figure.move(dx, dy)
        self.startx = event.x
        self.starty = event.y
        self.draw_figures()

    def create_dialog(self, label ,message):
        command_str = simpledialog.askstring(f'{label}', f'{message}')
        return command_str
        
def create_buttons(frame):
    ttk.Label(frame, text="Grahper!").pack(side=LEFT)
    ttk.Button(frame, text="Delete", command=grapher.c_delete).pack(side=LEFT)
    ttk.Button(frame, text="Create", command=grapher.c_create).pack(side=LEFT)
    ttk.Button(frame, text="Show id", command=grapher.c_show).pack(side=LEFT)
    ttk.Button(frame, text="Color", command=grapher.c_color).pack(side=LEFT)
    ttk.Button(frame, text="Import", command=grapher.c_import_).pack(side=RIGHT)
    ttk.Button(frame, text="Export", command=grapher.c_export).pack(side=RIGHT)
    return frame
                
##### メインプログラム #####
# 未使用のIDを管理
UNUSED_ID = []
CAPACITY = 100
for i in range(CAPACITY):
    UNUSED_ID.append(i)
    
COLOR = "#114ebe"

# Canvasの作成
root = tk.Tk()
root.geometry(f"800x600")
root.title("grapher")
canvas = tk.Canvas(root, bg = "white")
canvas.pack(fill = tk.BOTH, expand = True, side=TOP)
grapher = Grapher()

frame = ttk.Frame(root)
frame.pack(side=TOP, fill=X)
create_buttons(frame)


grapher.draw_figures()
canvas.bind("<Button-1>", grapher.select_on_click)
canvas.bind("<B1-Motion>", grapher.on_drag)

# running = True
# while running:
    # command_str = simpledialog.askstring('ダイアログ', 'コマンドを入力')
#     command_str = input(">>>")
#     if command_str == "exit" or command_str =="":
#         break
#     grapher.execute(command_str)
#     grapher.draw_figures()
    
root.mainloop()