import pygame
from pygame.locals import *
import sys
import math
import item
import random

screen_width = 800
screen_height = 600

# ボールの設定
ball_size = 8
ball_x = (screen_width / 2) - ball_size
ball_y = (screen_height / 2) - ball_size

## ボールの速度を調整する ##
ball_speed = 3
ball_vx = ball_speed
ball_vy = -ball_speed

# ゲームの設定
# ゲームの設定の調節
level = 1
score = 0
## ライフの初期設定 ##
life = 3
stop = False

# パドルの設定
paddle_width = 150
paddle_height = 8
paddle_x = (screen_width - paddle_width) / 2
paddle_y = screen_height - 100

# ブロックの設定
blocks_width = 10
blocks_height = 5
block_matrix = [[True for _ in range(blocks_width)] for _ in range(blocks_height)]
block_count = blocks_width * blocks_height
block_width = screen_width / len(block_matrix[0])
block_height = 30

previous_paddle_width = paddle_width
effect = False
cnt = 0
def timer():
    global previous_paddle_width
    global paddle_width
    global effect
    global cnt

    if(cnt > 1000):
        paddle_width = previous_paddle_width
        effect = False
        cnt = 0

    if(effect):
        cnt += 1

def drawBlocks(screen):
    for i in range(0,len(block_matrix)):
        for j in range(0,len(block_matrix[0])):
            if(block_matrix[i][j]):
                pygame.draw.rect(screen, (0, 128, 255), Rect(
                    block_width * j + 1,
                    block_height * i + 1,
                    block_width - 1,
                    block_height - 1
                ), 0)

def drawPaddle(screen):
    global paddle_x
    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    if(mouse_x - paddle_width / 2 > 0 and mouse_x + paddle_width / 2 < screen_width and stop == False):
        paddle_x = mouse_x - paddle_width / 2
    
    pygame.draw.rect(screen, (255,0,0), Rect(paddle_x,paddle_y,paddle_width,paddle_height), 0) 

def drawBall(screen):
    pygame.draw.circle(screen,(10,10,10),(ball_x,ball_y),ball_size)

def moveBall():
    global ball_x
    global ball_y
    global ball_vx
    global ball_vy
    global life
    if(stop == False):
        ball_x += ball_vx
        ball_y += ball_vy

    if(ball_x - ball_size <= 0):
        ball_x = ball_size
        ball_vx = -ball_vx

    if(ball_x >= screen_width - ball_size):
        ball_x = screen_width - ball_size
        ball_vx = -ball_vx

    if(ball_y <= 0):
        ball_y = 0
        ball_vy = -ball_vy

    ## ライフを減らすプログラムを書く ##
    if(ball_y > screen_height):
        ball_x = (screen_width / 2) - ball_size
        ball_y = (screen_height / 2) - ball_size
        life -= 1

def checkPaddleCollision():
    global ball_x
    global ball_y
    global ball_vx
    global ball_vy

    if ball_vy > 0:
        if ball_y + ball_size >= paddle_y and ball_y < paddle_y:
            if ball_x + ball_size > paddle_x and ball_x < paddle_x + paddle_width:
                ball_y = paddle_y - ball_size
                speed = math.sqrt(ball_vx**2 + ball_vy**2)
                ball_vy = -ball_vy
                ball_vx += random.uniform(-1.5, 1.5)
                new_speed = math.sqrt(ball_vx**2 + ball_vy**2)
                ball_vx = ball_vx / new_speed * speed
                ball_vy = ball_vy / new_speed * speed

def checkBlockCollision():
    global ball_vy
    global ball_vx
    global score
    global block_count
    global level

    bx = int(ball_x / block_width)
    by = int(ball_y / block_height)

    if 0 <= by < len(block_matrix) and 0 <= bx < len(block_matrix[0]):
        if block_matrix[by][bx]:
            prev_x = ball_x - ball_vx
            prev_y = ball_y - ball_vy

            prev_bx = int(prev_x / block_width)
            prev_by = int(prev_y / block_height)

            block_matrix[by][bx] = False
            block_count -= 1
            score += 10

            if prev_by != by:
                ball_vy = -ball_vy
            if prev_bx != bx:
                ball_vx = -ball_vx

            ## スコアによってレベルを変える ##
            if(level < int((score / 100) + 1)):
                level = int((score / 100) + 1)
                ball_vx *= 1.2
                ball_vy *= 1.2

            ## アイテムを出現させる ##
            item_x = bx * block_width + block_width / 2
            item_y = by * block_height + block_height / 2

            num = random.randint(1, 5)
            
            if(num == 1):
                item.appearPaddleExpandItem(item_x,item_y,10,10)
            elif(num == 2):
                item.appearPaddleShrinkItem(item_x,item_y,10,10)

def viewText(screen):
    ## スコアとレベルとライフを表示するプログラムを書く ##
    font = pygame.font.Font(None, 30)
    level_text = font.render("LEVEL:" + str(level), True, (0, 0, 0))
    screen.blit(level_text, [0, 0])

    score_text = font.render("SCORE:" + str(score), True, (0, 0, 0))
    screen.blit(score_text, [0, 20])

    life_text = font.render("LIFE:" + str(life), True, (0, 0, 0))
    screen.blit(life_text, [0, 40])

def checkGameOver(screen):
    global stop
    ## ライフが0になったらゲームオーバを表示するようにする ##
    if(life <= 0):
        font = pygame.font.Font(None, 100)
        gameover_text = font.render("GAME OVER!", True, (255, 0, 0)) 
        screen.blit(gameover_text, [190,300])
        stop = True

def checkGameClear(screen):
    global stop
    ## 全部のブロックを消したらゲームクリアとする ##
    if(block_count <= 0):
        font = pygame.font.Font(None, 100)
        gameclear_text = font.render("GAME CLEAR!", True, (255, 0, 0)) 
        screen.blit(gameclear_text, [190,300])
        stop = True

def main():
    global paddle_width
    global effect
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    
    while True:
        clock.tick(60)
        screen.fill((255,255,255))

        drawBlocks(screen)
        ## ステップ7はここに書きましょう ##
        item.drawItems(pygame,screen)

        paddle_new_width = item.checkItemsCollision(screen_height,paddle_x,paddle_y,paddle_width,paddle_height)
        if(paddle_new_width > 0):
            paddle_width = paddle_new_width
            effect = True
        
        drawPaddle(screen)
        checkPaddleCollision()
        checkBlockCollision()
        moveBall()
        drawBall(screen)
        viewText(screen);
        checkGameOver(screen)
        checkGameClear(screen)
        timer()

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

if __name__ == "__main__":
    main()