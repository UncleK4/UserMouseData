#Simple game that leaves a stamp every time the user clicks on the screen
import pygame as py
size = (400, 300)
screen = py.display.set_mode(size)

while True:
    for ev in py.event.get():
        if ev.type == py.MOUSEBUTTONUP:
            pos = py.mouse.get_pos()
            col = (0,243,248)
            py.draw.circle(
                screen, col, pos, 18, 8
            )
            py.display.update()
