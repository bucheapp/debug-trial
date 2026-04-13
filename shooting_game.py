import pygame
print("十字キーで操作\nスペースキーで弾を発射\n")

endText = "END"
end = False
viewEndTextInterval = 100
isViewEnd = False


class Counter():
    point = 0

class Ballet(list):
    def __init__(self):
        self.damage = 0
        self.isActive = False
        self.width = 5
        self.height = 8
    def ShutPlayer(self, chara_x, chara_y, power):
        self.active = True
        self.team = 0
        self.x = chara_x
        self.y = chara_y - 1
        self.speed = -5
        self.damage = power
    def ShutEnemy(self, chara_x, chara_y, power):
        self.active = True
        self.team = 1
        self.x = chara_x
        self.y = chara_y + 1
        self.speed = 4
        self.damage = power
    def Hit(self):
        self.isActive = False
        self.speed = 0


class Player:
    def __init__(self):
        self.shutInterval = 5
        self.hp = 100
        self.maxHp = 100
        self.power = 10
        self.speed = 4
        self.team = 0
        self.x = 300
        self.y = 220
        self.width = 10
        self.height  = 10
    def RecieveDamage(self, damage: int):
        self.hp -= damage

class Enemy(list):
    def __init__(self):
        self.isActive = True
        self.shutInterval = 4
        self.hp = 100
        self.maxHp = 100
        self.power = 20
        self.speed = 1
        self.dir = 1
        self.team = 1
        self.width = 20
        self.height  = 20
        self.havePoint = 50
    def RecieveDamage(self, damage: int):
        self.hp -= damage
    def Dead(self):
        self.isActive = False
        Counter.point+=100
        
def JudgeCollision(obj1, obj2):
    isHitX = False
    isHitY = False
    if obj1.x <= obj2.x + obj2.width and obj2.x <= obj1.x + obj1.width:
        isHitX = True
    if obj1.y <= obj2.y + obj2.height and obj2.y <= obj1.y + obj1.height:
        isHitY = True
    if isHitX and isHitY:
        return True
    else:
        return False

def Restart():
    global end, isViewEnd
    end = False
    isViewEnd = False
    Counter.point = 0
    player.hp = player.maxHp
    player.x = 300
    player.y = 220
    enemies.clear()
    ballets.clear()
    for i in range(6):
        enemy = Enemy()
        enemy.x = (i+3) * 60
        enemy.y = 50
        enemies.append(enemy)
        

ballets = Ballet()
player = Player()
enemies = Enemy()

#開始
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("キャラクター移動")
font1 = pygame.font.Font(None, 35)#point
font2 = pygame.font.Font(None, 50)
font3 = pygame.font.Font(None, 80)
font4 = pygame.font.Font(None, 100)#end
endBtnTextObj = font2.render(f"End", True, pygame.Color("WHITE"))
restartBtnTextObj = font2.render(f"Restart", True, pygame.Color("WHITE"))


clock = pygame.time.Clock()

#敵の配置
for i in range(6):
    enemy = Enemy()
    enemy.x = (i+3) * 60
    enemy.y = 50
    enemies.append(enemy)

