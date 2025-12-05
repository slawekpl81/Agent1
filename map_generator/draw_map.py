import numpy as np
from pyray import *

from make_map import GRID_WIDTH, GRID_HEIGHT, CELL_SIZE

COLORS = GRAY, GREEN, RED, BLUE, YELLOW, PURPLE, ORANGE


def draw_map_with_path(grid_data):
    init_window(800, 600, "APP")
    set_target_fps(30)

    # ========================================

    # ========================================

    # LOOP        LOOP        LOOP        LOOP        LOOP        LOOP        LOOP
    while not window_should_close():

        begin_drawing()
        clear_background(RAYWHITE)
        for (i, j), val in np.ndenumerate(grid_data):
            draw_rectangle(
                i * CELL_SIZE,
                j * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
                COLORS[i % len(COLORS)],
            )

        end_drawing()
    close_window()


def apply_path_to_maze(maze, best_individual, start_pos, moves):
    """
    Rysuje ścieżkę na kopii labiryntu.
    0 = Puste, 1 = Ściana, 3 = Ścieżka
    """
    # 1. Tworzymy kopię labiryntu, aby nie psuć oryginału
    solution_maze = maze.copy()

    y, x = start_pos

    # Oznaczamy punkt startowy
    solution_maze[y][x] = 3

    # 2. Iterujemy przez geny (ruchy)
    for move_idx in best_individual:
        dy, dx = moves[move_idx]
        ny, nx = y + dy, x + dx

        # Sprawdzamy granice mapy
        if 0 <= ny < maze.shape[0] and 0 <= nx < maze.shape[1]:

            # Jeśli trafimy na ścianę, kończymy rysowanie (agent tu utknął)
            if maze[ny][nx] == 1:
                print(f"Agent uderzył w ścianę na pozycji ({ny}, {nx})!")
                break

            # Jeśli pole jest wolne (0) lub jest już ścieżką (3 - pętla), idziemy dalej
            y, x = ny, nx
            solution_maze[y][x] = 3

        else:
            print("Agent wypadł poza mapę!")
            break

    return solution_maze
