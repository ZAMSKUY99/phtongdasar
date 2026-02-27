# Python program to draw patterns using Turtle
import turtle
import time
import random

print("This program draws shapes based on the number you enter in a uniform pattern.")

num_str = input("Enter the number of sides of the shape: ")

if not num_str.isdigit():
    print("Please enter a valid number.")
    exit()

sides = int(num_str)
angle = 360 / sides

turtle.speed(0)
turtle.penup()
turtle.goto(0, 0)

num_shapes = 30

for j in range(num_shapes):
    turtle.color(random.random(), random.random(), random.random())
    turtle.forward(20)
    turtle.left(45)

    turtle.pendown()
    turtle.begin_fill()
    for i in range(sides):
        turtle.forward(40)
        turtle.left(angle)
    turtle.end_fill()
    turtle.penup()

time.sleep(10)
turtle.bye()