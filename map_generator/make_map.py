import numpy as np
from pyray import *

from map_generator.save_map import save_next_map, load_map

# ========================================
GRID_WIDTH = 50
GRID_HEIGHT = 50
CELL_SIZE = 10

COLORS = GRAY, GREEN, RED, BLUE, YELLOW, PURPLE, ORANGE

MAP_FILE = "map1.json"

# ========================================


def make_map():

    init_window(800, 600, "APP")
    set_target_fps(30)

    grid = np.zeros((GRID_WIDTH, GRID_HEIGHT))
    # for (i, j), val in np.ndenumerate(grid):
    #     grid[i, j] = 1

    # LOOP        LOOP        LOOP        LOOP        LOOP        LOOP        LOOP
    while not window_should_close():

        if is_key_pressed(KEY_S):
            save_next_map(grid)
            print("Zapisano mapę")

        if is_key_pressed(KEY_L):
            grid = load_map("map1.json")
            print("Wczytano mapę")

        mouse_pos = get_mouse_position()
        for (i, j), val in np.ndenumerate(grid):
            rect = Rectangle(i * CELL_SIZE, j * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if check_collision_point_rec(mouse_pos, rect):
                if is_key_down(KEY_ZERO):
                    grid[i, j] = 0
                elif is_key_down(KEY_ONE):
                    grid[i, j] = 1
                elif is_key_down(KEY_TWO):
                    grid[i, j] = 2
                elif is_key_down(KEY_THREE):
                    grid[i, j] = 3
                elif is_key_down(KEY_FOUR):
                    grid[i, j] = 4
                elif is_key_down(KEY_FIVE):
                    grid[i, j] = 5

        begin_drawing()
        clear_background(RAYWHITE)
        for (i, j), val in np.ndenumerate(grid):
            draw_rectangle(
                i * CELL_SIZE, j * CELL_SIZE, CELL_SIZE, CELL_SIZE, COLORS[int(val)]
            )

        end_drawing()
    close_window()


if __name__ == "__main__":
    make_map()
