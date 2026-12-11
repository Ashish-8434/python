import turtle
import colorsys

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.width(2)

# Draw large lotus base
for i in range(36):
    t.color(colorsys.hsv_to_rgb(i/36, 1, 1))
    t.circle(100, 60)
    t.left(100)
    t.circle(100, 60)
    t.left(10)

# Draw golden aura (halo)
t.penup()
t.goto(0, 0)
t.pendown()
t.color("gold")
for i in range(36):
    t.circle(150)
    t.left(10)

# Draw peacock feather (morpankh)
t.penup()
t.goto(0, 120)
t.pendown()
t.color("green")
t.begin_fill()
t.circle(40)
t.end_fill()
t.color("blue")
t.begin_fill()
t.circle(20)
t.end_fill()

# Draw lotus in hand
t.penup()
t.goto(-40, 60)
t.pendown()
t.color("pink")
t.begin_fill()
for i in range(6):
    t.circle(20, 60)
    t.left(120)
t.end_fill()

# Draw bangles (symbolic)
t.penup()
t.goto(-60, 40)
t.pendown()
t.color("gold")
t.circle(10)

# Write “राधा” at top
t.penup()
t.goto(-40, 200)
t.pendown()
t.color("orange")
t.write("राधा", font=("Arial", 48, "bold"))

# Add moonlight aura
t.penup()
t.goto(0, 250)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(30)
t.end_fill()

t.hideturtle()
turtle.done()


