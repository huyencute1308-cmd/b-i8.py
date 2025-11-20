import turtle
window = turtle.Screen()
window.bgcolor("white") 
window.title("Hoa Văn Turtle")

painter = turtle.Turtle()
painter.pensize(3)
painter.speed(0) 
painter.hideturtle() 

color_list = ["red", "green", "blue"]
NUM_CIRCLES = 12
RADIUS = 100
ANGLE = 360 / NUM_CIRCLES

for i in range(NUM_CIRCLES):
    color = color_list[i % len(color_list)] 
    painter.pencolor(color)
    painter.circle(RADIUS)
    painter.right(ANGLE) 

window.mainloop()
