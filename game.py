import pgzrun
from random import randint


WIDTH=500
HEIGHT=500
TITLE="alien attack"

alien=Actor("alien")
msg=""

def draw():
    screen.clear()
    screen.fill("#83AF9B")
    alien.draw()
    screen.draw.text(msg,center=(380,20),fontsize=30,color="#480F2D")

def update():
    pass

def place_alien():
    alien.x = randint(50,450)
    alien.y = randint(50,450)

def on_mouse_down(pos):
    global msg
    if alien.collidepoint(pos):
        place_alien()
        msg="GOOD SHOT"
    else:
        msg="OOPS!YOU MISSED "

            









place_alien()
pgzrun.go()
    
