import pgzrun
import random

#screen
WIDTH=1200
HEIGHT=600


#clores
WHITE=(255,255,255)
BLUE=(0,0,255)
#characters
ship=Actor("yaa")
ship.pos=(WIDTH//2, HEIGHT - 60)
speed=5
score=0
#bullet and ewnemes
bullets=[]
enemies=[]
def displayScore():
    screen.draw.text(str(score), (50, 30), color=WHITE, fontsize=42)
def lives():
    screen.draw.text("Lives Remaining:  {}".format(str(life)), (800, 30), color=WHITE, fontsize=42)
for _ in range(5):
    e=Actor("yaaa.png")
    e.x= random.randint(50,WIDTH-50)
    e.y=random.randint(-300,-100)
    enemies.append(e)
    #game visule
def game_score():
    screen.draw.text("Score: " + str(score), (50,30), color=WHITE, fontsize=42)
# shout wth bullets
def on_key_down(key):
    if key== keys.SPACE:
       b= Actor('bullet') 
       b.x=ship.x
       b.y=ship.y-50
       bullets.append(b)
life= 3
game_over = False
#game loop
def update():
    global score, life, game_over
    if keyboard.left:
        ship.x-=speed
    if keyboard.right:
        ship.x += speed     
    ship.x = max(0,min(WIDTH, ship.x))
    #update bullets
    for bullet in bullets[:]:
        if bullet.y <=0:
            bullets.remove(bullets)
        else:
            bullets.y-=10
    #update enemies
    for enemy in enemies[:]:
        enemy.y += 5  #enemy speed
        # if enimy hit bottom
        if enemy.y >= HEIGHT:
            enemy.y= -100
            enemy.x =random.randint(50, WIDTH - 50)
        for bullet in bullets [:]:
            if enemy.colliderect(bullet):
                score += 100
                bullets.remove(bullet)
                enemies.remove(enemy)
                new_e=Actor("bug")
                new_e.x=random.randint(50, WIDTH - 50)
                new_e.y=random.randint(-300, -100)
                enemies.append(new_e)
                break
        if enemy.colliderect(ship):
            life=life-1
            enemy.remove(enemy)
            new_e=Actor("bug")
            new_e.x=random.randint(50, WIDTH - 50)
            new_e.y=random.randint(-300, -100)
            enemies.append(new_e)
            if life <=0:
                game_over=True
#draw
def draw():
    screen.clear()
    screen.fill(BLUE)
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH//2, HEIGHT//2), color=WHITE, fontsize=100)
        screen.draw.text("Final score{}".format(score),center=(WIDTH//2,HEIGHT//2+80),color="black",fontsize=30)
    else:
        for bullet in bullets:
            bullets.draw()
        for enemy in enemies:
            enemy.draw()
        ship.draw()
        displayScore()
        lives()
pgzrun.go()