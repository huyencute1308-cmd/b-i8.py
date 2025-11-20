import turtle
import time

window = turtle.Screen()
window.bgcolor("lightgreen")
window.title("Vẽ Hình xoay Turtle") 

painter = turtle.Turtle()
painter.fillcolor('blue')
painter.pencolor('blue')
painter.pensize(3)
painter.speed(0) 

def drawsq(t, s):
    """Hàm vẽ một hình vuông với cạnh là s bằng bút vẽ t."""
    
    for i in range(4):
        t.forward(s)
        t.left(90)
for i in range(1, 180):
    painter.left(18)        
    drawsq(painter, 200)    

window.mainloop() 

