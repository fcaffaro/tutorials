import pygame as pg
from utils import *


class BoxGame(Game):

    def __init__(self):
        super(BoxGame, self).__init__()
        self.display.fill(COLORS.WHITE)
        pg.display.update()
        self.clock = pg.time.Clock()

    def start(self):
        print("Starting...")

        running = True
        while running:
            for event in pg.event.get():
                running = self.check_event(event)
                pg.display.update()
                self.clock.tick(DEFAULT_PARAMETERS.FRAME_REFRESH_RATE)

        self.close_game()

    def check_event(self, event):
        if self.__closing_event(event):
            return False
        elif self.__mouse_event(event):
            x, y = event.pos
            pg.draw.rect(self.display, COLORS.BLUE, [x, y, 10, 10])
            return True
        else:
            return True


    def __mouse_event(self, event):
        return event.type == pg.MOUSEBUTTONDOWN




if __name__ == '__main__':
    game = BoxGame()
    game.start()