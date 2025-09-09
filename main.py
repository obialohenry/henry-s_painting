import turtle
import random as rand

turtle.colormode(255)
timmy = turtle.Turtle()
timmy.hideturtle()
timmy.shape("classic")
timmy.speed(0)
timmy.penup()

DOT_SIZE = 20
SPACING = 50
ROWS = 10
COLS = 10
START_Y = -225.0
START_X = -225.0

colors_in_rgb = [(233, 233, 232), (231, 233, 237), (236, 231, 234), (222, 232, 226), (208, 160, 82), (54, 89, 131), (146, 91, 40), (140, 26, 48), (222, 206, 108), (132, 177, 203), (158, 45, 83), (47, 55, 103), (167, 160, 38), (128, 189, 143), (84, 20, 44), (36, 42, 70), (187, 93, 105), (187, 139, 170), (84, 123, 181), (59, 39, 31), (78, 153, 165), (88, 157, 91), (195, 79, 72), (45, 74, 78), (161, 202, 220), (80, 73, 44), (57, 131, 121), (218, 176, 188), (220, 183, 166), (166, 207, 165)]

for row in range(ROWS):
    timmy.penup()
    y = START_Y + (row * SPACING)
    timmy.setposition(START_X, y)
    for _ in range(COLS):
        timmy.dot(DOT_SIZE, rand.choice(colors_in_rgb))
        timmy.penup()
        timmy.forward(SPACING)
        timmy.pendown()


my_screen = turtle.Screen()
my_screen.exitonclick()