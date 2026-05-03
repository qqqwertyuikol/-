#Создай собственный Шутер!

from pygame import *
from random import randint

font.init()
font1 = font.Font(None, 36)

clock = time.Clock()
FPS = 60

window = display.set_mode((700, 500))
display.set_caption('Шутер. Я люблю стрелять по нигерам')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
window.blit(background,(0, 0))

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))   


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 70:
            self.rect.x += self.speed
    def fire(self):
        keys = key.get_pressed()
        if keys[K_SPACE]:
            bullet1 = Bullet('Bullet.png', self.rect.centerx, self.rect.top, 1)
            bullets.add(bullet1)

lost = 0

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        if self.rect.y > 500:
            self.rect.x = randint(80, 620)
            self.rect.y = 0
            lost = lost + 1
            self.speed = randint(3,7)

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        global lost


        

GaySex = Player('Pidriel.png', 350, 400, 30)

nigers = sprite.Group()
for i in range(5):
    Niger = Enemy('flif.png', randint(80, 620), 0, randint(4, 7))
    nigers.add(Niger)



game = True
while game:
    window.blit(background,(0, 0))
    text_lose = font1.render('Пропущено: ' + str(lost), True, (255, 255, 255))
    window.blit(text_lose, (10, 10))
    GaySex.reset()
    GaySex.update()
    nigers.draw(window)
    nigers.update()
    #bullets.update()
    #bullets.draw(window)
    for e in event.get():
        if e.type == QUIT:
            game = False

    clock.tick(FPS)
    display.update()