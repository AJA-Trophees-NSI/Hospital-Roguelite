from arcade import *
import arcade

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



class Rendering():
    @staticmethod
    def on_draw(self):
        self.clear()
        self.camera.use()

        player_x = (self.currentRoomPosition[0] * ROOM_SIZE + self.player.x)
        player_y = (self.currentRoomPosition[1] * ROOM_SIZE + self.player.y)

        rooms_to_draw = sorted(
            self.map.levelMap,
            key=lambda room: (
                (room[1][0] * ROOM_SIZE + ROOM_SIZE / 2 - player_x) ** 2
                + (room[1][1] * ROOM_SIZE + ROOM_SIZE / 2 - player_y) ** 2
            ),
        )[:6]
        rooms_to_draw.sort(key=lambda room: room[1][0] + room[1][1],reverse=True,)

        for rows in self.batch_floors:
            for batch in rows:
                batch.draw(pixelated = True)
                
        self.batch_walls[self.currentRoomPosition[0]][self.currentRoomPosition[1]].draw(pixelated = True)

        for rows in self.batch_objects:
            for batch in rows:
                batch.draw(pixelated = True)

        room_x, room_y = self.currentRoomPosition
        world_x = room_x * ROOM_SIZE + self.player.x
        world_y = room_y * ROOM_SIZE + self.player.y

        screen_x = (-world_x + world_y) * self.w / 2
        screen_y = (world_x + world_y) * self.h / 2

        draw_texture_rect(
            self.player.texture,
            XYWH(screen_x, screen_y - self.h / 2, 20, 39),
            pixelated=True,
        )

    @staticmethod
    def on_resize(self, width, height):
        self.camera.match_window()
        self.camera.zoom = min(width / 400, height / 300)