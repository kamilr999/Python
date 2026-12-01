import tkinter as tk
import random
import time

CELL_SIZE = 20
COLS = 30
ROWS = 20

WIDTH = COLS * CELL_SIZE
HEIGHT = ROWS * CELL_SIZE


MOVE_DELAY = 150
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

snake_x = COLS // 2
snake_y = ROWS // 2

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

    while True:
        x = random.randrange(COLS)
        y = random.randrange(ROWS)

        if (x, y) != (snake_x, snake_y):
            food = (x, y)
            food_created_at = time.monotonic()
            break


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
        end_game("Ruch wstecz nie jest dozwolony!")
        return

    direction = new_direction
    can_turn = False

def move_snake():

    global snake_x
    global snake_y
    global can_turn
    global score
    global food
    global next_food_time

    dx, dy = direction

    snake_x = (snake_x + dx) % COLS
    snake_y = (snake_y + dy) % ROWS

    can_turn = True

    if food == (snake_x, snake_y):
        score += 1
        food = None

        next_food_time = time.monotonic() + FOOD_INTERVAL


def draw_game():

    canvas.delete("all")

    canvas.create_rectangle(
        snake_x * CELL_SIZE,
        snake_y * CELL_SIZE,
        (snake_x + 1) * CELL_SIZE,
        (snake_y + 1) * CELL_SIZE,
        fill="green"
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
    remaining_time = max(0, GAME_TIME - int(elapsed_time))

    canvas.create_text(
        10,
        10,
        anchor="nw",
        fill="white",
        font=("Arial", 12),
        text="Wynik: {}   Czas: {} s".format(score, remaining_time)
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
        text="KONIEC GRY\n{}\nWynik: {}".format(message, score),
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
        spawn_food()

    move_snake()

    draw_game()

    root.after(MOVE_DELAY, update_game)

root.bind("<Up>", change_direction)
root.bind("<Down>", change_direction)
root.bind("<Left>", change_direction)
root.bind("<Right>", change_direction)

spawn_food()

draw_game()
root.after(MOVE_DELAY, update_game)

root.mainloop()
