import pyglet
import random

# Creación del escenario
window = pyglet.window.Window(1000, 600, 'Prueba 2', resizable = True)
WIDTH = window.width
HEIGHT = window.height

# Estrellas
stars = pyglet.graphics.Batch()
numStars = random.randint(200,250)
starsList = numStars * [None]

for i in range(0,numStars):
    x_pos = random.randint(1, WIDTH)
    y_pos = random.randint(1,HEIGHT*2)
    rExt = random.randint(1,4)
    rInt = random.randint(1,2)
    Spikes = random.randint(4,6)
    starsList[i] = pyglet.shapes.Star(x_pos, y_pos, rExt, rInt,
                                    Spikes, 0, color=(250,250,250), batch=stars)

def moveStars(dt):
    for i in range(0,numStars):
        if starsList[i].y > 0:
            starsList[i].y -= dt * 200
        elif starsList[i].y <= 0:
            newx_pos = random.randint(1, WIDTH)
            starsList[i].y = random.randint(HEIGHT,HEIGHT*3)
            starsList[i].x = newx_pos

# Creación de las naves
NAVES = pyglet.graphics.Batch()

A = WIDTH/2
L = HEIGHT/2
frenteNave1_1 = pyglet.shapes.Triangle(x=A+0.5, y=L+15, x2=A+15, y2=L-70, x3=A+0.5, y3=L-100, color=(200,220,220),batch=NAVES)
frenteNave2_1 = pyglet.shapes.Triangle(x=A-0.5, y=L+15, x2=A-15, y2=L-70, x3=A-0.5, y3=L-100, color=(200,220,220),batch=NAVES)
pataNave1_1 = pyglet.shapes.Triangle(x=A-8, y=L-70, x2=A-23, y2=L-60, x3=A-63, y3=L-120, color=(200,220,220), batch=NAVES)
pataNave2_1 = pyglet.shapes.Triangle(x=A+8, y=L-70, x2=A+23, y2=L-60, x3=A+63, y3=L-120, color=(200,220,220), batch=NAVES)
aleronNave1_1 = pyglet.shapes.Triangle(x=A-12, y=L-20, x2=A-8, y2=L-70, x3=A-20, y3=L-70, color=(100,140,140), batch=NAVES)
aleronNave2_1 = pyglet.shapes.Triangle(x=A+12, y=L-20, x2=A+8, y2=L-70, x3=A+20, y3=L-70, color=(100,140,140), batch=NAVES)
aleronNave3_1 = pyglet.shapes.Triangle(x=A-22, y=L-115, x2=A-10, y2=L-70, x3=A-18, y3=L-70, color=(100,140,140), batch=NAVES)
aleronNave4_1 = pyglet.shapes.Triangle(x=A+22, y=L-115, x2=A+10, y2=L-70, x3=A+18, y3=L-70, color=(100,140,140), batch=NAVES)

frenteNave1_2 = pyglet.shapes.Triangle(x=A-149.5, y=L-35, x2=A-135, y2=L-120, x3=A-149.5, y3=L-150, color=(200,220,220),batch=NAVES)
frenteNave2_2 = pyglet.shapes.Triangle(x=A-150.5, y=L-35, x2=A-165, y2=L-120, x3=A-150.5, y3=L-150, color=(200,220,220),batch=NAVES)
pataNave1_2 = pyglet.shapes.Triangle(x=A-158, y=L-120, x2=A-173, y2=L-110, x3=A-213, y3=L-170, color=(200,220,220), batch=NAVES)
pataNave2_2 = pyglet.shapes.Triangle(x=A-142, y=L-120, x2=A-127, y2=L-110, x3=A-87, y3=L-170, color=(200,220,220), batch=NAVES)
aleronNave1_2 = pyglet.shapes.Triangle(x=A-162, y=L-70, x2=A-158, y2=L-120, x3=A-170, y3=L-120, color=(100,140,140), batch=NAVES)
aleronNave2_2 = pyglet.shapes.Triangle(x=A-138, y=L-70, x2=A-142, y2=L-120, x3=A-130, y3=L-120, color=(100,140,140), batch=NAVES)
aleronNave3_2 = pyglet.shapes.Triangle(x=A-172, y=L-165, x2=A-160, y2=L-120, x3=A-168, y3=L-120, color=(100,140,140), batch=NAVES)
aleronNave4_2 = pyglet.shapes.Triangle(x=A-128, y=L-165, x2=A-140, y2=L-120, x3=A-132, y3=L-120, color=(100,140,140), batch=NAVES)

