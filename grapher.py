"""
25K0140 福井瑛
L05 ex05-csv-grapher.py
"""

from dataclasses import *
import csv
import os

@dataclass
class Figure:
    x: int
    y: int
    def show(self):
        return f"位置:x={self.x}, y={self.y}"
    def list_rep(self):
        raise NotImplementedError

# 各クラスのlist_lepメソッドの戻り値に図形名を追加
@dataclass
class Circle(Figure):
    radius: int
    def show(self):
        loc = super().show()
        return f"円(半径:{self.radius},{loc})"
    def list_rep(self):
        return ["Circle", self.x, self.y, self.radius]

@dataclass
class Rectangle(Figure):
    width: int
    height: int
    def show(self):
        loc = super().show()
        return f"長方形(幅:{self.width},高さ:{self.height},{loc})"
    def list_rep(self):
        return ["Rectangle", self.x, self.y, self.width, self.height]

# 正方形のクラスを追加
@dataclass
class Square(Figure):
    side: int
    def show(self):
        loc = super().show()
        return f"正方形(一辺:{self.side})"
    def list_rep(self):
        return ["Square", self.x, self.y, self.side]

@dataclass
class Grapher:
    width: int
    height: int
    figures: list[Figure]
    
    def __init__(self):
        self.width = 1000
        self.height = 800
        self.figures = list()

    def show_figures(self):
        for figure in self.figures:
            print(figure.show())
    
    # csvから読み込む関数を1つに統合
    def append_figures_from_csv(self, filename):
        added = list()
        # 図形別の期待される列の数のリスト
        EXPECTED_COLUMNS = {"Circle":4, "Rectangle":5, "Square":4}
        with open(filename, newline="") as file:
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
                elif row[0] == "Square":
                    figure = Square(int(row[1]), int(row[2]), int(row[3]))
                added.append(figure)
        self.figures.extend(added)
    
    # ファイルに書き出す関数も1つに統合
    def figures_to_csv(self, filename):
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            for figure in self.figures:
                writer.writerow(figure.list_rep())
                
# メインプログラム
grapher = Grapher()
filenames = ["figures.txt"]
for filename in filenames:
    try:
        grapher.append_figures_from_csv(filename)
    except FileNotFoundError:
        print(f"ファイル:{filename}は存在しないので無視しました")
    except ValueError as err:
        print(f"フォーマットが正しくないため、ファイル:{filename}は無視しました")
        print(f"   {err}")
    else:
        print(f"ファイル:{filename}は正しく処理されました")
        
grapher.figures_to_csv("figures-out.txt") 
grapher.show_figures()