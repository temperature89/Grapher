"""
25K0140 福井瑛
"""

from dataclasses import *
import csv
import tkinter as tk
import tkinter.simpledialog as simpledialog
import math

@dataclass
class Figure:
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
        return ["Circle", self.x, self.y, self.radius]
    
    def scale(self, dr):
        self.radius += dr
    
    def draw(self, border_color):
        canvas.create_oval(self.x, self.y, self.x + 2 * self.radius, self.y + 2 * self.radius, fill=COLOR, outline=border_color, width=2)

@dataclass
class Rectangle(Figure):
    width: int
    height: int
    
    def show(self):
        loc = super().show()
        return f"長方形(id:{self.id},幅:{self.width},高さ:{self.height},{loc})"
    
    def list_rep(self):
        return ["Rectangle", self.x, self.y, self.width, self.height]
    
    def scale(self, dw, dh):
        self.width += dw
        self.height += dh
    
    def draw(self, border_color):
        canvas.create_rectangle(self.x, self.y, self.x + self.width, self.y + self.height, fill=COLOR, outline=border_color, width=2)

@dataclass
class Grapher:
    width: int
    height: int
    selected: int
    figures: list[Figure]
    
    def __init__(self):
        self.width = 1000
        self.height = 800
        self.selected = None
        # self.figures = list()
        self.figures = [
            Circle(200,100,100),
            Rectangle(600,100,50,100),
        ]
    # 図形を描画するメソッド
    # 選択された図形は枠が黒く表示される
    def draw_figures(self):
        canvas.delete("all")
        for figure in self.figures:
            if figure.id == self.selected:
                figure.draw("black")
            else:
                figure.draw("")
            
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
    def c_show(self, token):
        print(self.select(int(token[1])).show())   
        
    # csvから読み込む関数を1つに統合
    def c_import_(self, tokens):
        added = list()
        # 図形別の期待される列の数のリスト
        EXPECTED_COLUMNS = {"Circle":4, "Rectangle":5, "Square":4}
        with open(tokens[1], newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                # 期待されている列の数と一致しない場合例外処理
                if len(row) != EXPECTED_COLUMNS[row[0]]:
                    raise ValueError(f"列の長さが{len(row)}です。{EXPECTED_COLUMNS[row[0]]}でなければなりません")
                # 図形名別にオブジェクトを作成
                if row[0] == "Circle":
                    figure = Circle(int(row[1]), int(row[2]), int(row[3]))
                elif row[0] == "Rectangle":
                    figure = Rectangle(int(row[1]), int(row[2]), int(row[3]), int(row[4]))
                # elif row[0] == "Square":
                #     figure = Square(int(row[1]), int(row[2]), int(row[3]))
                added.append(figure)
        self.figures.extend(added)
    
    # ファイルに書き出すメソッド
    def c_export(self, tokens):
        with open(tokens[1], mode="w", newline="") as file:
            writer = csv.writer(file)
            for figure in self.figures:
                writer.writerow(figure.list_rep())
                
    # オブジェクトを生成するメソッド
    def c_create(self, tokens):
            if tokens[1] == "Circle":
                self.figures.append(Circle(int(tokens[2]), int(tokens[3]), int(tokens[4])))
            elif tokens[1] == "Rectangle":
                self.figures.append(Rectangle(int(tokens[2]), int(tokens[3]), int(tokens[4]), int(tokens[5])))

    # オブジェクトを削除するメソッド
    def c_delete(self):
        n = 0
        for figure in self.figures:
            if figure.id == self.selected:
                UNUSED_ID.append(figure.id)
                UNUSED_ID.sort()
                del self.figures[n]
            n += 1
    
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
            UNUSED_ID.append(figure.id)
            UNUSED_ID.sort()
            del figure
            
    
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
            UNUSED_ID.append(figure.id)
            UNUSED_ID.sort()
            del figure
    
    
    # コマンドの評価をするメソッド
    def execute(self, command_str):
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
            self.c_delete()
            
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
        self.draw_figures()
    
    # 右クリックで図形を移動させるメソッド
    def move_on_click(self, event):
        for figure in self.figures:
            if figure.id == self.selected:
                dx = event.x - figure.x
                dy = event.y - figure.y
                figure.move(dx, dy)
        self.draw_figures()    
                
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
canvas = tk.Canvas(root, bg = "white")
canvas.pack(fill = tk.BOTH, expand = True)
grapher = Grapher()

# filenames = ["figures.txt"]
# for filename in filenames:
#     try:
#         grapher.append_figures_from_csv(filename)
#     except FileNotFoundError:
#         print(f"ファイル:{filename}は存在しないので無視しました")
#     except ValueError as err:
#         print(f"フォーマットが正しくないため、ファイル:{filename}は無視しました")
#         print(f"   {err}")
#     else:
#         print(f"ファイル:{filename}は正しく処理されました")
        
# grapher.figures_to_csv("figures-out.txt") 
# grapher.show_figures()

grapher.draw_figures()
canvas.bind("<Button-1>", grapher.select_on_click)
canvas.bind("<Button-3>", grapher.move_on_click)

running = True
while running:
    # command_str = simpledialog.askstring('ダイアログ', 'コマンドを入力')
    command_str = input(">>>")
    if command_str == "exit" or command_str =="":
        break
    grapher.execute(command_str)
    grapher.draw_figures()
    
root.mainloop()