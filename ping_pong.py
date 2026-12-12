from pygame import *
from random import randint
import time as tm


init()

class GameSprite(sprite.Sprite):
    def __init__(self, obj_image, x, y, width, height, speed):
        super().__init__()
        self.image = transform.scale(image.load(obj_image), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player1(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y >= 15:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y <= 365:
            self.rect.y += self.speed

class Player2(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y >= 15:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y <= 365:
            self.rect.y += self.speed

class Ball(sprite.Sprite):
    def __init__(self, obj_image, x, y, width, height, speed_x, speed_y):
        super().__init__()
        self.image = transform.scale(image.load(obj_image), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed_x = speed_x
        if self.speed_x == 0:
            self.speed_x = 5
        self.speed_y = speed_y
        if self.speed_y == 0:
            self.speed_y = 5

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.y < 0 or self.rect.y > 440:
            self.speed_y *= -1
        

window = display.set_mode((700, 500))
display.set_caption('Пинг-понг')
background = transform.scale(image.load("sky.jpg"), (700, 500))
racket1 = Player1('racket.png', 40, 200, 20, 125, 6)
racket2 = Player2('racket.png', 640, 200, 20, 125, 6)
players = sprite.Group()
players.add(racket1)
players.add(racket2)
ball = Ball('ball.png', 320, 220, 60, 60, 5 * randint(-1, 1), 5 * randint(-1, 1))

scorecount1 = 0
scorecount2 = 0

mixer.music.load('background.ogg')
mixer.music.set_volume(0.05)
mixer.music.play()
kick = mixer.Sound('kick.ogg')

game = True
finish = False
clock = time.Clock()
fps = 60
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_r:
                scorecount1 = 0
                scorecount2 = 0
                racket1.rect.y = 200
                racket2.rect.y = 200
                ball.kill()
                ball = Ball('ball.png', 320, 220, 60, 60, 5 * randint(-1, 1), 5 * randint(-1, 1))
                tm.sleep(1)
                finish = False

    if finish != True:
        window.blit(background, (0, 0))
        racket1.update()
        racket1.reset()
        racket2.update()
        racket2.reset()
        ball.update()
        ball.reset()

        score1 = font.SysFont('verdana', 40).render(f'{scorecount1}', True, (255, 255, 255))
        score2 = font.SysFont('verdana', 40).render(f'{scorecount2}', True, (255, 255, 255))
        window.blit(score1, (40, 40))
        window.blit(score2, (640, 40))

        ballcollide = sprite.spritecollide(ball, players, False)

        if ballcollide:
            ball.speed_x *= -1
            kick.play()
            if ball.rect.x < 350:
                ball.rect.x = 61
                ball.speed_x += 0.1
            elif ball.rect.x > 350:
                ball.rect.x = 579
                ball.speed_x -= 1
            if ball.speed_y < 0:
                ball.speed_y -= 0.1
            elif ball.speed_y > 0:
                ball.speed_y += 0.1
        
        if ball.rect.x > 700:
            ball.kill()
            scorecount1 += 1
            racket1.rect.y = 200
            racket2.rect.y = 200
            ball = Ball('ball.png', 320, 220, 60, 60, 5 * randint(-1, 1), 5 * randint(-1, 1))
            tm.sleep(1)

        if ball.rect.x < -60:
            ball.kill()
            scorecount2 += 1
            racket1.rect.y = 200
            racket2.rect.y = 200
            ball = Ball('ball.png', 320, 220, 60, 60, 5 * randint(-1, 1), 5 * randint(-1, 1))
            tm.sleep(1)

        if scorecount1 == 5:
            win = font.SysFont("verdana", 40).render('Игрок 1 побеждает!', True, (255, 255, 255))
            window.blit(win, (160, 250))
            finish = True

        if scorecount2 == 5:
            win = font.SysFont("verdana", 40).render('Игрок 2 побеждает!', True, (255, 255, 255))
            window.blit(win, (150, 250))
            finish = True

    clock.tick(fps)
    display.update()