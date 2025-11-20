import turtle
import random
colors = ["red", "green", "blue", "orange", "purple", "pink", "yellow"]

painter = turtle.Turtle()
painter.pensize(2)
painter.speed(0)      

for i in range(12):
    painter.pencolor(random.choice(colors))  
    painter.circle(100)                      
    painter.right(30)                        

turtle.done()
