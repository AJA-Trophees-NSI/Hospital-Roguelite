from arcade import *
import arcade
from random import randint, random
from arcade.texture.transforms import FlipLeftRightTransform

from Classes import Map, Player, Enemy
from Rendering import Rendering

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



class Game(Window):
    

    def __init__(self):
        self.rooms = {
            "def": {
                "FloorTile": "ft1",
                "WallTile": "w1",
                "Objects": [
                #                                                                         [False, (9,9)],
                #                                                                 [False, (9,8)], ["obj", (8,9)],
                #                                                         [False, (9,7)], [False, (8,8)], [False, (7,9)],
                #                                                 [False, (9,6)], [False, (8,7)], [False, (7,8)], [False, (6,9)],
                #                                         [False, (9,5)], [False, (8,6)], [False, (7,7)], [False, (6,8)], [False, (5,9)],
                #                                 [False, (9,4)], [False, (8,5)], ["obj", (7,6)], [False, (6,7)], [False, (5,8)], [False, (4,9)],
                #                         [False, (9,3)], [False, (8,4)], [False, (7,5)], [False, (6,6)], [False, (5,7)], [False, (4,8)], [False, (3,9)],
                #                 [False, (9,2)], [False, (8,3)], [False, (7,4)], [False, (6,5)], [False, (5,6)], [False, (4,7)], [False, (3,8)], [False, (2,9)],
                #         [False, (9,1)], [False, (8,2)], [False, (7,3)], [False, (6,4)], [False, (5,5)], [False, (4,6)], [False, (3,7)], [False, (2,8)], [False, (1,9)],
                # [False, (9,0)], [False, (8,1)], [False, (7,2)], [False, (6,3)], [False, (5,4)], [False, (4,5)], [False, (3,6)], [False, (2,7)], [False, (1,8)], [False, (0,9)],
                #         [False, (8,0)], [False, (7,1)], [False, (6,2)], [False, (5,3)], [False, (4,4)], [False, (3,5)], [False, (2,6)], [False, (1,7)], [False, (0,8)],
                #                 [False, (7,0)], [False, (6,1)], [False, (5,2)], [False, (4,3)], [False, (3,4)], [False, (2,5)], [False, (1,6)], [False, (0,7)],
                #                         [False, (6,0)], [False, (5,1)], [False, (4,2)], [False, (3,3)], [False, (2,4)], [False, (1,5)], [False, (0,6)],
                #                                 [False, (5,0)], [False, (4,1)], [False, (3,2)], [False, (2,3)], [False, (1,4)], [False, (0,5)],
                #                                         [False, (4,0)], [False, (3,1)], [False, (2,2)], [False, (1,3)], [False, (0,4)],
                #                                                 [False, (3,0)], [False, (2,1)], [False, (1,2)], [False, (0,3)],
                #                                                         [False, (2,0)], [False, (1,1)], [False, (0,2)],
                #                                                                 [False, (1,0)], [False, (0,1)],
                #                                                                         [False, (0,0)]
                ]
            },
            "waiting": {
                "FloorTile": "ft2",
                "WallTile": "w2",
                "Objects":[["obj", (9,9)],["obj", (8,9)]]
            },
            "key": {
                "FloorTile": "ft2",
                "WallTile": "w5",
                "Objects":[]
            },
            "ele": {
                "FloorTile": "ft2",
                "WallTile": "w3",
                "Objects":[]
            }
        }

        super().__init__(400, 300, "Hospital Roguelite", resizable=True)
        sheet = load_spritesheet("pixilart/SpriteSheetV1.03.png")
        self.w = 40
        self.h = 20
        self.batch_walls = [[arcade.SpriteList() for x in range(7)] for y in range(7)]
        self.batch_floors = [[arcade.SpriteList() for x in range(7)] for y in range(7)]
        self.tiles = {
            "ft1": {
                "width": 40,
                "height": 19,
                "texture": [sheet.get_texture(LBWH(80, 0, 40, 19)),sheet.get_texture(LBWH(80, 19, 40, 19)),sheet.get_texture(LBWH(80, 19*2, 40, 19)), sheet.get_texture(LBWH(80, 19*3, 40, 19)), sheet.get_texture(LBWH(80, 19*4, 40, 19)),sheet.get_texture(LBWH(80, 19*5, 40, 19)),sheet.get_texture(LBWH(80, 19*6, 40, 19)), sheet.get_texture(LBWH(80, 19*7, 40, 19)), sheet.get_texture(LBWH(80, 19*8, 40, 19)), sheet.get_texture(LBWH(80, 19*9, 40, 19))]},
            "ft2": {
                "width": 40,
                "height": 19,
                "texture": [sheet.get_texture(LBWH(0, 0, 40, 19)),sheet.get_texture(LBWH(40, 19, 40, 19)),sheet.get_texture(LBWH(40, 19*2, 40, 19)), sheet.get_texture(LBWH(40, 19*3, 40, 19)), sheet.get_texture(LBWH(40, 19*4, 40, 19)),sheet.get_texture(LBWH(40, 19*5, 40, 19)),sheet.get_texture(LBWH(40, 19*6, 40, 19)), sheet.get_texture(LBWH(40, 19*7, 40, 19)), sheet.get_texture(LBWH(40, 19*8, 40, 19)), sheet.get_texture(LBWH(40, 19*9, 40, 19))]},
            "w1d": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(220,0,20,95)),sheet.get_texture(LBWH(220,95,20,95))]},
            "w1l": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(200,0,20,95)),sheet.get_texture(LBWH(200,95,20,95))]},
            "w2d": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(260,0,20,95)),sheet.get_texture(LBWH(260,95,20,95))]},
            "w2l": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(240,0,20,95)),sheet.get_texture(LBWH(240,95,20,95))]},
            "w3d": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(300,0,20,95)),sheet.get_texture(LBWH(300,95,20,95))]},
            "w3l": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(280,0,20,95)),sheet.get_texture(LBWH(280,95,20,95))]},
            "w4d": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(340,0,20,95)),sheet.get_texture(LBWH(340,95,20,95))]},
            "w4l": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(320,0,20,95)),sheet.get_texture(LBWH(320,95,20,95))]},
            "w5d": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(380,0,20,95)),sheet.get_texture(LBWH(380,95,20,95))]},
            "w5l": {
                "width": 20,
                "height": 95,
                "texture": [sheet.get_texture(LBWH(360,0,20,95)),sheet.get_texture(LBWH(360,95,20,95))]},
            "obj": {
                "width": 40,
                "height": 29,
                "texture": sheet.get_texture(LBWH(600,0,40,29))}
        }

        self.player = Player()
        self.moveLeft = False
        self.moveRight = False
        self.moveUp = False
        self.moveDown = False

        self.Enemies = []
        self.Enemies.append(Enemy())

        self.map = Map()
        self.map.buildLevel()
        self.currentRoomPosition = (3, 3)

        self.roomTiles = {}

        for room_type, position in self.map.levelMap:
            room_tiles = []

            for x in range(ROOM_SIZE): # FLOOR TEXTURE
                for y in range(ROOM_SIZE):
                    texture = self.tiles[self.rooms[room_type]["FloorTile"]]["texture"][randint(0, 9)]
                    if randint(0, 1) == 0:
                        texture = texture.transform(FlipLeftRightTransform)
                    sprite = arcade.Sprite(
                        texture,
                        scale = 1.01,
                        center_x = ((x+position[0]*20)-(y+position[1]*20))*20, 
                        center_y = ((x+position[0]*20)+(y+position[1]*20))*10
                        )
                    self.batch_floors[position[1]][position[0]].append(sprite)

            for texture_name, (x, y) in self.rooms[room_type]["Objects"]: # OBJECTS TEXTURE
                texture = self.tiles[texture_name]["texture"]
                w = self.tiles[texture_name]["width"]
                h = self.tiles[texture_name]["height"]
                room_tiles.append([texture, (x, y), (w, h)])

            for k in range(2): # WALL TEXTURE
                for l in range(ROOM_SIZE):
                    if k == 0:
                        x = 19.5
                        y = l
                        texture = self.tiles[self.rooms[room_type]["WallTile"]+"l"]["texture"][randint(0, 1)]
                    else:
                        y = 19.5
                        x = l
                        texture = self.tiles[self.rooms[room_type]["WallTile"]+"d"]["texture"][randint(0, 1)]
                    if l != 9 and l != 10:
                        sprite = arcade.Sprite(
                            texture,
                            scale = 1.01,
                            center_x= ((x+position[0]*20)-(y+position[1]*20))*20, 
                            center_y= ((x+position[0]*20)+(y+position[1]*20)+4.25)*10
                        )
                        self.batch_walls[position[1]][position[0]].append(sprite)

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
        Player.on_key_press(self, key, modifiers)

    def on_key_release(self, key, modifiers):
        Player.on_key_release(self, key, modifiers)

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
        target_y = (world_x + world_y) * 10

        smoothing = 1 - pow(0.001, delta_time)
        current_x, current_y = self.camera.position

        self.camera.position = (
            current_x + (target_x - current_x) * smoothing,
            current_y + (target_y - current_y) * smoothing,
        )


        # Enemies
        # for enemy in self.Enemies:
        #     dx = 1
        #     dy = 1
        #     enemy.move(dx, dy, delta_time)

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


    # Rendering
    def on_draw(self):
        Rendering.on_draw(self)

    def on_resize(self, width, height):
        Rendering.on_resize(self, width, height)



if __name__ == "__main__":
    Game()
    run()