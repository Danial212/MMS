from typing import List
import random

# area in terminal 10*10
class Point:
    def __init__(self, x:int, y:int, isObstacle=False):
        self.x = x
        self.y = y
        self.isObstacle = isObstacle
    def __str__(self):
        return f'({x}, {y})'

grid: List[List[Point]] = [[Point(x, y, False) for x in range(10)] for y in range(10)]

# veriables
randomSize = 20
random_list = []

for r in range(20):
    while True:
        x = random.randint(0, 9)
        y = random.randint(0, 9)
        dat = (x, y)
        if dat not in random_list:
            random_list.append(dat)
            break
for item in range(20):
    grid[random_list[item][0]][random_list[item][1]].isObstacle = True


# print area
def print_area():
    for i in range(9):
        for j in range(9):
            print(f'|{grid[i][j]}', end='')
        print('|')
        print('-' * 20)


# (x, y)
opened:List[Point] = []
closed:List[Point] = []

startPoint = Point(1, 3, False)
targetPoint = Point(6, 3, False)


def add_to_opened(node: Point):
    if not closed.__contains__(node):
        opened.append(node)


def remove_from_opened(node: Point):
    opened.remove(node)

def add_to_closed(node: Point):
    closed.append(node)

def init():
    add_to_opened(startPoint)

# Calculate the H cost for the given node
def get_h_cost(node: Point):
    xDis = startPoint.x - node.x
    yDis = startPoint.y - node.y

    return (xDis ** 2 + yDis ** 2) ** 0.5


# Calculat the G cost for the given node
def get_g_cost(node: Point):
    xDis = targetPoint.x - node.x
    yDis = targetPoint.y - node.y

    return (xDis ** 2 + yDis ** 2) ** 0.5


# Calculate the H cost for the given node
def get_f_cost(node: Point):
    return get_h_cost(node) + get_g_cost(node)



# Find the best node from the opened list
def least_cost_node():
    best_options: List[Point] = []
    lowest_cost = get_h_cost(opened[0])
    best_options.append(opened[0])

    for i in range(1, len(opened)):
        currentNode:Point = opened[i]
        currentCost = get_h_cost(currentNode)

        if currentCost == lowest_cost:
            best_options.append(currentNode)
        elif currentCost < lowest_cost:
            best_options.clear()
            best_options.append(currentNode)

            lowest_cost = currentCost

    bestNode:Point = best_options[0]

    for p in best_options:
        if get_h_cost(p) < get_h_cost(bestNode):
            bestNode = p
    return bestNode


#   Check neighbor nodes and adds to open
def neighberhoud_processing(current: Point):
    for i in range(3):
        for j in range(3):
            if i == j == 0:
                continue
            x = current.x + i - 1
            y = current.y + j - 1
            print("we're on(", x, ",", y, ")")
            neighbourNode:Point = grid[x][y]
            if (neighbourNode.isObstacle) or (closed.__contains__(neighbourNode)):
                continue
            else:
                add_to_opened(current)


#   Calculate the shortest path(main alghoritm)
def calculate():
    init()

    while True:
        if len(opened) == 0:
            print("No path found")
            break

        leastNode = least_cost_node()
        if (leastNode.x == targetPoint.x) and (leastNode.y == targetPoint.y):
            print("We're done bro")
            break
        else:
            print("working on leastNode", leastNode)
            print(f'opened {len(opened)}', [(p.x, p.y) for p in opened])
            # print('closed', closed)
            neighberhoud_processing(leastNode)
            remove_from_opened(leastNode)
            add_to_closed(leastNode)

calculate()