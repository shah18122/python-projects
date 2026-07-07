"""
The arcade classic, drawn with the standard-library turtle graphics module.
Steer with the arrow keys, grow by eating the red dot, and don't run into the
walls or your own body. Each meal is worth ten points.
"""
import random
import turtle

CELL = 20
WIDTH, HEIGHT = 600, 600

screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("#1e1e2e")
screen.setup(WIDTH, HEIGHT)
screen.tracer(0)

head = turtle.Turtle()
head.shape("square")
head.color("#a6e3a1")
head.penup()
head.direction = "stop"

food = turtle.Turtle()
food.shape("circle")
food.color("#f38ba8")
food.penup()
food.goto(0, 100)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("white")
pen.goto(0, HEIGHT // 2 - 40)

segments = []
score = 0
high_score = 0


def draw_score():
    pen.clear()
    pen.write(f"Score: {score}  High Score: {high_score}", align="center",
              font=("Courier", 18, "bold"))


def go(direction):
    opposite = {"up": "down", "down": "up", "left": "right", "right": "left"}
    if head.direction != opposite.get(direction):
        head.direction = direction


def move():
    x, y = head.xcor(), head.ycor()
    if head.direction == "up":
        head.sety(y + CELL)
    elif head.direction == "down":
        head.sety(y - CELL)
    elif head.direction == "left":
        head.setx(x - CELL)
    elif head.direction == "right":
        head.setx(x + CELL)


def reset():
    global segments, score
    head.goto(0, 0)
    head.direction = "stop"
    for seg in segments:
        seg.goto(1000, 1000)
    segments = []
    score = 0
    draw_score()


screen.listen()
screen.onkey(lambda: go("up"), "Up")
screen.onkey(lambda: go("down"), "Down")
screen.onkey(lambda: go("left"), "Left")
screen.onkey(lambda: go("right"), "Right")

draw_score()

while True:
    screen.update()
    edge = WIDTH // 2 - CELL // 2

    if abs(head.xcor()) > edge or abs(head.ycor()) > edge:
        reset()

    if head.distance(food) < CELL:
        food.goto(random.randrange(-edge + CELL, edge - CELL, CELL),
                  random.randrange(-edge + CELL, edge - CELL, CELL))
        segment = turtle.Turtle()
        segment.shape("square")
        segment.color("#94e2d5")
        segment.penup()
        segments.append(segment)
        score += 10
        high_score = max(high_score, score)
        draw_score()

    for i in range(len(segments) - 1, 0, -1):
        segments[i].goto(segments[i - 1].pos())
    if segments:
        segments[0].goto(head.pos())

    move()

    for segment in segments:
        if segment.distance(head) < CELL // 2:
            reset()

    turtle.time.sleep(0.1)
