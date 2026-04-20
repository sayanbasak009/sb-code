import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")

# Turtle setup
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colors = ["red", "yellow", "blue", "green", "orange", "purple"]

# Design
for i in range(200):
    pen.pencolor(colors[i % 6])
    pen.forward(i * 2)
    pen.right(59)

turtle.done()