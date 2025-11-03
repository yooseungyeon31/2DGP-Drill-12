from pico2d import *
import game_world
import game_framework

class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = 400, 500
        self.frame = 0
        self.face_dir = 1
        self.dir = 1





    def draw(self):
       pass

    def update(self):

        pass