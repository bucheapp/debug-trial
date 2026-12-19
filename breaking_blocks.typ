#set heading(numbering: none)
#set text(
  lang: "ja",
  font: ("Noto Sans CJK JP")
)

#set align(center)
#set text(size: 23pt, weight: "bold")
= ブロック崩しデバック体験会

#set align(left)
#set text(size: 12pt, weight: "regular")
#let pointbox(body) = block(
  fill: rgb(255, 245, 230),
  stroke: rgb(255, 140, 0),
  radius: 6pt,
  inset: 8pt,
)[
  #box()[
  #text(size: 10pt, weight: "bold", fill: white)[💡]]
    #h(6pt)
    #body
  ]

#show raw: set block(
  fill: rgb(240, 240, 240),
  inset: 12pt,
  radius: 6pt
)

#let step(title, body) = block(
  fill: rgb(250, 250, 250),
  stroke: rgb(200, 200, 200),
  radius: 8pt,
  inset: 14pt,
)[
  #set text(size: 16pt, weight: "bold")
  #title
  
  #v(6pt)
  #line(length: 100%, stroke: rgb(180,180,180))
  #v(10pt)

  #set text(size: 12pt, weight: "regular")
  #body
]

#let sub(title) = [
  #v(8pt)
  #set text(weight: "bold")
  #title
  #v(4pt)
]

この資料をもとにプログラムを改善してみましょう。
#line(length: 100%,stroke: rgb(180,180,180))
始める前に先頭にこのスクリプトを入れてみましょう。
```python
import pygame
from pygame.locals import *
import sys
import random
import math
```

#step("ステップ1")[
スクリプトの中からこの文を探し、値を調整してみましょう。現在の状態ではボールのスピードが0になっているため、適切な値に変更しましょう。また、ライフの値もあわせて調整してみましょう。

```python
ball_speed = 0
life = 0
```


他にも以下の値を変更して、ゲームの動きや難易度を調整してみましょう。\

`ball_size` → ボールの大きさ\
`paddle_width` → パドルの横幅\
`blocks_width` → 横幅のブロック数\
`blocks_height` → 縦幅のブロック数\

保存して実行し、ボールが動いたら成功です!
]
\
\
\
\
\
\
\
\
#step("ステップ2")[
ステータスを表示する。スクリプトの中から `viewText` を探し以下のように編集しよう。

```python
def viewText(screen):
    ## スコアとレベルとライフを表示するプログラムを書く ##
    font = pygame.font.Font(None, 30)

    level_text = font.render("LEVEL:" + str(level), True, (0, 0, 0))
    screen.blit(level_text, [0, 0])

    score_text = font.render("SCORE:" + str(score), True, (0, 0, 0))
    screen.blit(score_text, [0, 20])

    life_text = font.render("LIFE:" + str(life), True, (0, 0, 0))
    screen.blit(life_text, [0, 40])
```

保存して実行し、ステータスを表示できたら成功です。
]

#step("ステップ3")[
ボールが落ちたらライフを減らすようにする。`moveBall`の中からコメントアウトを探し、`?`に適切な文字か数字を入れ、以下のように編集しよう。

#pointbox[
  変数から`1`を減らすにはその変数から1を減らしたものを代入すればいい。
  例えば変数`a`から数字を`1`減らす場合は`a = a - 1`になる。
]
#pointbox[
  ball_xとball_yは真ん中になるように好きな数字を入れてみよう。
]

```python
## ライフを減らすプログラムを書く ##
if(ball_y > screen_height):
    life = ? - 1
    ball_x = ?
    ball_y = ?
```

保存して実行し、ライフが減ったら成功です。
]

#step("ステップ4")[
ゲームオーバを実装する(ライフが0になったらGameOver!と表示)。`?`を埋め`checkGameOver`を以下のように編集しよう。\

#pointbox[
  `gameover_text`の?はステップ2を参考にしよう。
]
#pointbox[
  `stop`の?は`True`か`False`のどちらかが入る。適切な方を入れよう。
]

True → ゲームを止める\
Flase → ゲームを止めない\

```python
def checkGameOver(screen):
    global stop
    ## ライフが0になったらゲームオーバを表示するようにする ##
    if(life <= 0):
        font = pygame.font.Font(None, 100)
        gameover_text = font.render(?, True, (0, 0, 0))
        screen.blit(gameover_text, [190,300])
        stop = ?
```

保存して実行し、ライフを0にして「GameOver!」と表示されれば成功。
]

#step("ステップ5")[
ゲームクリアを実装する。ゲームクリアはヒントなしでやってみよう。
ステップ4ではライフが0以下のときにゲームオーバとなる。
ステップ5ではblock_countが0以下のときにゲームクリアになる。ステップ4を参考にすると良い。

```python
def checkGameClear(screen):
    ## 全部のブロックを消したらゲームクリアとする ##
    global stop
```

ゲームクリアは大変なので、コードを部員に見せOKが出たら大丈夫です!
]

#step("ステップ6")[
スコアでレベルを変える。`checkBlockCollision`の中からコメントアウトを探し、以下のコードの`?`に数字か文字かを入れて編集しよう。\

#pointbox[
  ball_vx,ball_vyには1.1や1.2をかけるとちょうどよくなる。
]

```python
## スコアによってレベルを変える ##
if(level < int((score / 100) + 1)):
    level = ? + 1
    ball_vx = ball_vx * ?
    ball_vy = ball_vy * ?
```

保存して実行し、スコア100ごとにレベルアップすればOKです。
]

#step("ステップ7")[
すべてのステップが終わって余裕のある人は、以下の内容にも挑戦してみましょう。
1/5の確率でアイテムを出現させる。アイテムにはパドルが小さくなるアイテムとパドルが大きくなるアイテムがある。

#sub("インポート")
実行するためには `import` が必要です。スクリプトの先頭に以下の文を追加しましょう。

```python
import item
```

#sub("出現処理")
`?`に数字や文字を入れ完成させ、`checkBlockCollision()`に
入れてみましょう。

#pointbox[
  出現処理ではランダムを使用している。ステップ1に入る前にインポートした`random`を使ってみよう。
]

```python
## アイテムを出現させる ##
item_x = bx * block_width + block_width / 2
item_y = by * block_height + block_height / 2

num = ?.randint(1, ?)

if(num == ?):
  item.appearPaddleExpandItem(item_x,item_y,5,5)
elif(num == ?):
  item.appearPaddleShrinkItem(item_x,item_y,5,5)
```

#sub("描画・判定")
main()の中に以下のようなコメントがあるので探しましょう。探したら下記の文章の`?`に数字や文字を入れ完成させ、`main()`の中に入れましょう。

#pointbox[
  パドルのサイズは`paddle_width`である。今回はパドルサイズを変えることが目的であるため、どのようにすればいいか考えよう。
]

```python
## ステップ7はここに書きましょう ##
item.drawItems(pygame,screen)

paddle_new_width = item.checkItemsCollision(
  screen_height,paddle_x,paddle_y,
  paddle_width,paddle_height)
  
if(paddle_new_width > 0):
  ? = paddle_new_width
  effect = True
```

保存し実行して、アイテムが出てきたら成功です。

]

#v(20pt)
#set align(center)
#set text(weight: "bold")
すべて書き終わったら隣の人と見せ合いましょう。