frenteNave1_3 = pyglet.shapes.Triangle(x=A-299.5, y=L-85, x2=A-285, y2=L-170, x3=A-299.5, y3=L-200, color=(200,220,220),batch=NAVES)
frenteNave2_3 = pyglet.shapes.Triangle(x=A-300.5, y=L-85, x2=A-315, y2=L-170, x3=A-300.5, y3=L-200, color=(200,220,220),batch=NAVES)
pataNave1_3 = pyglet.shapes.Triangle(x=A-308, y=L-170, x2=A-323, y2=L-160, x3=A-363, y3=L-220, color=(200,220,220), batch=NAVES)
pataNave2_3 = pyglet.shapes.Triangle(x=A-292, y=L-170, x2=A-277, y2=L-160, x3=A-237, y3=L-220, color=(200,220,220), batch=NAVES)
aleronNave1_3 = pyglet.shapes.Triangle(x=A-312, y=L-120, x2=A-308, y2=L-170, x3=A-320, y3=L-170, color=(100,140,140), batch=NAVES)
aleronNave2_3 = pyglet.shapes.Triangle(x=A-288, y=L-120, x2=A-292, y2=L-170, x3=A-280, y3=L-170, color=(100,140,140), batch=NAVES)
aleronNave3_3 = pyglet.shapes.Triangle(x=A-322, y=L-215, x2=A-310, y2=L-170, x3=A-318, y3=L-170, color=(100,140,140), batch=NAVES)
aleronNave4_3 = pyglet.shapes.Triangle(x=A-278, y=L-215, x2=A-290, y2=L-170, x3=A-282, y3=L-170, color=(100,140,140), batch=NAVES)

frenteNave1_4 = pyglet.shapes.Triangle(x=A+150.5, y=L-35, x2=A+165, y2=L-120, x3=A+150.5, y3=L-150, color=(200,220,220),batch=NAVES)
frenteNave2_4 = pyglet.shapes.Triangle(x=A+149.5, y=L-35, x2=A+135, y2=L-120, x3=A+149.5, y3=L-150, color=(200,220,220),batch=NAVES)
pataNave1_4 = pyglet.shapes.Triangle(x=A+142, y=L-120, x2=A+127, y2=L-110, x3=A+87, y3=L-170, color=(200,220,220), batch=NAVES)
pataNave2_4 = pyglet.shapes.Triangle(x=A+158, y=L-120, x2=A+173, y2=L-110, x3=A+213, y3=L-170, color=(200,220,220), batch=NAVES)
aleronNave1_4 = pyglet.shapes.Triangle(x=A+138, y=L-70, x2=A+142, y2=L-120, x3=A+130, y3=L-120, color=(100,140,140), batch=NAVES)
aleronNave2_4 = pyglet.shapes.Triangle(x=A+162, y=L-70, x2=A+158, y2=L-120, x3=A+170, y3=L-120, color=(100,140,140), batch=NAVES)
aleronNave3_4 = pyglet.shapes.Triangle(x=A+128, y=L-165, x2=A+140, y2=L-120, x3=A+132, y3=L-120, color=(100,140,140), batch=NAVES)
aleronNave4_4 = pyglet.shapes.Triangle(x=A+172, y=L-165, x2=A+160, y2=L-120, x3=A+168, y3=L-120, color=(100,140,140), batch=NAVES)

frenteNave1_5 = pyglet.shapes.Triangle(x=A+300.5, y=L-85, x2=A+315, y2=L-170, x3=A+300.5, y3=L-200, color=(200,220,220),batch=NAVES)
frenteNave2_5 = pyglet.shapes.Triangle(x=A+299.5, y=L-85, x2=A+285, y2=L-170, x3=A+299.5, y3=L-200, color=(200,220,220),batch=NAVES)
pataNave1_5 = pyglet.shapes.Triangle(x=A+292, y=L-170, x2=A+277, y2=L-160, x3=A+237, y3=L-220, color=(200,220,220), batch=NAVES)
pataNave2_5 = pyglet.shapes.Triangle(x=A+308, y=L-170, x2=A+323, y2=L-160, x3=A+363, y3=L-220, color=(200,220,220), batch=NAVES)
aleronNave1_5 = pyglet.shapes.Triangle(x=A+288, y=L-120, x2=A+292, y2=L-170, x3=A+280, y3=L-170, color=(100,140,140), batch=NAVES)
aleronNave2_5 = pyglet.shapes.Triangle(x=A+312, y=L-120, x2=A+308, y2=L-170, x3=A+320, y3=L-170, color=(100,140,140), batch=NAVES)
aleronNave3_5 = pyglet.shapes.Triangle(x=A+278, y=L-215, x2=A+290, y2=L-170, x3=A+282, y3=L-170, color=(100,140,140), batch=NAVES)
aleronNave4_5 = pyglet.shapes.Triangle(x=A+322, y=L-215, x2=A+310, y2=L-170, x3=A+318, y3=L-170, color=(100,140,140), batch=NAVES)

@window.event
def on_draw():
    window.clear()
    for i in range(0, numStars):
        starsList[i].draw()
    NAVES.draw()

if __name__ == '__main__':
    pyglet.clock.schedule_interval(moveStars, 1/200)
    pyglet.app.run()