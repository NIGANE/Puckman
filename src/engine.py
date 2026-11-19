import pygame as py
from mazegenerator import MazeGenerator

TOP = 1
RIGHT = 2
BOTTOM = 4
LEFT = 8

class Engine:
    def __init__(self):
        self.running = True
        self.level_maze = {
            1: (15, 15),
            2: (15, 15),
            3: (20, 20)
        }
        self.level = 1
        self.maze = MazeGenerator(self.level_maze[self.level])
        self.maze._add_42_to_maze()

     
    # def draw_maze(
    #     self,
    #     surface: py.Surface,
    #     cell_size: int = 32,
    #     offset_x: int = 40,
    #     offset_y: int = 40,
    #     wall_color: str = "royalblue",
    #     thickness: int = 2,
    # ) -> None:
    #     grid = self.maze.maze
    #     width = self.maze._width
    #     height = self.maze._height

    #     for y in range(height):
    #         for x in range(width):
    #             cell = grid[y][x]

    #             x1 = offset_x + x * cell_size
    #             y1 = offset_y + y * cell_size
    #             x2 = x1 + cell_size
    #             y2 = y1 + cell_size

    #             if cell & TOP:
    #                 py.draw.line(surface, wall_color, (x1, y1), (x2, y1), thickness)
    #             if cell & RIGHT:
    #                 py.draw.line(surface, wall_color, (x2, y1), (x2, y2), thickness)
    #             if cell & BOTTOM:
    #                 py.draw.line(surface, wall_color, (x1, y2), (x2, y2), thickness)
    #             if cell & LEFT:
    #                 py.draw.line(surface, wall_color, (x1, y1), (x1, y2), thickness)
    def draw_maze(
        self,
        surface: py.Surface,
        cell_size: int | None = None,
        min_cell_size: int = 24,
        max_cell_size: int = 64,
        top_margin: int = 60,
        bottom_margin: int = 30,
        side_margin: int = 40,
        wall_color: str = "royalblue",
        thickness: int = 4,
    ) -> None:
        grid = self.maze.maze
        width = self.maze._width
        height = self.maze._height
        if width <= 0 or height <= 0:
            return

        surf_w, surf_h = surface.get_size()
        avail_w = max(1, surf_w - 2 * side_margin)
        avail_h = max(1, surf_h - top_margin - bottom_margin)

        if cell_size is None:
            fit_size = min(avail_w // width, avail_h // height)
            cell_size = max(min_cell_size, min(max_cell_size, fit_size))

        maze_w = width * cell_size
        maze_h = height * cell_size

        offset_x = (surf_w - maze_w) // 2
        offset_y = top_margin + (avail_h - maze_h) // 2

        for y in range(height):
            for x in range(width):
                cell = grid[y][x]

                x1 = offset_x + x * cell_size
                y1 = offset_y + y * cell_size
                x2 = x1 + cell_size
                y2 = y1 + cell_size

                if cell & TOP:
                    py.draw.line(surface, wall_color, (x1, y1), (x2, y1), thickness)
                if cell & RIGHT:
                    py.draw.line(surface, wall_color, (x2, y1), (x2, y2), thickness)
                if cell & BOTTOM:
                    py.draw.line(surface, wall_color, (x1, y2), (x2, y2), thickness)
                if cell & LEFT:
                    py.draw.line(surface, wall_color, (x1, y1), (x1, y2), thickness)



        