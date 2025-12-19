import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
CELL_SIZE = 4
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

EMPTY = 0
SAND = 1
WATER = 2

colors = {
    EMPTY: (0, 0, 0),
    SAND: (194, 178, 128),
    WATER: (0, 100, 255)
}

# Grid initialization

grid = [[EMPTY for _ in range(GRID_HEIGHT)] for _ in range(GRID_WIDTH)]

# Functions
def in_bounds(x, y):
    return 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT

def swap(x1, y1, x2, y2):
    grid[x1][y1], grid[x2][y2] = grid[x2][y2], grid[x1][y1]

def update_sand():
    # start from bottom so particles fall down properly
    for y in reversed(range(GRID_HEIGHT)):
        for x in range(GRID_WIDTH):
            if grid[x][y] == SAND:

                if in_bounds(x, y+1) and grid[x][y+1] == EMPTY:
                    swap(x, y, x, y+1)
                else:
                    # try to move diagonally left or right
                    dir = random.choice([-1,1])
                    if in_bounds(x+dir, y+1) and grid[x+dir][y+1] == EMPTY:
                        swap(x, y, x+dir, y+1)
                    elif in_bounds(x-dir, y+1) and grid[x-dir][y+1] == EMPTY:
                        swap(x, y, x-dir, y+1)

def update_water():
    for y in reversed(range(GRID_HEIGHT)):
        for x in range(GRID_WIDTH):
            if grid[x][y] == WATER:
                # fall down
                if in_bounds(x, y+1) and grid[x][y+1] == EMPTY:
                    swap(x, y, x, y+1)
                else:
                    # flow sideways
                    dir = random.choice([-1,1])
                    if in_bounds(x+dir, y) and grid[x+dir][y] == EMPTY:
                        swap(x, y, x+dir, y)
                    elif in_bounds(x-dir, y) and grid[x-dir][y] == EMPTY:
                        swap(x, y, x-dir, y)

# Main loop
running = True
drawing_type = SAND  # current particle type

while running:
    clock.tick(60)
    screen.fill((0, 0, 0))

    # handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                drawing_type = SAND
            elif event.key == pygame.K_2:
                drawing_type = WATER
            elif event.key == pygame.K_c:
                grid = [[EMPTY for _ in range(GRID_HEIGHT)] for _ in range(GRID_WIDTH)]

    if pygame.mouse.get_pressed()[0]:
        mx, my = pygame.mouse.get_pos()
        gx = mx // CELL_SIZE
        gy = my // CELL_SIZE
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                nx, ny = gx+dx, gy+dy
                if in_bounds(nx, ny):
                    grid[nx][ny] = drawing_type

    # update physics
    update_sand()
    update_water()

    # draw grid
    for x in range(GRID_WIDTH):
        for y in range(GRID_HEIGHT):
            if grid[x][y] != EMPTY:
                pygame.draw.rect(screen, colors[grid[x][y]],
                                 (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    pygame.display.update()

pygame.quit()