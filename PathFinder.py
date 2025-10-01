from typing import List, Optional
import random
import math
import pygame

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 640

HORIZONTAL_NODES = 20
VERTICAL_NODES = 20

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
running = False
clock = pygame.time.Clock()


def gui_init():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True


class Point:
    def __init__(self, x: int, y: int, isObstacle=False):
        self.x = x
        self.y = y
        self.isObstacle = isObstacle
        self.g = float("inf")  # cost from start
        self.h = 0  # heuristic cost to target
        self.f = float("inf")  # total cost
        self.parent: Optional["Point"] = None

    def __str__(self):
        return f'({self.x}, {self.y})'

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


grid: List[List[Point]] = [[Point(x, y, False) for y in range(HORIZONTAL_NODES)] for x in range(VERTICAL_NODES)]

# variables
startPoint = grid[random.randint(0, HORIZONTAL_NODES - 1)][random.randint(0, VERTICAL_NODES - 1)]
targetPoint = grid[random.randint(0, HORIZONTAL_NODES - 1)][random.randint(0, VERTICAL_NODES - 1)]


def randomization():
    for _ in range(40):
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
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:  # 4 directions only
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

    node_width = 15
    node_height = 15

    x_pos_const = node_width * 2
    y_pos_const = node_height * 2

    x_shift = node_width / 2 + 15
    y_shift = node_height / 2 + 15

    for y in range(VERTICAL_NODES):
        for x in range(HORIZONTAL_NODES):
            point: Point = grid[x][y]

            x_draw = point.x * x_pos_const + x_shift
            y_draw = point.y * y_pos_const + y_shift
            draw_point = (x_draw, y_draw)

            if point == startPoint:
                pygame.draw.circle(screen, 'white', draw_point, node_width)
            elif point == targetPoint:
                pygame.draw.circle(screen, 'white', draw_point, node_width)
            elif path and point in path:
                pygame.draw.circle(screen, 'blue', draw_point, node_width)
            elif point.isObstacle:
                pygame.draw.circle(screen, 'red', draw_point, node_width)
            else:
                pygame.draw.circle(screen, 'gray', draw_point, node_width)

    pygame.display.flip()


def calculate():
    startPoint.g = 0
    startPoint.h = heuristic(startPoint, targetPoint)
    startPoint.f = startPoint.h
    opened.append(startPoint)
    draw([])
    FPS = 1

    while opened:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(0)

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


        current = least_cost_node()
        if current == targetPoint:
            print("Path found!")
            path = reconstruct_path()
            draw(path)
            return
        draw(opened)
        opened.remove(current)
        closed.append(current)

        neighberhoud_processing(current)
        clock.tick(FPS)

    print("No path found")


# Run
gui_init()
randomization()
calculate()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            break
