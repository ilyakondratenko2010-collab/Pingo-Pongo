from pygame import *
import pygame as pg

window_size = (800, 600)
win_h = 600
text_colour = (175, 175, 175)
FPS = 60

pg.mixer.init()
pg.font.init()

class GameSprite(pg.sprite.Sprite):
    def __init__ (self, pos_x, pos_y, spr_width, spr_height, step_size, image_filename):
        super().__init__()
        self.speed = step_size
        self.rect = pg.Rect(pos_x, pos_y, spr_width, spr_height)
        self.image = pg.image.load(image_filename)
        self.image = pg.transform.scale(self.image, (spr_width, spr_height))

    def draw(self, surface):
        surface.blit(self.image, (self.rect.x, self.rect.y))

class Bat(GameSprite):
    def __init__(self, pos_x, pos_y, spr_width, spr_height, step_size, image_filename):
        super().__init__(pos_x, pos_y, spr_width, spr_height,step_size, image_filename)
        self.speed = step_size
        self.keys = {
            'UP': None,
            'DOWN': None
        }

    def set_control_keys(self, key_up, key_down):
        self.keys = {
            'UP': key_up,
            'DOWN': key_down
        }

    def update(self):
        pressed_keys = pg.key.get_pressed()
        if pressed_keys[self.keys['UP']] and self.rect.y > 0:
            self.rect.y -= self.speed 
        if pressed_keys[self.keys['DOWN']] and self.rect.y < win_h - self.rect.height:
            self.rect.y += self.speed

class GameSprite(pg.sprite.Sprite):
    def __init__ (self, pos_x, pos_y, spr_width, spr_height, step_size, image_filename):
        super().__init__()
        self.speed = step_size
        self.rect = pg.Rect(pos_x, pos_y, spr_width, spr_height)
        self.image = pg.image.load(image_filename)
        self.image = pg.transform.scale(self.image, (spr_width, spr_height))

    def draw(self, surface):
        surface.blit(self.image, (self.rect.x, self.rect.y))

main_window = pg.display.set_mode(window_size)
pg.display.set_caption('Pingo Pongo')
clock = pg.time.Clock()

background_image = pg.image.load('cat_photo2.jpg')
background_image = pg.transform.scale(background_image, window_size)
main_window.blit(background_image, (0, 0))

player1 = Bat(100, 300, 50, 200, 5, 'cat_photo.jpg')
player1.set_control_keys(pg.K_w, pg.K_s)

player2 = Bat(700, 300, 50, 200, 5, 'Кот.jpg')
player2.set_control_keys(pg.K_i, pg.K_k)

is_finished = False
is_running = True
while is_running:
    events = pg.event.get()
    for event in events:
        if event.type == pg.QUIT:
            is_running = False

    if not is_finished:
        player1.update()
        player2.update()
            
    main_window.blit(background_image, (0, 0))
    player1.draw(main_window)
    player2.draw(main_window)

    pg.display.update()
    clock.tick(FPS)