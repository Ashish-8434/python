import turtle

t = turtle.Turtle()
t.speed(7)
turtle.bgcolor("#FFF3D6")

# Head
t.penup()
t.goto(0, -120)
t.pendown()
t.color("#4169E1")
t.begin_fill()
t.circle(120)
t.end_fill()

# Face
t.penup()
t.goto(-45, 20)
t.pendown()
t.color("black")
t.dot(12)

t.penup()
t.goto(45, 20)
t.pendown()
t.dot(12)

# Nose
t.penup()
t.goto(0, 5)
t.pendown()
t.setheading(-90)
t.forward(25)

# Smile
t.penup()
t.goto(-35, -35)
t.pendown()
t.setheading(-60)
t.circle(40, 120)

# Tilak
t.penup()
t.goto(0, 75)
t.pendown()
t.color("#FF8C00")
t.pensize(5)
t.setheading(-90)
t.forward(35)

# Crown
t.penup()
t.goto(-100, 100)
t.pendown()
t.color("#FFD700")
t.begin_fill()

t.goto(-70, 180)
t.goto(-20, 125)
t.goto(20, 180)
t.goto(70, 125)
t.goto(100, 100)
t.goto(0, 135)
t.goto(-100, 100)

t.end_fill()

# Peacock feather
t.penup()
t.goto(70, 145)
t.pendown()
t.color("green")
t.pensize(8)
t.setheading(70)
t.forward(80)

t.color("#228B22")
t.dot(35)

t.color("#1E90FF")
t.dot(22)

t.color("#FFD700")
t.dot(10)

# Flute
t.penup()
t.goto(-130, -90)
t.pendown()
t.color("#D2691E")
t.pensize(12)
t.setheading(0)
t.forward(260)

# Flute holes
t.color("black")
for x in [-70, -25, 20, 65]:
    t.penup()
    t.goto(x, -90)
    t.pendown()
    t.dot(6)

# Text
t.penup()
t.goto(-100, -200)
t.color("#8B0000")
t.write("Jai Shree Krishna", font=("Arial", 22, "bold"))

t.hideturtle()
turtle.done()