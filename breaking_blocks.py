import pygame
from pygame.locals import *
import sys

screen_width = 800
screen_height = 600

# ボールの設定
ball_width = 20
ball_height = 20
ball_size = 8
ball_x = (screen_width / 2) - ball_size
ball_y = (screen_height / 2) - ball_size

## ボールの速度を調整する ##
ball_speed = 0.1
ball_vx = ball_speed
ball_vy = -ball_speed

# ゲームの設定
# ゲームの設定の調節
level = 1
score = 0
life = 3
stop = False

# パドルの設定
paddle_width = 150
paddle_height = 8
paddle_x = (screen_width - paddle_width) / 2
paddle_y = screen_height - 100

# ブロックの設定
block_matrix = [[0 for _ in range(25)] for _ in range(5)]
block_count = 25 * 5
block_width = screen_width / len(block_matrix[0])
block_height = 30

def drawBlocks(screen):
    for i in range(0,len(block_matrix)):
        for j in range(0,len(block_matrix[0])):
            if(block_matrix[i][j] == 0):
                pygame.draw.rect(screen, (255,0,255), Rect(
                    block_width * j,
                    block_height * i,
                    block_width,
                    block_height
                ), 1)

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

    if(ball_x <= 0):
        ball_x = 0
        ball_vx = -ball_vx

    if(ball_x >= screen_width - ball_size):
        ball_x = screen_width - ball_size
        ball_vx = - ball_vx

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
                ball_vy = -ball_vy
                ball_vx = ball_vx

def checkBlockCollision():
    global ball_vy
    global ball_vx
    global score
    global block_count
    global level

    bx = int(ball_x / block_width)
    by = int(ball_y / block_height)

    if 0 <= by < len(block_matrix) and 0 <= bx < len(block_matrix[0]):
        if block_matrix[by][bx] == 0:
            block_matrix[by][bx] = 1
            ball_vy = -ball_vy
            block_count -= 1
            score += 10

            ## スコアによってレベルを変える ##
            if(level < int((score / 100) + 1)):
                level = int((score / 100) + 1)
                ball_vx += 0.1
                ball_vy += 0.1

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
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    
    while True:
        screen.fill((255,255,255))

        drawBlocks(screen)
        drawPaddle(screen)
        checkPaddleCollision()
        checkBlockCollision()
        moveBall()
        drawBall(screen)
        viewText(screen);
        checkGameOver(screen)
        checkGameClear(screen)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

if __name__ == "__main__":
    main()