from GYM_MANAGER.dependencies import Screen, BoxLayout, Button, sp, dp

class Tuition(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(
            orientation='vertical',
            spacing= dp(15),
            padding= dp(25),
            size_hint_y= 0.35,
            pos_hint={'center_x': 0.5, 'y': 0.35}
            )

        btn_paid = Button(
            text='paid',
            font_size=sp(25),
            neon_color="00ff00"
        )
        btn_paid.bind(on_release=self.paid)

        btn_remaining = Button(
            text='remaining',
            font_size=sp(25),
            neon_color="ffff00"
            )
        btn_remaining.bind(on_release= self.remaining)

        btn_back = Button(
            text='back',
            color= "ff9900",
            font_size=sp(25),
            neon_color="ff9900"
        )
        btn_back.bind(on_press= self.back)

        layout.add_widget(btn_paid)
        layout.add_widget(btn_remaining)
        layout.add_widget(btn_back)
        self.add_widget(layout)

    def back(self, instance):
        self.manager.current = "main_menu"

    def paid(self, instance):
        self.manager.current = "paid"

    def remaining(self, instance):
        self.manager.current = "remain"
