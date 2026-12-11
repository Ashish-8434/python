import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(10)
t.width(2)

n, h = 36, 0
for i in range(100):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    t.color(c)
    h += 1 / n
    t.forward(i * 2)
    t.left(59)

turtle.done()
