from arcade import *
import arcade
from random import randint, random
from arcade.texture.transforms import FlipLeftRightTransform

# cSpell:ignore Roguelite

ROOM_SIZE = 10
DOOR_SIZE = 3
DOOR_RADIUS = (DOOR_SIZE - 1) / 2
DOORS = {
    "xy":    {"center": (5, 9), "axis": "y", "sign": 1,  "step": (0, 1)},
    "x-y":   {"center": (0, 5), "axis": "x", "sign": -1, "step": (-1, 0)},
    "-xy":   {"center": (9, 5), "axis": "x", "sign": 1,  "step": (1, 0)},
    "-x-y":  {"center": (5, 0), "axis": "y", "sign": -1, "step": (0, -1)},
}

class Game(Window):
    

    def __init__(self):
        self.rooms = {
            "def": [
                                                                                        ["ft1", (9,9)],
                                                                                ["ft1", (9,8)], ["ft1", (8,9)],
                                                                        ["ft1", (9,7)], ["ft1", (8,8)], ["ft1", (7,9)],
                                                                ["ft1", (9,6)], ["ft1", (8,7)], ["ft1", (7,8)], ["ft1", (6,9)],
                                                        ["ft1", (9,5)], ["ft1", (8,6)], ["ft1", (7,7)], ["ft1", (6,8)], ["ft1", (5,9)],
                                                ["ft1", (9,4)], ["ft1", (8,5)], ["ft1", (7,6)], ["ft1", (6,7)], ["ft1", (5,8)], ["ft1", (4,9)],
                                        ["ft1", (9,3)], ["ft1", (8,4)], ["ft1", (7,5)], ["ft1", (6,6)], ["ft1", (5,7)], ["ft1", (4,8)], ["ft1", (3,9)],
                                ["ft1", (9,2)], ["ft1", (8,3)], ["ft1", (7,4)], ["ft1", (6,5)], ["ft1", (5,6)], ["ft1", (4,7)], ["ft1", (3,8)], ["ft1", (2,9)],
                        ["ft1", (9,1)], ["ft1", (8,2)], ["ft1", (7,3)], ["ft1", (6,4)], ["ft1", (5,5)], ["ft1", (4,6)], ["ft1", (3,7)], ["ft1", (2,8)], ["ft1", (1,9)],
                ["ft1", (9,0)], ["ft1", (8,1)], ["ft1", (7,2)], ["ft1", (6,3)], ["ft1", (5,4)], ["ft1", (4,5)], ["ft1", (3,6)], ["ft1", (2,7)], ["ft1", (1,8)], ["ft1", (0,9)],
                        ["ft1", (8,0)], ["ft1", (7,1)], ["ft1", (6,2)], ["ft1", (5,3)], ["ft1", (4,4)], ["ft1", (3,5)], ["ft1", (2,6)], ["ft1", (1,7)], ["ft1", (0,8)],
                                ["ft1", (7,0)], ["ft1", (6,1)], ["ft1", (5,2)], ["ft1", (4,3)], ["ft1", (3,4)], ["ft1", (2,5)], ["ft1", (1,6)], ["ft1", (0,7)],
                                        ["ft1", (6,0)], ["ft1", (5,1)], ["ft1", (4,2)], ["ft1", (3,3)], ["ft1", (2,4)], ["ft1", (1,5)], ["ft1", (0,6)],
                                                ["ft1", (5,0)], ["ft1", (4,1)], ["ft1", (3,2)], ["ft1", (2,3)], ["ft1", (1,4)], ["ft1", (0,5)],
                                                        ["ft1", (4,0)], ["ft1", (3,1)], ["ft1", (2,2)], ["ft1", (1,3)], ["ft1", (0,4)],
                                                                ["ft1", (3,0)], ["ft1", (2,1)], ["ft1", (1,2)], ["ft1", (0,3)],
                                                                        ["ft1", (2,0)], ["ft1", (1,1)], ["ft1", (0,2)],
                                                                                ["ft1", (1,0)], ["ft1", (0,1)],
                                                                                        ["ft1", (0,0)]
            ],
            "waiting": [
                                                                                        ["ft2", (9,9)],
                                                                                ["ft2", (9,8)], ["ft2", (8,9)],
                                                                        ["ft2", (9,7)], ["ft2", (8,8)], ["ft2", (7,9)],
                                                                ["ft2", (9,6)], ["ft2", (8,7)], ["ft2", (7,8)], ["ft2", (6,9)],
                                                        ["ft2", (9,5)], ["ft2", (8,6)], ["ft2", (7,7)], ["ft2", (6,8)], ["ft2", (5,9)],
                                                ["ft2", (9,4)], ["ft2", (8,5)], ["ft2", (7,6)], ["ft2", (6,7)], ["ft2", (5,8)], ["ft2", (4,9)],
                                        ["ft2", (9,3)], ["ft2", (8,4)], ["ft2", (7,5)], ["ft2", (6,6)], ["ft2", (5,7)], ["ft2", (4,8)], ["ft2", (3,9)],
                                ["ft2", (9,2)], ["ft2", (8,3)], ["ft2", (7,4)], ["ft2", (6,5)], ["ft2", (5,6)], ["ft2", (4,7)], ["ft2", (3,8)], ["ft2", (2,9)],
                        ["ft2", (9,1)], ["ft2", (8,2)], ["ft2", (7,3)], ["ft2", (6,4)], ["ft2", (5,5)], ["ft2", (4,6)], ["ft2", (3,7)], ["ft2", (2,8)], ["ft2", (1,9)],
                ["ft2", (9,0)], ["ft2", (8,1)], ["ft2", (7,2)], ["ft2", (6,3)], ["ft2", (5,4)], ["ft2", (4,5)], ["ft2", (3,6)], ["ft2", (2,7)], ["ft2", (1,8)], ["ft2", (0,9)],
                        ["ft2", (8,0)], ["ft2", (7,1)], ["ft2", (6,2)], ["ft2", (5,3)], ["ft2", (4,4)], ["ft2", (3,5)], ["ft2", (2,6)], ["ft2", (1,7)], ["ft2", (0,8)],
                                ["ft2", (7,0)], ["ft2", (6,1)], ["ft2", (5,2)], ["ft2", (4,3)], ["ft2", (3,4)], ["ft2", (2,5)], ["ft2", (1,6)], ["ft2", (0,7)],
                                        ["ft2", (6,0)], ["ft2", (5,1)], ["ft2", (4,2)], ["ft2", (3,3)], ["ft2", (2,4)], ["ft2", (1,5)], ["ft2", (0,6)],
                                                ["ft2", (5,0)], ["ft2", (4,1)], ["ft2", (3,2)], ["ft2", (2,3)], ["ft2", (1,4)], ["ft2", (0,5)],
                                                        ["ft2", (4,0)], ["ft2", (3,1)], ["ft2", (2,2)], ["ft2", (1,3)], ["ft2", (0,4)],
                                                                ["ft2", (3,0)], ["ft2", (2,1)], ["ft2", (1,2)], ["ft2", (0,3)],
                                                                        ["ft2", (2,0)], ["ft2", (1,1)], ["ft2", (0,2)],
                                                                                ["ft2", (1,0)], ["ft2", (0,1)],
                                                                                        ["ft2", (0,0)]
            ]
        }

        self.objects = {
            "def": [
                                                                                        ["M1D", (9.5,9)],["M1L", (9,9.5)],
                                                                                ["M1D", (9.5,8)], ["M1L", (8,9.5)],
                                                                        ["M1D", (9.5,7)], [False, (8,8)], ["M1L", (7,9.5)],
                                                                ["M1D", (9.5,6)], [False, (8,7)], [False, (7,8)], ["M1L", (6,9.5)],
                                                        [False, (9.5,5)], [False, (8,6)], [False, (7,7)], [False, (6,8)], [False, (5,9.5)],
                                                [False, (9.5,4)], [False, (8,5)], [False, (7,6)], [False, (6,7)], [False, (5,8)], [False, (4,9.5)],
                                        ["M1D", (9.5,3)], [False, (8,4)], [False, (7,5)], [False, (6,6)], [False, (5,7)], [False, (4,8)], ["M1L", (3,9.5)],
                                ["M1D", (9.5,2)], [False, (8,3)], [False, (7,4)], [False, (6,5)], [False, (5,6)], [False, (4,7)], [False, (3,8)], ["M1L", (2,9.5)],
                        ["M1D", (9.5,1)], [False, (8,2)], [False, (7,3)], [False, (6,4)], [False, (5,5)], [False, (4,6)], [False, (3,7)], [False, (2,8)], ["M1L", (1,9.5)],
                ["M1D", (9.5,0)], [False, (8,1)], [False, (7,2)], [False, (6,3)], [False, (5,4)], [False, (4,5)], [False, (3,6)], [False, (2,7)], [False, (1,8)], ["M1L", (0,9.5)],
                        [False, (8,0)], [False, (7,1)], [False, (6,2)], [False, (5,3)], [False, (4,4)], [False, (3,5)], [False, (2,6)], [False, (1,7)], [False, (0,8)],
                                [False, (7,0)], [False, (6,1)], [False, (5,2)], [False, (4,3)], [False, (3,4)], [False, (2,5)], [False, (1,6)], [False, (0,7)],
                                        [False, (6,0)], [False, (5,1)], [False, (4,2)], [False, (3,3)], [False, (2,4)], [False, (1,5)], [False, (0,6)],
                                                [False, (5,0)], [False, (4,1)], [False, (3,2)], [False, (2,3)], [False, (1,4)], [False, (0,5)],
                                                        [False, (4,0)], [False, (3,1)], [False, (2,2)], [False, (1,3)], [False, (0,4)],
                                                                [False, (3,0)], [False, (2,1)], [False, (1,2)], [False, (0,3)],
                                                                        [False, (2,0)], [False, (1,1)], [False, (0,2)],
                                                                                [False, (1,0)], [False, (0,1)],
                                                                                        [False, (0,0)]
            ],
            "waiting": [
                                                                                        [False, (9,9)],
                                                                                [False, (9,8)], [False, (8,9)],
                                                                        [False, (9,7)], [False, (8,8)], [False, (7,9)],
                                                                [False, (9,6)], [False, (8,7)], [False, (7,8)], [False, (6,9)],
                                                        [False, (9,5)], [False, (8,6)], [False, (7,7)], [False, (6,8)], [False, (5,9)],
                                                [False, (9,4)], [False, (8,5)], [False, (7,6)], [False, (6,7)], [False, (5,8)], [False, (4,9)],
                                        [False, (9,3)], [False, (8,4)], [False, (7,5)], [False, (6,6)], [False, (5,7)], [False, (4,8)], [False, (3,9)],
                                [False, (9,2)], [False, (8,3)], [False, (7,4)], [False, (6,5)], [False, (5,6)], [False, (4,7)], [False, (3,8)], [False, (2,9)],
                        [False, (9,1)], [False, (8,2)], [False, (7,3)], [False, (6,4)], [False, (5,5)], [False, (4,6)], [False, (3,7)], [False, (2,8)], [False, (1,9)],
                [False, (9,0)], [False, (8,1)], [False, (7,2)], [False, (6,3)], [False, (5,4)], [False, (4,5)], [False, (3,6)], [False, (2,7)], [False, (1,8)], [False, (0,9)],
                        [False, (8,0)], [False, (7,1)], [False, (6,2)], [False, (5,3)], [False, (4,4)], [False, (3,5)], [False, (2,6)], [False, (1,7)], [False, (0,8)],
                                [False, (7,0)], [False, (6,1)], [False, (5,2)], [False, (4,3)], [False, (3,4)], [False, (2,5)], [False, (1,6)], [False, (0,7)],
                                        [False, (6,0)], [False, (5,1)], [False, (4,2)], [False, (3,3)], [False, (2,4)], [False, (1,5)], [False, (0,6)],
                                                [False, (5,0)], [False, (4,1)], [False, (3,2)], [False, (2,3)], [False, (1,4)], [False, (0,5)],
                                                        [False, (4,0)], [False, (3,1)], [False, (2,2)], [False, (1,3)], [False, (0,4)],
                                                                [False, (3,0)], [False, (2,1)], [False, (1,2)], [False, (0,3)],
                                                                        [False, (2,0)], [False, (1,1)], [False, (0,2)],
                                                                                [False, (1,0)], [False, (0,1)],
                                                                                        [False, (0,0)]
            ]
        }

        super().__init__(400, 300, "Hospital Roguelite", resizable=True)
        sheet = load_spritesheet("pixilart/TileSet.png")
        self.w = 40
        self.h = 19
        self.tiles = {
            "width": 40,
            "height": 19,
            "ft1": [sheet.get_texture(LBWH(80, 0, 40, 19)),sheet.get_texture(LBWH(80, self.h*1, 40, 19)),sheet.get_texture(LBWH(80, self.h*2, 40, 19)), sheet.get_texture(LBWH(80, self.h*3, 40, 19)), sheet.get_texture(LBWH(80, self.h*4, 40, 19)),sheet.get_texture(LBWH(80, self.h*5, 40, 19)),sheet.get_texture(LBWH(80, self.h*6, 40, 19)), sheet.get_texture(LBWH(80, self.h*7, 40, 19)), sheet.get_texture(LBWH(80, self.h*8, 40, 19))],
            "ft2": [sheet.get_texture(LBWH(0, 0, 40, 19)),sheet.get_texture(LBWH(40, self.h*1, 40, 19)),sheet.get_texture(LBWH(40, self.h*2, 40, 19)), sheet.get_texture(LBWH(40, self.h*3, 40, 19)), sheet.get_texture(LBWH(40, self.h*4, 40, 19)),sheet.get_texture(LBWH(40, self.h*5, 40, 19)),sheet.get_texture(LBWH(40, self.h*6, 40, 19)), sheet.get_texture(LBWH(40, self.h*7, 40, 19)), sheet.get_texture(LBWH(40, self.h*8, 40, 19))]
        }
        self.objects_textures = {
            "width": 20,
            "height": 57,
            "M1D": [sheet.get_texture(LBWH(220,0,20,57)),sheet.get_texture(LBWH(220,57,20,57)),sheet.get_texture(LBWH(220,114,20,57))],
            "M1L": [sheet.get_texture(LBWH(200,0,20,57)),sheet.get_texture(LBWH(200,57,20,57)),sheet.get_texture(LBWH(200,114,20,57))]
        }

        self.player = Player()
        self.moveLeft = False
        self.moveRight = False
        self.moveUp = False
        self.moveDown = False

        self.map = Map()
        self.map.buildLevel()
        self.currentRoomPosition = (3, 3)

        self.roomTiles = {}
        default_template = self.rooms["def"]
        default_Obj = self.objects["def"]

        for room_type, position in self.map.levelMap:
            template = self.rooms.get(room_type, default_template)
            templateObj = self.objects.get(room_type, default_Obj)
            room_tiles = []

            for texture_name, (x, y) in template:
                texture = self.tiles[texture_name][randint(0, 8)]
                if randint(0, 1) == 0:
                    texture = texture.transform(FlipLeftRightTransform)
                w = 40
                h = 19
                room_tiles.append([texture, (x, y), (w, h)])

            for object_name, (x, y) in templateObj:
                if object_name == False:
                    continue
                texture = self.objects_textures[object_name][randint(0,2)]
                w = 20
                h = 57
                y += 1.25
                x += 1.25
                room_tiles.append([texture, (x, y), (w, h)])

            room_tiles.sort(
                key=lambda tile: (tile[1][0] + tile[1][1]) / 2,
                reverse=True,
            )
            self.roomTiles[position] = room_tiles

        self.camera = arcade.Camera2D()

        world_x = self.currentRoomPosition[0] * ROOM_SIZE + self.player.x
        world_y = self.currentRoomPosition[1] * ROOM_SIZE + self.player.y
        self.camera.position = (
            (-world_x + world_y) * self.w / 2,
            (world_x + world_y) * self.h / 2,
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.W:
            self.moveUp = True
        elif key == arcade.key.S:
            self.moveDown = True
        elif key == arcade.key.A:
            self.moveLeft = True
        elif key == arcade.key.D:
            self.moveRight = True

    def on_key_release(self, key, modifiers):
        if key == arcade.key.W:
            self.moveUp = False
        elif key == arcade.key.S:
            self.moveDown = False
        elif key == arcade.key.A:
            self.moveLeft = False
        elif key == arcade.key.D:
            self.moveRight = False

    def on_update(self, delta_time):
        dx = 0
        dy = 0

        if self.moveUp:
            dx += 1
            dy += 1
        if self.moveDown:
            dx -= 1
            dy -= 1
        if self.moveLeft:
            dx += 1
            dy -= 1
        if self.moveRight:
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
        
        self.player.move(dx, dy, delta_time)
        self._try_room_transition(dx, dy)

        room_x, room_y = self.currentRoomPosition
        world_x = room_x * ROOM_SIZE + self.player.x
        world_y = room_y * ROOM_SIZE + self.player.y

        target_x = (-world_x + world_y) * self.w / 2
        target_y = (world_x + world_y) * self.h / 2

        smoothing = 1 - pow(0.001, delta_time)
        current_x, current_y = self.camera.position

        self.camera.position = (
            current_x + (target_x - current_x) * smoothing,
            current_y + (target_y - current_y) * smoothing,
        )

    def on_draw(self):
        self.clear()
        self.camera.use()

        rooms_to_draw = sorted(
            self.map.levelMap,
            key=lambda room: room[1][0] + room[1][1],
            reverse=True,
        )

        for _, (room_x, room_y) in rooms_to_draw:
            position = (room_x, room_y)
            self.draw_room(
                position,
                room_x * ROOM_SIZE,
                room_y * ROOM_SIZE,
            )

        room_x, room_y = self.currentRoomPosition
        world_x = room_x * ROOM_SIZE + self.player.x
        world_y = room_y * ROOM_SIZE + self.player.y

        screen_x = (-world_x + world_y) * self.w / 2
        screen_y = (world_x + world_y) * self.h / 2

        draw_texture_rect(
            self.player.texture,
            XYWH(screen_x, screen_y - self.h / 2, 24, 33),
            pixelated=True,
        )

    def on_resize(self, width, height):
        super().on_resize(width, height)
        self.camera.match_window()
        self.camera.zoom = min(width / 400, height / 300)

    def draw_room(self, room_position, offset_x, offset_y):
        camera_x, camera_y = self.camera.position

        for tile, (x, y), (w, h) in self.roomTiles[room_position]:
            x += offset_x
            y += offset_y

            screenX = (-x + y) * self.w / 2
            screenY = (x + y) * self.h / 2

            if (
                abs(screenX + self.w / 2 - camera_x)
                > self.width / (2 * self.camera.zoom) + w / 2 + w
                or abs(screenY - camera_y)
                > self.height / (2 * self.camera.zoom) + h / 2 + h
            ):
                continue

            draw_texture_rect(
                tile,
                XYWH(screenX, screenY - self.h / 2, w, h),
                pixelated=True,
            )

    def _room_exists(self, position):
        return any(
            room_position == position
            for _, room_position in self.map.levelMap
        )

    def _try_room_transition(self, dx, dy):
        player = self.player
        room_x, room_y = self.currentRoomPosition

        for door in DOORS.values():
            center_x, center_y = door["center"]

            if (
                abs(player.x - center_x) > DOOR_RADIUS
                or abs(player.y - center_y) > DOOR_RADIUS
            ):
                continue

            axis = door["axis"]
            sign = door["sign"]

            if axis == "x":
                crossed_edge = (
                    player.x >= ROOM_SIZE if sign > 0 else player.x <= 0.5
                )
                moving_through = dx * sign > 0
            else:
                crossed_edge = (
                    player.y >= ROOM_SIZE if sign > 0 else player.y <= 0.5
                )
                moving_through = dy * sign > 0

            if not crossed_edge or not moving_through:
                continue

            step_x, step_y = door["step"]
            destination = (room_x + step_x, room_y + step_y)

            if not self._room_exists(destination):
                return

            self.currentRoomPosition = destination

            entry_position = 0 if sign > 0 else ROOM_SIZE
            setattr(player, axis, entry_position)
            return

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
        self.x = 5
        self.y = 5
        self.speed = 3.0
        self.texture = load_texture("pixilart/tempPlayer.png")

    def move(self, dx, dy, delta_time):
        self.x = max(0.5, min(10, self.x + dx * self.speed * delta_time))
        self.y = max(0.5, min(10, self.y + dy * self.speed * delta_time))



if __name__ == "__main__":
    Game()
    run()