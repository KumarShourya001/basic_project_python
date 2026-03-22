from turtle import *
import random
def square():
    for j in range(4):
        turtle.begin_fill()
        turtle.forward(300)
        turtle.right(90)
        print(turtle.position())
        turtle.fillcolor("violet")
        turtle.end_fill()
    


def pen(x,y):
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()


ws = Screen()
turtle = Turtle()
x=0
y=0
# turtle.up()
seti = turtle.setpos(x,y)

square()
x=0
y=0
for i in range(4) :
    
    begin_fill()
    if(x<200 and y == 0):
        x=x+100
        y=0
        pen(x,y)
        turtle.right(90)
        turtle.forward(300)
        turtle.setheading(0)
        turtle.fillcolor((int(random.random()),int(random.random()),int(random.random())))
    
    else:
        y=y-100
        x=0
        pen(x,y)
        turtle.forward(300)
        
    





