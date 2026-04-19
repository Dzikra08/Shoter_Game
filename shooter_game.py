from pygame import*
from random import randint

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed,w = 65, h=65):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (w, h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset (self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys [K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys [K_d] and self.rect.x < 700 - 80:
            self.rect.x += self.speed
    def fire(self):
        b1 = Bullet('bullet.png', self.rect.x, self.rect.y, 5,30,30)
        bullets.add(b1) 
        

font.init()
font1 = font.Font(None,36)
font2 = font.Font(None,80)
missed = 0
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global missed
        if self.rect.y >= 500:
            self.rect.y = 0
            self.rect.x = randint(5, 700 - 5)
            missed += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()





#buat jendela game
window = display.set_mode((700,500))
display.set_caption("Shooter")
fps = time.Clock()

bg = image.load("galaxy.jpg")
background = transform.scale(bg,(700,500))

enemys = sprite.Group()
bullets = sprite.Group()
for i in range(1,6):
    e1 = Enemy("ufo.png", randint(80, 620), -40, randint(1, 5))
    enemys.add(e1)
p1 = Player("rocket.png", 700/2, 400-5, 5)


#music
#mixer.init()
#mixer.music.load("space.ogg")
#mixer.music.play()


game = True
play = True
score = 0

while game is True:
    if play == True:
    
        window.blit(background,(0,0))
        enemys.update()
        enemys.draw(window)
        bullets.draw(window)
        bullets.update()
        p1.update()
        p1.reset()
        missed_font = font1.render('missed:'+ str(missed), 1, (255,255,255))
        window.blit(missed_font,(20,30))

        score_font = font1.render('Score:'+ str(score), 1, (255,255,255))
        window.blit(score_font,(20,10))
    
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                p1.fire()
    
    if sprite.groupcollide(enemys,bullets,True,True):
        e1 = Enemy("ufo.png", randint(80, 620), -40, randint(1, 5))
        enemys.add(e1)
        score += 1
    
    if sprite.spritecollide(p1,enemys,False):
        play = False
        lose_font = font2.render("YOU LOSE",1,(255,0,0))
        window.blit(lose_font, (200,250))

    if score > 10 :
        play = False
        win_font = font2.render("YOU WIN",1,(0,255,0))
        window.blit(win_font, (250,250))

    if missed > 2 :
        play = False
        lose_font = font2.render("YOU LOSE",1,(255,0,0))
        window.blit(lose_font, (250,250))
    




    fps.tick(60)
    display.update()