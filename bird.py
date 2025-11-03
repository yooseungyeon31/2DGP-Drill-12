from pico2d import *
import game_world
import random
import game_framework

class Bird:
    image = None
    birds_list = []

    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x= random.randint(400, 1300)
        self.y= random.randint(350, 550)
        self.frame = 0
        self.face_dir = 1
        self.dir = 1
        self.speed = 200
        Bird.birds_list.append(self)

    def draw(self):
        frame_width = 183
        frame_height = 168

        frame_x = int(self.frame % 5) * frame_width
        frame_y = (2 - int(self.frame // 5)) * frame_height

        if self.face_dir == 1: #오른쪽일때
            self.image.clip_draw(frame_x, frame_y, frame_width, frame_height, self.x, self.y)
        else:
            self.image.clip_composite_draw(frame_x, frame_y, frame_width, frame_height, 0, 'h',self.x, self.y, frame_width, frame_height)


    def update(self):
        self.frame = (self.frame + 10 * game_framework.frame_time) % 15

        self.x += self.dir * self.speed * game_framework.frame_time

        #경계
        if self.x > 1500:
            for b in Bird.birds_list:
                b.dir = -1
                b.face_dir = -1
        elif self.x < 100:
            for b in Bird.birds_list:
                b.dir = 1
                b.face_dir = 1


