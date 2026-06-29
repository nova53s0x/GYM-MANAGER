from kivy.uix.textinput import TextInput
from kivy.graphics import Color, Rectangle, Line

class TextInput(TextInput):
    def __init__(self,
         neon_color = (1, 1, 1, 1),
         text_color = (1, 1, 1, 1),
         on_focus_color = (0.5, 0.5, 0.5, 1),
         on_focus_text_color = (0.5, 0.5, 0.5, 1),
         **kwargs):
        super().__init__(**kwargs)

        global _neon_color
        global _text_color
        global _on_focus_color
        global _on_focus_text_color

        _neon_color = neon_color
        _text_color = text_color
        _on_focus_color = on_focus_color
        _on_focus_text_color = on_focus_text_color

        self.background_color = (0, 0, 0, 0)
        self.foreground_color = (1, 1, 1, 1)
        self.padding = [10, 10]


        with self.canvas.before:

            Color(0, 0, 0, 1)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)

            self.neon_color = Color(0, 0.5, 0, 1)
            self.neon = Line(width=1, rectangle=(self.x - 2, self.y - 2, self.width + 4, self.height + 4))

            self.text_color = Color(text_color)
            self.neon2 = Line(rectangle=(0, 0, 0, 0))

        self.bind(pos=self.update_graphics, size=self.update_graphics, focus=self.on_focus)

    def update_graphics(self, *args):

        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.neon.rectangle = (self.x - 2, self.y - 2, self.width + 4, self.height + 4)
        self.neon2.rectangle = (0, 0, 0, 0)

    def on_focus(self, instance, value):

        if value:
            self.neon_color.rgba = (_neon_color)
            self.text_color.rgba = (_text_color)
        else:
            self.neon_color.rgba = (_on_focus_color)
            self.text_color.rgba = (_on_focus_text_color)
