import pygame


endText = "END"
end = False
stop = False
 


class Counter():
    point = 0

class Ballet(list):
    def __init__(self):
        self.damage = 0
        self.id = 0
        self.isActive = False
        self.width = 3
        self.height = 6
    def ShutPlayer(self, chara_x, chara_y):
        self.active = True
        self.team = 0
        self.x = chara_x
        self.y = chara_y - 1
        self.speed = -5
        self.damage = 10
    def ShutEnemy(self, chara_x, chara_y):
        self.active = True
        self.team = 1
        self.x = chara_x
        self.x = chara_y + 1
        self.speed = 5
        self.damage = 10
    def Hit(self):
        self.isActive = False
        self.speed = 0


class Player:
    def __init__(self):
        self.shutInterval = 10
        self.hp = 100
        self.team = 0
        self.x = 300
        self.y = 220
        self.width = 5
        self.height  = 5
    def RecieveDamage(self, damage: int):
        self.hp -= damage
        if self.hp <= 0:
            end = True
            endText = "GameOver..."

class Enemy(list):
    def __init__(self):
        id = -1
        self.isActive = True
        self.shutInterval = 10
        self.hp = 100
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

ballets = Ballet()
player = Player()
enemies = Enemy()

#開始
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("キャラクター移動")
font1 = pygame.font.Font(None, 35)#point
font2 = pygame.font.Font(None, 100)#end

clock = pygame.time.Clock()
for i in range(3):
    enemy = Enemy()
    enemy.id = i
    enemy.x = i * 50
    enemy.y = 50
    enemies.append(enemy)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if end == False:
        keys = pygame.key.get_pressed()  # キー入力を取得
        if keys[pygame.K_LEFT]:
            player.x -= 4
        if keys[pygame.K_RIGHT]:
            player.x += 4
        if keys[pygame.K_UP]:
            player.y -= 4
        if keys[pygame.K_DOWN]:
            player.y += 4
        if keys[pygame.K_SPACE]:
            if player.shutInterval <= 0:
                ballet = Ballet()
                ballet.ShutPlayer(player.x, player.y)
                ballets.append(ballet)
                player.shutInterval = 10

    #移動
    if end == False:
        for ballet in ballets:
            ballet.y += ballet.speed
    #描画
    screen.fill((0, 0, 0))  # 背景を黒で塗りつぶし

    pointText = font1.render(f"point:{Counter.point}", True, pygame.Color("RED"))
    screen.blit(pointText, (0, 0))
    if end:
        endText = font1.render(endText, True, pygame.Color("RED"))
        screen.blit(endText, (100, 100))

    pygame.draw.rect(screen, (255, 255, 255), (player.x, player.y, player.width, player.height))  # プレイヤー
    for enemy in enemies:
        if enemy.isActive == True:
            pygame.draw.rect(screen, (255, 255, 255), (enemy.x, enemy.y, enemy.width, enemy.height))  # 敵
    for ballet in ballets:
        pygame.draw.rect(screen, (255, 0, 0), (ballet.x, ballet.y, ballet.width, ballet.height))  # 弾

    #当たり判定
    for i, ballet in enumerate(ballets):
        isHit = False
        if player.team != ballet.team and JudgeCollision(player, ballet):
            player.RecieveDamage(ballet.damage)
            print(f"objTeam{player.team} balletTeam{ballet.team}")
            isHit = True
        for j, enemy in enumerate(enemies):
            if enemy.team != ballet.team and JudgeCollision(enemy, ballet) and enemy.isActive == True:
                print(f"objTeam{enemy.team} balletTeam{ballet.team}")
                enemy.RecieveDamage(ballet.damage)
                isHit = True
                Counter.point+=5

                #死亡判定
                if enemy.hp <= 0:
                    enemies.pop(j)
                    Counter.point += enemy.havePoint
        if isHit:
            ballet.Hit()
            ballets.pop(i)

    #勝利判定
    if len(enemies) == 0:
        end = True
        endText = "You are WIN!!!"
            


    player.shutInterval-=1

    
    pygame.display.flip()  # 画面更新
    clock.tick(60)  # 60FPSで実行

pygame.quit()



    

