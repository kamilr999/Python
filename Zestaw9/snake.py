import tkinter as tk
import random
import time

CELL_SIZE = 20
COLS = 30
ROWS = 20

WIDTH = COLS * CELL_SIZE
HEIGHT = ROWS * CELL_SIZE

MOVE_DELAY = 150
MIN_MOVE_DELAY = 60

SPEEDUP_INTERVAL = 10
SPEEDUP_AMOUNT = 15

GAME_TIME = 60
FOOD_LIFETIME = 6
FOOD_INTERVAL = 0


root = tk.Tk()
root.title("Snake")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black"
)
canvas.pack()

snake = [(COLS // 2, ROWS // 2)]

direction = (1, 0)
can_turn = True

food = None
food_created_at = 0
next_food_time = 0

score = 0
start_time = time.monotonic()

game_over = False


def spawn_food():

    global food
    global food_created_at

    empty_cells = []

    for x in range(COLS):
        for y in range(ROWS):
            if (x, y) not in snake:
                empty_cells.append((x, y))

    if not empty_cells:
        return False

    food = random.choice(empty_cells)
    food_created_at = time.monotonic()

    return True


def change_direction(event):

    global direction
    global can_turn

    if game_over or not can_turn:
        return

    new_direction = None

    if event.keysym == "Up":
        new_direction = (0, -1)

    elif event.keysym == "Down":
        new_direction = (0, 1)

    elif event.keysym == "Left":
        new_direction = (-1, 0)

    elif event.keysym == "Right":
        new_direction = (1, 0)

    if new_direction is None:
        return

    if new_direction == (-direction[0], -direction[1]):
        return

    direction = new_direction
    can_turn = False


def move_snake():

    global snake
    global can_turn
    global score
    global food
    global next_food_time

    dx, dy = direction

    head_x, head_y = snake[0]

    new_head = (
        (head_x + dx) % COLS,
        (head_y + dy) % ROWS
    )

    eating = new_head == food

    if eating:
        collision_body = snake
    else:
        collision_body = snake[:-1]

    if new_head in collision_body:
        end_game("Wąż uderzył w siebie!")
        return

    snake.insert(0, new_head)

    if eating:
        score += 1
        food = None

        next_food_time = time.monotonic() + FOOD_INTERVAL

    else:
        snake.pop()

    can_turn = True


def draw_game():

    canvas.delete("all")

    for i, (x, y) in enumerate(snake):

        color = "lime" if i == 0 else "green"

        canvas.create_rectangle(
            x * CELL_SIZE,
            y * CELL_SIZE,
            (x + 1) * CELL_SIZE,
            (y + 1) * CELL_SIZE,
            fill=color,
            outline="black"
        )

    if food is not None:

        x, y = food

        canvas.create_oval(
            x * CELL_SIZE + 2,
            y * CELL_SIZE + 2,
            (x + 1) * CELL_SIZE - 2,
            (y + 1) * CELL_SIZE - 2,
            fill="red"
        )

    elapsed_time = time.monotonic() - start_time

    remaining_time = max(
        0,
        GAME_TIME - int(elapsed_time)
    )

    canvas.create_text(
        10,
        10,
        anchor="nw",
        fill="white",
        font=("Arial", 12),
        text="Wynik: {}   Czas: {} s".format(
            score,
            remaining_time
        )
    )


def end_game(message):

    global game_over

    if game_over:
        return

    game_over = True

    draw_game()

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2,
        fill="white",
        font=("Arial", 20, "bold"),
        text="KONIEC GRY\n{}\nWynik: {}".format(
            message,
            score
        ),
        justify="center"
    )


def update_game():

    global food
    global next_food_time

    if game_over:
        return

    current_time = time.monotonic()


    if current_time - start_time >= GAME_TIME:
        end_game("Upłynął czas gry!")
        return

    if food is not None:

        if current_time - food_created_at >= FOOD_LIFETIME:
            food = None
            next_food_time = current_time + FOOD_INTERVAL

    if food is None and current_time >= next_food_time:

        if not spawn_food():
            end_game("Wąż zajął całą planszę!")
            return

    move_snake()

    if game_over:
        return

    draw_game()

    elapsed_time = current_time - start_time

    speed_level = int(elapsed_time // SPEEDUP_INTERVAL)

    current_delay = max(
        MIN_MOVE_DELAY,
        MOVE_DELAY - speed_level * SPEEDUP_AMOUNT
    )

    root.after(current_delay, update_game)

# Obsługa klawiatury
root.bind("<Up>", change_direction)
root.bind("<Down>", change_direction)
root.bind("<Left>", change_direction)
root.bind("<Right>", change_direction)

spawn_food()

draw_game()

root.after(MOVE_DELAY, update_game)

root.mainloop()

