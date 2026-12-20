from arcade import *
import arcade
from random import randint, uniform, random

# cSpell:ignore Roguelite

ROOM_SIZE = 20
DOOR_SIZE = 3
DOOR_RADIUS = (DOOR_SIZE - 1) / 2
DOORS = {
    "xy":    {"center": (10, 19), "axis": "y", "sign": 1,  "step": (0, 1)},
    "x-y":   {"center": (0, 10), "axis": "x", "sign": -1, "step": (-1, 0)},
    "-xy":   {"center": (19, 10), "axis": "x", "sign": 1,  "step": (1, 0)},
    "-x-y":  {"center": (10, 0), "axis": "y", "sign": -1, "step": (0, -1)},
}



class Map:
    """
    The map setup handling class.
    """

    def __init__(self, difficulty=1):
        self.rooms = [
            "def", # Default room
            "ele", # Elevator room
            "key", # Key room
            "waiting", # Waiting room
        ]
        self.levelMap = []
        self.curLevel = 1
        self.difficulty = difficulty

    def buildLevel(self):
        """Chooses which rooms are where according to the current level"""
        self.levelMap = [
                                                                [False, (6,6)],
                                                        [False, (6,5)], [False, (5,6)],
                                                [False, (6,4)], [False, (5,5)], [False, (4,6)],
                                        [False, (6,3)], [False, (5,4)], [False, (4,5)], [False, (3,6)],
                                [False, (6,2)], [False, (5,3)], [False, (4,4)], [False, (3,5)], [False, (2,6)],
                        [False, (6,1)], [False, (5,2)], [False, (4,3)], [False, (3,4)], [False, (2,5)], [False, (1,6)],
                [False, (6,0)], [False, (5,1)], [False, (4,2)],                 [False, (2,4)], [False, (1,5)], [False, (0,6)],
                        [False, (5,0)], [False, (4,1)], [False, (3,2)], [False, (2,3)], [False, (1,4)], [False, (0,5)],
                                [False, (4,0)], [False, (3,1)], [False, (2,2)], [False, (1,3)], [False, (0,4)],
                                        [False, (3,0)], [False, (2,1)], [False, (1,2)], [False, (0,3)],
                                                [False, (2,0)], [False, (1,1)], [False, (0,2)],
                                                        [False, (1,0)], [False, (0,1)],
                                                                [False, (0,0)],
                ["ele", (3,3)]
        ]

        self.levelMap[randint(0,47)][0] = "key"
        for room in self.levelMap:
            if room[0] == False:
                if random() < 0.5:
                    room[0] = "def"
                else:
                    room[0] = "waiting"



class Player:
    """
    The player handling class.
    """

    def __init__(self):
        self.x = 10
        self.y = 10
        self.speed = 3.0
        self.texture = [[],[],[],[],[],[],[],[]]
        self.textureDir = 7
        self.texturePos = 3
        self.textureChange = 0.10

    def move(self, dx, dy, delta_time):
        if dx == 0 and dy == 0:
            self.texturePos = 3
            self.textureChange = 0.10
        else:
            self.textureChange += delta_time
        if self.textureChange >= 0.15:
            self.texturePos += 1
            self.textureChange = 0
            if self.texturePos == 4:
                self.texturePos = 0
        self.x = max(0.5, min(ROOM_SIZE, self.x + dx * self.speed * delta_time))
        self.y = max(0.5, min(ROOM_SIZE, self.y + dy * self.speed * delta_time))

    def animation(self):
        return self.texture[self.textureDir][self.texturePos]

    @staticmethod
    def on_key_press(self, key, modifiers):
        if key == arcade.key.W:
            self.moveUp = True
        elif key == arcade.key.S:
            self.moveDown = True
        elif key == arcade.key.A:
            self.moveLeft = True
        elif key == arcade.key.D:
            self.moveRight = True

    @staticmethod
    def on_key_release(self, key, modifiers):
        if key == arcade.key.W:
            self.moveUp = False
        elif key == arcade.key.S:
            self.moveDown = False
        elif key == arcade.key.A:
            self.moveLeft = False
        elif key == arcade.key.D:
            self.moveRight = False



class Enemy:
    """
    The enemy handling class.
    """

    def __init__(self, room_x, room_y):
        self.x = uniform(0,19)
        self.y = uniform(0,19)
        self.speed = uniform(2,2.9)
        self.texture = load_texture("pixilart/tempEnemy.png")
        self.object = self.createEnemy(room_x, room_y)

    def move(self, player, delta_time):
        dx = 0
        dy = 0
        if self.x < player.x+0.5 and self.y < player.y+0.5:
            dx += 1
            dy += 1
        if self.x > player.x-0.5 and self.y > player.y-0.5:
            dx -= 1
            dy -= 1
        if self.x < player.x+0.5 and self.y > player.y-0.5:
            dx += 1
            dy -= 1
        if self.x > player.x-0.5 and self.y < player.y+0.5:
            dx -= 1
            dy += 1
        if dx >= 2:
            dx = 1.41
        if dx <= -2:
            dx = -1.41
        if dy >= 2:
            dy = 1.41
        if dy <= -2:
            dy = -1.41
        self.x = max(0.5, min(ROOM_SIZE, self.x + dx * self.speed * delta_time))
        self.y = max(0.5, min(ROOM_SIZE, self.y + dy * self.speed * delta_time))

    def createEnemy(self, room_x, room_y):
        enemy = arcade.Sprite(
            self.texture,
            scale = 1.2,
            center_x = ((self.x+room_x*20)-(self.y+room_y*20))*20,
            center_y = ((self.x+room_x*20)+(self.y+room_y*20))*10 + 20
        )
        return enemy