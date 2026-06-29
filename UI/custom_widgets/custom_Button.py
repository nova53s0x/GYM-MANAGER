from kivy.uix.button import Button
from kivy.utils import get_color_from_hex
from kivy.graphics import Color, RoundedRectangle

class Button(Button):
    def __init__(self, neon_color="00ffff",radius=20, **kwargs):
        super(Button, self).__init__(**kwargs)
        self.background_normal= ""
        self.background_down= ""
        self.background_color= (0, 0, 0, 0)

        with self.canvas.before:

            Color(*get_color_from_hex(neon_color))

            self.border_rect = RoundedRectangle(
                pos = (self.x - 2, self.y - 2),
                size = (self.width + 4, self.height + 4),
                radius = [radius]

            )

            Color(0, 0, 0, 1)
            self.bg_rect = RoundedRectangle(
                pos = self.pos,
                size = self.size,
                radius = [radius]

            )

        self.bind(pos= self.update_rect, size= self.update_rect)

    def update_rect(self, *args):
        self.border_rect.pos = (self.x - 2, self.y - 2)
        self.border_rect.size = (self.width + 4, self.height +4)
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size