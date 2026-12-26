import pgzrun

WIDTH = 300
HEIGHT= 300

a = Actor("alien")
def draw():
    screen.fill("red")
    a.draw()
pgzrun.go()