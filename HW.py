import pgzrun,random

WIDTH = 600
HEIGHT = 400

alien = Actor("alien")
bg_color = (0, 0, 0)

def draw():
    screen.clear()
    screen.fill(bg_color)
    alien.draw()

def on_mouse_down():
    global bg_color
    bg_color = (random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255))

pgzrun.go()