#開始
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if end == False:
        keys = pygame.key.get_pressed()  # キー入力を取得
        if keys[pygame.K_LEFT]:
            player.x -= player.speed
        if keys[pygame.K_RIGHT]:
            player.x += player.speed
        if keys[pygame.K_UP] and player.y > 80:
            player.y -= player.speed
        if keys[pygame.K_DOWN]:
            player.y += player.speed
        if keys[pygame.K_SPACE]:
            if player.shutInterval <= 0:
                ballet = Ballet()
                ballet.ShutPlayer(player.x, player.y, player.power)
                ballets.append(ballet)
                player.shutInterval = 10
    else:
        mdown = pygame.mouse.get_pressed() # 現在クリックされているか
        (mx, my) = pygame.mouse.get_pos()

        if mdown[0]:  # もしmdown[0]がTrueなら（クリックされているなら）
            if restartBtn.collidepoint(mx, my):  # もし(mx, my)がボタンの範囲内にあるなら
                Restart()
            elif endBtn.collidepoint(mx, my):
                running = False

    #敵の攻撃
    if end == False:
        for enemy in enemies:
            if enemy.shutInterval <= 0:
                ballet = Ballet()
                ballet.team = enemy.team
                ballet.ShutEnemy(enemy.x, enemy.y, enemy.power)
                ballets.append(ballet)
                enemy.shutInterval = 100

    #移動
    if end == False:
        for ballet in ballets:
            ballet.y += ballet.speed
        for enemy in enemies:
            if enemy.x > 600:
                enemy.dir = -1
            if enemy.x < 10:
                enemy.dir = 1
            enemy.x += enemy.dir * enemy.speed

    #描画
    screen.fill((0, 0, 0))  # 背景を黒で塗りつぶし

    
    for enemy in enemies:
        pygame.draw.rect(screen, (100, 255, 100), (enemy.x, enemy.y-4, enemy.hp/(enemy.maxHp / enemy.width), 3))
    #オブジェクト
    pygame.draw.rect(screen, (255, 255, 255), (player.x, player.y, player.width, player.height))  # プレイヤー
    for enemy in enemies:
        pygame.draw.rect(screen, (255, 255, 255), (enemy.x, enemy.y, enemy.width, enemy.height))  # 敵
    for ballet in ballets:
        pygame.draw.rect(screen, (255, 0, 0), (ballet.x, ballet.y, ballet.width, ballet.height))  # 弾
    #UI
    pygame.draw.rect(screen, (100, 255, 100), (player.x, player.y-4, player.hp/(player.maxHp / player.width), 3))
    pointText = font1.render(f"point:{Counter.point}", True, pygame.Color("RED"))
    screen.blit(pointText, (0, 0))
    #ゲーム終了時
    if end:
        endTextObj = font4.render(endText, True, pygame.Color("RED"))
        screen.blit(endTextObj, (100, 200))
        if isViewEnd == False:
            endCount = viewEndTextInterval
            isViewEnd = True
        if endCount <= 0:
            pygame.draw.rect(screen, (255, 255, 255), (100, 110, 430, 260))
            restartBtn = pygame.draw.rect(screen, (100, 255, 100), (130, 270, 150, 80))
            endBtn = pygame.draw.rect(screen, (37, 99, 235), (340, 270, 150, 80))
            scoreTextObj = font3.render(f"Your score {Counter.point}", True, pygame.Color("BLACK"))
            screen.blit(scoreTextObj, (120, 150))
            screen.blit(restartBtnTextObj, (140, 290))
            screen.blit(endBtnTextObj, (380, 290))
        endCount-=1
    


    #当たり判定
    for i, ballet in enumerate(ballets):
        isHit = False
        if player.team != ballet.team and JudgeCollision(player, ballet):
            player.RecieveDamage(ballet.damage)
            isHit = True
        for enemy in enemies:
            if enemy.team != ballet.team and JudgeCollision(enemy, ballet):
                enemy.RecieveDamage(ballet.damage)
                isHit = True
                Counter.point+=5
        if isHit:
            ballet.Hit()
            ballets.pop(i)

    #敵の死亡判定
    for i, enemy in enumerate(enemies):
        if enemy.hp <= 0:
            enemies.pop(i)
            Counter.point += enemy.havePoint

    #終了判定
    if len(enemies) == 0:
        end = True
        endText = "You are WIN!!!"
    if player.hp <= 0:
        end = True
        endText = "Game Over..."


    player.shutInterval-=1
    for enemy in enemies:
        enemy.shutInterval-=1

    
    pygame.display.flip()  # 画面更新
    clock.tick(60)  # 60FPSで実行

pygame.quit()



    

