# 
# Python Problem Solver
# Week 15 Problem 3: Drunk Spider
#

import turtle, math

window = turtle.Screen()
window.bgcolor("#000000")
spider = turtle.Turtle()
spider.color("#EEEEEE")
spider.speed(0)
spider.pensize(2)

def drawArc(radius, startingAngle, angle):
    spider.setheading(startingAngle + 90)
    spider.circle(radius, angle) 

def drawSpiderWeb(t, layers):   
    for threads in range(t):
        spider.forward(12 * 3 * layers + 20)
        spider.back(12 * 3 * layers + 20)
        spider.left(360 / t)

    for i in range(1, layers + 1):
        spider.forward(12 * 3)
        for j in range(t):
            drawArc(12 * 3 * i * math.tan(math.pi / t), 90 - j * 360 / t, 180 - 360.0 / t)

    spider.hideturtle()
    input()
   
threads = int(input("Input the number of main threads: "))
layers = int(input("Input the number of layers of web: "))
drawSpiderWeb(threads, layers)
