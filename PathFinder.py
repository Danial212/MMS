from typing import List, Optional
import random
import math
import pygame
from GUI import Toolbar

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 640

NODE_WIDTH = 20
NODE_HEIGHT = 20

HORIZONTAL_NODES = 30
VERTICAL_NODES = 30

X_SHIFT = 20
Y_SHIFT = 20

RANDOM_OBSTACLES = 350

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
running: bool
clock = pygame.time.Clock()
toolbar: Toolbar


def gui_init():
    global toolbar
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True

    toolbar = Toolbar(SCREEN_WIDTH, 100)


class Point:
    def __init__(self, x: int, y: int, isObstacle=False, weight=0):
        self.x = x
        self.y = y
        self.isObstacle = isObstacle
        self.g = float("inf")  # cost from start
        self.h = 0  # heuristic cost to target
        self.f = float("inf")  # total cost
        self.parent: Optional["Point"] = None
        self.weight = 0
        if isObstacle and weight == 0:
            self.weight = 100

    def resetObstacles(self):
        self.isObstacle = 0

    def __str__(self):
        return f'({self.x}, {self.y})'

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


# variables
grid: List[List[Point]]
startPoint: Point
targetPoint: Point


def map_Setup():
    global grid, startPoint, targetPoint
    grid = [[Point(x, y, False) for y in range(HORIZONTAL_NODES)] for x in range(VERTICAL_NODES)]
    startPoint = grid[random.randint(0, HORIZONTAL_NODES - 1)][random.randint(0, VERTICAL_NODES - 1)]
    targetPoint = grid[random.randint(0, HORIZONTAL_NODES - 1)][random.randint(0, VERTICAL_NODES - 1)]


def resetObstacles():
    [[grid[x][y].resetObstacles() for y in range(HORIZONTAL_NODES)] for x in range(VERTICAL_NODES)]


def restart_map():
    map_Setup()
    opened.clear()
    closed.clear()


def randomization():
    for _ in range(RANDOM_OBSTACLES):
        x = random.randint(0, HORIZONTAL_NODES - 1)
        y = random.randint(0, VERTICAL_NODES - 1)

        if (x, y) not in [(startPoint.x, startPoint.y), (targetPoint.x, targetPoint.y)]:
            grid[x][y].isObstacle = True


opened: List[Point] = []
closed: List[Point] = []


def heuristic(a: Point, b: Point):
    # Euclidean distance (you could also use Manhattan)
    return math.hypot(a.x - b.x, a.y - b.y)


def least_cost_node():
    return min(opened, key=lambda node: node.f)


def neighberhoud_processing(current: Point):
    move_direction = [(1, 0), (0, 1), (0, -1), (-1, 0)]
    for dx, dy in move_direction:  # 4 directions only
        x, y = current.x + dx, current.y + dy
        if 0 <= x < HORIZONTAL_NODES and 0 <= y < VERTICAL_NODES:
            neighbour = grid[x][y]
            if neighbour.isObstacle or neighbour in closed:
                continue

            tentative_g = current.g + 1  # uniform cost for grid step
            if tentative_g < neighbour.g:
                neighbour.parent = current
                neighbour.g = tentative_g
                neighbour.h = heuristic(neighbour, targetPoint)
                neighbour.f = neighbour.g + neighbour.h
                if neighbour not in opened:
                    opened.append(neighbour)


def reconstruct_path():
    path = []
    current = targetPoint
    while current is not None:
        path.append(current)
        current = current.parent
    return path[::-1]


def draw(path=None):
    screen.fill('gray')

    x_pos_const = NODE_WIDTH
    y_pos_const = NODE_HEIGHT

    for y in range(VERTICAL_NODES):
        for x in range(HORIZONTAL_NODES):
            point: Point = grid[x][y]

            x_draw = point.x * x_pos_const + X_SHIFT
            y_draw = point.y * y_pos_const + Y_SHIFT

            draw_point = (x_draw, y_draw)

            pygame.draw.rect(screen, 'orange', (draw_point, [NODE_WIDTH, NODE_HEIGHT]), 1)

            if point == startPoint:
                pygame.draw.rect(screen, 'white', (draw_point, [NODE_WIDTH, NODE_HEIGHT]))
            elif point == targetPoint:
                pygame.draw.rect(screen, 'white', (draw_point, [NODE_WIDTH, NODE_HEIGHT]))
            elif path and point in path:
                pygame.draw.circle(screen, 'blue', (draw_point[0] + NODE_WIDTH / 2, draw_point[1] + NODE_HEIGHT / 2),
                                   NODE_WIDTH / 2)
            elif point.isObstacle:
                pygame.draw.rect(screen, (0, 0, 0), (draw_point, [NODE_WIDTH, NODE_HEIGHT]))

    pygame.display.flip()


def calculate():
    startPoint.g = 0
    startPoint.h = heuristic(startPoint, targetPoint)
    startPoint.f = startPoint.h
    opened.append(startPoint)
    draw([])
    FPS = 60
    started = False
    insert_obstacles = False
    delete_obstacles = False

    while opened:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(0)

            if insert_obstacles or delete_obstacles:
                x, y = event.pos
                x_index = int((x - X_SHIFT) / NODE_WIDTH)
                y_index = int((y - Y_SHIFT) / NODE_HEIGHT)

                if x_index < HORIZONTAL_NODES and y_index < VERTICAL_NODES:
                    if (x_index, y_index) not in [(startPoint.x, startPoint.y), (targetPoint.x, targetPoint.y)]:
                        grid[x_index][y_index].isObstacle = (insert_obstacles or not delete_obstacles)
                        draw([])

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    insert_obstacles = False
                elif event.button == 3:
                    delete_obstacles = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    insert_obstacles = True
                elif event.button == 3:
                    delete_obstacles = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    FPS += 5
                    print("Frame at", FPS)
                if event.key == pygame.K_s:
                    FPS -= 5
                    print("Frame at", FPS)
                if event.key == pygame.K_SPACE:
                    FPS = 60
                    print("INf Frame")
                if event.key == pygame.K_r:
                    restart_map()
                    randomization()
                    calculate()
                if event.key == pygame.K_p:
                    started = True
                    FPS = 10
                if event.key == pygame.K_d:
                    resetObstacles()
                    draw([])
                    FPS = 10

        if not started:
            continue

        current = least_cost_node()
        if current == targetPoint:
            print("Path found!")
            path = reconstruct_path()
            draw(path)
            return
        draw(opened)
        toolbar.draw(screen)
        opened.remove(current)
        closed.append(current)

        neighberhoud_processing(current)

        pygame.display.flip()
        clock.tick(FPS)

    print("No path found")


# Run
gui_init()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit(0)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_map()
                randomization()
                calculate()
