from turtle import *

def draw_square(x, y, size=60):

    penup()            
    goto(x, y)         
    pendown()         
    for _ in range(4): 
        forward(size)
        left(90)
    penup()          

draw_square(0, 0)      
draw_square(100, 100)  
done() 
