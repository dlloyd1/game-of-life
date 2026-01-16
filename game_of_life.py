import random
import tkinter as tk

#    Any live cell with fewer than two live neighbours dies, as if by underpopulation.
#    Any live cell with two or three live neighbours lives on to the next generation.
#    Any live cell with more than three live neighbours dies, as if by overpopulation.
#    Any dead cell with exactly three live neighbours becomes a live cell, as if by reproduction.


is_running = False;
GRID_WIDTH = 30
GRID_HEIGHT = 20
CELL_SIZE = 20
TICK_MS = 200

def count_neighbours(grid, x, y):
    neighbours = 0
    for ny in [y - 1, y, y + 1]:
        for nx in [x - 1, x, x + 1]:
            if nx == x and ny == y:
                continue # current cell can't be a neighbour
            if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid):
                neighbours += grid[ny][nx]
    return neighbours

def underpopulation(is_alive, neighbours):
    return is_alive and neighbours < 2

def survival(is_alive, neighbours):
    return is_alive and neighbours in (2, 3)

def overpopulation(is_alive, neighbours):
    return is_alive and neighbours > 3

def reproduction(is_alive, neighbours):
    return (not is_alive) and neighbours == 3

def next_cell_state(grid, x, y):
    is_alive = grid[y][x] == 1
    neighbours = count_neighbours(grid, x, y)

    if underpopulation(is_alive, neighbours):
        return 0
    if overpopulation(is_alive, neighbours):
        return 0
    if survival(is_alive, neighbours):
        return 1
    if reproduction(is_alive, neighbours):
        return 1
    return 0

def next_grid(grid):
    height = len(grid)
    width = len(grid[0])
    # empty init new grid to calulate the state of, based on grid
    new_grid = [[0 for _ in range(width)] for _ in range(height)]
    for y in range(height):
        for x in range(width):
            new_grid[y][x] = next_cell_state(grid, x, y)
    return new_grid

def random_grid(width, height):
    return [[random.choice([0, 1]) for _ in range(width)] for _ in range(height)]

def draw(grid, cell_size):
    canvas.delete("all")
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == 1: #white background so just black draw the alive cells
                canvas.create_rectangle(
                    x * cell_size,
                    y * cell_size,
                    (x + 1) * cell_size,
                    (y + 1) * cell_size,
                    fill="black"
                )

def step(grid):
    global is_running
    if not is_running:
        return

    new_grid = next_grid(grid)
    draw(new_grid, CELL_SIZE)
    root.after(TICK_MS, step, new_grid)

def start_simulation():
    global is_running
    is_running = True
    root.after(TICK_MS, step, grid)

def stop_simulation():
    global is_running
    is_running = False

def randomise_start_grid():
    global grid
    grid = random_grid(GRID_WIDTH, GRID_HEIGHT)
    draw(grid, CELL_SIZE)

def clear_grid():
    global grid
    grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    draw(grid, CELL_SIZE)

def on_canvas_click(event):
    global grid, is_running

    if is_running:
        return

    x = event.x // CELL_SIZE
    y = event.y // CELL_SIZE

    if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
        grid[y][x] = 1 if grid[y][x] == 0 else 0
        draw(grid, CELL_SIZE)


if __name__ == '__main__':
    global grid
    grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

    root = tk.Tk()
    root.title("Game of Life")

    canvas = tk.Canvas(
        root,
        width=GRID_WIDTH * CELL_SIZE,
        height=GRID_HEIGHT * CELL_SIZE,
        bg="white"
    )
    canvas.bind("<Button-1>", on_canvas_click)

    canvas.pack()

    randomise_button = tk.Button(root, text="Randomise", command=randomise_start_grid)
    randomise_button.pack()
    clear_button = tk.Button(root, text="Clear", command=clear_grid)
    clear_button.pack()
    start_button = tk.Button(root, text="Start", command=start_simulation)
    start_button.pack()
    stop_button = tk.Button(root, text="Stop", command=stop_simulation)
    stop_button.pack()

    draw(grid, CELL_SIZE)
    # root.after(TICK_MS, step, grid)
    root.mainloop()

