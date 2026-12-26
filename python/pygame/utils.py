class DEFAULT_PARAMETERS:
    SMALL_WINDOW = (800, 600)
    FRAME_REFRESH_RATE = 30

class COLORS:
    BLUE = (0, 0, 255)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (255, 255, 255)



from abc import abstractmethod, ABC
import pygame as pg

class Game(ABC):

    def __init__(self, size = DEFAULT_PARAMETERS.SMALL_WINDOW, title = 'pg!'):
        self.display = pg.display.set_mode(size)
        pg.display.set_caption(title)
        self.clock = pg.Clock()


    def start(self):
        is_running = True

        while is_running:
            for event in pg.event.get():
                is_running = self.check_event(event)
                pg.display.update()
                self.clock.tick(DEFAULT_PARAMETERS.FRAME_REFRESH_RATE)

        self.close_game()

    @abstractmethod
    def check_event(self, event): ...

    def __closing_event(self, event):
        return event.type == pg.QUIT or event.type == pg.KEYDOWN and (event.key == pg.K_ESCAPE or event.key == pg.K_q)

    def close_game(self):
        print("Game Over!")
        pg.quit()