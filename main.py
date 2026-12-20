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
                "Objects":[]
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
        self.batch_objects = [[arcade.SpriteList() for x in range(7)] for y in range(7)]
        self.rooms_visited = [[0 for x in range(7)] for y in range(7)]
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

        playerSheet = load_spritesheet("pixilart/spritesheetplayer.png")
        for x in range(8):
            self.player.texture[x].append(playerSheet.get_texture(LBWH(26*x, 41*0, 26, 41)))
            self.player.texture[x].append(playerSheet.get_texture(LBWH(26*x, 41*2, 26, 41)))
            self.player.texture[x].append(playerSheet.get_texture(LBWH(26*x, 41*1, 26, 41)))
            self.player.texture[x].append(playerSheet.get_texture(LBWH(26*x, 41*2, 26, 41)))

        self.Enemies = []

        self.map = Map()
        self.map.buildLevel()
        self.currentRoomPosition = (3, 3)
        self.rooms_visited[3][3] = 1

        for room_type, position in self.map.levelMap:

            for x in range(ROOM_SIZE): # FLOOR TEXTURE
                for y in range(ROOM_SIZE):
                    texture = self.tiles[self.rooms[room_type]["FloorTile"]]["texture"][randint(0, 9)]
                    if randint(0, 1) == 0:
                        texture = texture.transform(FlipLeftRightTransform)
                    sprite = arcade.Sprite(
                        texture,
                        scale = 1.001,
                        center_x = ((x+position[0]*20)-(y+position[1]*20))*20, 
                        center_y = ((x+position[0]*20)+(y+position[1]*20))*10 + 4.5
                        )
                    self.batch_floors[position[0]][position[1]].append(sprite)

            for texture_name, (x, y) in self.rooms[room_type]["Objects"]: # OBJECTS TEXTURE
                texture = self.tiles[texture_name]["texture"]
                w = self.tiles[texture_name]["width"]
                h = self.tiles[texture_name]["height"]
                sprite = arcade.Sprite(
                    texture,
                    scale = 1.002,
                    center_x= ((x+position[0]*20)-(y+position[1]*20))*20,
                    center_y= ((x+position[0]*20)+(y+position[1]*20))*10 + (h-10)/2
                )
                self.batch_objects[position[0]][position[1]].append(sprite)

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
                            scale = 1.002,
                            center_x= ((x+position[0]*20)-(y+position[1]*20))*20, 
                            center_y= ((x+position[0]*20)+(y+position[1]*20))*10 + 47.5
                        )
                        self.batch_walls[position[0]][position[1]].append(sprite)

        self.player_sprite = arcade.Sprite(self.player.animation())
        self.player_sprite.width = 26
        self.player_sprite.height = 41
        self._sync_sprite(self.player_sprite, self.player.x, self.player.y)
        room_x, room_y = self.currentRoomPosition
        self.batch_objects[room_y][room_x].append(self.player_sprite)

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
            self.player.textureDir = 2
        if dx <= -2:
            dx = -1.41
            self.player.textureDir = 6
        if dy >= 2:
            dy = 1.41
            self.player.textureDir = 4
        if dy <= -2:
            dy = -1.41
            self.player.textureDir = 0
        if dx == 1 and dy == 1:
            self.player.textureDir = 3
        if dx == -1 and dy == -1:
            self.player.textureDir = 7
        if dx == 1 and dy == -1:
            self.player.textureDir = 1
        if dx == -1 and dy == 1:
            self.player.textureDir = 5

        self.player_sprite.texture = self.player.animation()
        self.player.move(dx, dy, delta_time)
        self._try_room_transition(dx, dy)
        self._sync_sprite(self.player_sprite, self.player.x, self.player.y)

        for enemy in self.Enemies:
            enemy.move(self.player, delta_time)
            self._sync_sprite(enemy.object, enemy.x, enemy.y)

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

    def _sync_sprite(self, sprite, x, y):
        room_x, room_y = self.currentRoomPosition
        world_x = room_x * ROOM_SIZE + x
        world_y = room_y * ROOM_SIZE + y

        sprite.center_x = (-world_x + world_y) * self.w / 2
        sprite.center_y = (world_x + world_y) * self.h / 2 - self.h / 2 + 20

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

            self.batch_objects[room_y][room_x].remove(self.player_sprite)
            self.batch_objects[destination[1]][destination[0]].append(self.player_sprite)
            self.currentRoomPosition = destination

            # Enemies
            if self.rooms_visited[destination[1]][destination[0]] == 0:
                for enemy in self.Enemies:
                    enemy.object.remove_from_sprite_lists()
                self.Enemies = []
                y, x = self.currentRoomPosition
                for i in range(randint(3,8)):
                    self.Enemies.append(Enemy(x,y))
                    self.batch_objects[x][y].append(self.Enemies[i].object)

            self.rooms_visited[destination[1]][destination[0]]=1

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