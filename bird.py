from pico2d import *
import game_world
import game_framework

class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = 800, 500
        self.frame = 0
        self.face_dir = 1
        self.dir = 1

    def draw(self):
        frame_width = 183
        frame_height = 168

        frame_x = int(self.frame % 5) * frame_width
        frame_y = (2 - int(self.frame // 5)) * frame_height
        self.image.clip_draw(frame_x, frame_y, frame_width, frame_height, self.x, self.y)

    def update(self):
        self.frame = (self.frame + 1) % 15
