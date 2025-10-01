from typing import List, Optional
import random
import math


# area in terminal 10*10
class Point:
    def __init__(self, x: int, y: int, isObstacle=False):
        self.x = x
        self.y = y
        self.isObstacle = isObstacle
        self.g = float("inf")  # cost from start
        self.h = 0             # heuristic cost to target
        self.f = float("inf")  # total cost
        self.parent: Optional["Point"] = None

    def __str__(self):
        return f'({self.x}, {self.y})'

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


grid: List[List[Point]] = [[Point(x, y, False) for y in range(10)] for x in range(10)]

# variables
startPoint = grid[1][3]
targetPoint = grid[6][3]


def randomization():
    for _ in range(40):
        x = random.randint(0, 9)
        y = random.randint(0, 9)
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
        if 0 <= x < 10 and 0 <= y < 10:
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
    print("", "---" * 10)
    for y in range(10):
        print("|", end="")
        for x in range(10):
            point: Point = grid[x][y]
            if point == startPoint:
                print(" S ", end='')
            elif point == targetPoint:
                print(" E ", end='')
            elif path and point in path:
                print(" * ", end='')
            elif point.isObstacle:
                print(" # ", end='')
            else:
                print("   ", end='')
        print("|")
    print("", "---" * 10)


def calculate():
    startPoint.g = 0
    startPoint.h = heuristic(startPoint, targetPoint)
    startPoint.f = startPoint.h
    opened.append(startPoint)

    while opened:
        current = least_cost_node()
        if current == targetPoint:
            print("Path found!")
            path = reconstruct_path()
            draw(path)
            return

        opened.remove(current)
        closed.append(current)

        neighberhoud_processing(current)

    print("No path found")


# Run
randomization()
calculate()
