import turtle

# ---- Color coding: change these to recolor each part --------
HEART_COLOR = "maroon"   # red
PETAL_COLOR = "#ED93B1"   # pink
CENTER_COLOR = "#EF9F27"  # amber
STEM_COLOR = "#639922"    # green
LEAF_COLOR = "#97C459"    # light green
BG_COLOR = "#FFF8F0"      # cream

screen = turtle.Screen()
screen.setup(900, 600)
screen.bgcolor(BG_COLOR)
screen.title("Love and flower")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(3)


def goto(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def draw_heart(x, y, size, color):
    goto(x, y)
    t.setheading(140)
    t.color("#A32D2D", color)
    t.begin_fill()
    t.forward(size)
    t.circle(-size * 0.5, 200)
    t.setheading(60)
    t.circle(-size * 0.5, 200)
    t.forward(size)
    t.end_fill()


def draw_petal(x, y, heading, length, color):
    goto(x, y)
    t.setheading(heading)
    t.color("#993556", color)
    t.begin_fill()
    for _ in range(2):
        t.circle(length, 60)
        t.left(120)
    t.end_fill()


def draw_flower(cx, cy, petals=8):
    t.color(STEM_COLOR)
    t.pensize(8)
    goto(cx, cy)
    t.setheading(-90)
    t.forward(220)
    t.pensize(2)
    draw_petal(cx, cy - 120, 20, 90, LEAF_COLOR)
    draw_petal(cx, cy - 160, 160, 90, LEAF_COLOR)
    for i in range(petals):
        draw_petal(cx, cy, i * (360 / petals), 110, PETAL_COLOR)
    goto(cx, cy - 25)
    t.setheading(0)
    t.color("#854F0B", CENTER_COLOR)
    t.begin_fill()
    t.circle(25)
    t.end_fill()


draw_heart(-250, -20, 160, HEART_COLOR)
draw_flower(200, 120)

screen.exitonclick()