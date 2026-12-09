# Grapher
プログラミング入門3の講義で作成した、Python と Tkinter を使った円と長方形を操作できる簡易グラフィックアプリケーションです。

このリポジトリには、コマンド操作版と GUI 操作版の 2 種類があります。
使いづらいです。
## ファイル構成

- `grapher-ui.py` - マウスとボタンで図形を操作する GUI 版
- `grapher-command.py` - コマンド入力と Tkinter キャンバスで図形を操作するコマンド版

## 必要環境

- Python 3
- Tkinter

macOS の標準 Python 環境や Python インストール環境によっては、Tkinter が別途必要になる場合があります。

## 起動方法

GUI 版を起動する場合:

```bash
python3 grapher-ui.py
```

コマンド版を起動する場合:

```bash
python3 grapher-command.py
```

## GUI 版の使い方

ウィンドウ上部のボタンで操作できます。

| ボタン | 機能 |
| --- | --- |
| Create | 円または長方形を作成 |
| Delete | 選択中の図形を削除 |
| Show id | 各図形の ID を表示 |
| Color | 選択中の図形の色を変更 |
| Import | CSV ファイルから図形を読み込み |
| Export | 現在の図形を CSV ファイルへ保存 |

図形を左クリックすると選択できます。選択中の図形は黒い点線枠で表示されます。図形上でドラッグすると移動できます。

### Create の入力形式

円:

```text
Circle,x,y,radius
```

例:

```text
Circle,100,100,30
```

長方形:

```text
Rectangle,x,y,width,height
```

例:

```text
Rectangle,200,150,100,80
```

新しく作成した図形の初期色は `#0000ff` です。

## コマンド版の使い方

起動後、プロンプトにカンマ区切りのコマンドを入力します。

```text
>>>create,Circle,100,100,30
>>>show_all
```

`exit` または空の入力で終了します。

### コマンド一覧

| コマンド | 構文 | 説明 |
| --- | --- | --- |
| create | `create,Circle,x,y,radius` | 円を作成 |
| create | `create,Rectangle,x,y,width,height` | 長方形を作成 |
| show_all | `show_all` | 全図形の情報を表示 |
| show | `show,id` | 指定 ID の図形情報を表示 |
| select | `select,id,show` | 指定 ID の図形情報を表示 |
| select | `select,id,move,dx,dy` | 指定 ID の図形を移動 |
| select | `select,id,scale,dr` | 指定円の半径を変更 |
| select | `select,id,scale,dw,dh` | 指定長方形の幅と高さを変更 |
| select | `select,id,delete` | 指定 ID の図形を削除 |
| selected | `selected,show` | 選択中の図形情報を表示 |
| selected | `selected,move,dx,dy` | 選択中の図形を移動 |
| selected | `selected,scale,dr` | 選択中の円の半径を変更 |
| selected | `selected,scale,dw,dh` | 選択中の長方形の幅と高さを変更 |
| delete | `delete,id` | 指定 ID の図形を削除 |
| delete_all | `delete_all` | 全図形を削除 |
| import | `import,filename.csv` | CSV ファイルから読み込み |
| export | `export,filename.csv` | CSV ファイルへ保存 |

## CSV ファイル形式

コマンド版と GUI 版では保存形式が異なります。

### GUI 版

円:

```csv
Circle,#0000ff,100,100,30
```

列は次の順です。

```text
図形名,色,x座標,y座標,半径
```

長方形:

```csv
Rectangle,#0000ff,200,150,100,80
```

列は次の順です。

```text
図形名,色,x座標,y座標,幅,高さ
```

### コマンド版

円:

```csv
Circle,100,100,30
```

長方形:

```csv
Rectangle,200,150,100,80
```

読み込み時は行ごとの列数が図形名と一致している必要があります。
