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
        if (self.currentRoomPosition[1])<6 and self.rooms_visited[self.currentRoomPosition[1]+1][self.currentRoomPosition[0]] == 1:
            Rendering.draw_room(self, self.currentRoomPosition[1]+1,self.currentRoomPosition[0])
        if (self.currentRoomPosition[0])<6 and self.rooms_visited[self.currentRoomPosition[1]][self.currentRoomPosition[0]+1] == 1:
            Rendering.draw_room(self, self.currentRoomPosition[1],self.currentRoomPosition[0]+1)
        if (self.currentRoomPosition[1])>0 and self.rooms_visited[self.currentRoomPosition[1]-1][self.currentRoomPosition[0]] == 1:
            Rendering.draw_room(self, self.currentRoomPosition[1]-1,self.currentRoomPosition[0])
        if (self.currentRoomPosition[0])>0 and self.rooms_visited[self.currentRoomPosition[1]][self.currentRoomPosition[0]-1] == 1:
            Rendering.draw_room(self, self.currentRoomPosition[1],self.currentRoomPosition[0]-1)
        Rendering.draw_main(self,self.currentRoomPosition[1],self.currentRoomPosition[0])

    def draw_room(self,x,y):
        self.batch_floors[x][y].draw(pixelated = True)
        self.batch_objects[x][y].draw(pixelated = True)

    def draw_main(self,x,y):
        self.batch_floors[x][y].draw(pixelated = True)
        self.batch_walls[x][y].draw(pixelated = True)
        self.batch_objects[x][y].sort(key=lambda sprite: sprite.center_y, reverse=True)
        self.batch_objects[x][y].draw(pixelated = True)

    @staticmethod
    def on_resize(self, width, height):
        self.camera.match_window()
        self.camera.zoom = min(width / 400, height / 300)