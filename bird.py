from pico2d import *
import game_world
import random
import game_framework


FRAMES_PER_ACTION = 5  # 새 애니메이션 프레임 수
TIME_PER_ACTION = 0.1  # 새 날개 프레임 시간
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION

class Bird:
    image = None
    birds_list = []

    PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm

    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x= random.randint(500, 1300)
        self.y= random.randint(400, 550)
        self.frame = 0
        self.face_dir = 1
        self.dir = 1
        self.speed_mps = random.uniform(12, 16)
        self.speed_pps = self.speed_mps * Bird.PIXEL_PER_METER
        self.width = 60
        self.height = 55
        Bird.birds_list.append(self)

    def draw(self):
        frame_width = 183
        frame_height = 168

        frame_x = int(self.frame % 5) * frame_width
        frame_y = (2 - int(self.frame // 5)) * frame_height

        if self.face_dir == 1: #오른쪽일때
            self.image.clip_draw(frame_x, frame_y, frame_width, frame_height, self.x, self.y, self.width, self.height)

        else:
            self.image.clip_composite_draw(frame_x, frame_y, frame_width, frame_height, 0, 'h', self.x, self.y,
                                           self.width, self.height)


    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % FRAMES_PER_ACTION

        self.x += self.dir * self.speed_pps * game_framework.frame_time

        #경계
        if self.x > 1500:
            for b in Bird.birds_list:
                b.dir = -1
                b.face_dir = -1
        elif self.x < 100:
            for b in Bird.birds_list:
                b.dir = 1
                b.face_dir = 1


