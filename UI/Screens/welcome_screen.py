from GYM_MANAGER.dependencies import BoxLayout, Screen, dp, sp, App
from GYM_MANAGER.dependencies import Label, Button, Popup

class WelcomeScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        layout = BoxLayout(orientation='vertical',
                           size_hint_x=dp(1),
                           size_hint_y=dp(0.6),
                           pos_hint={'x': 0, 'y': 0.55}
                           )

        btn_layout0 = BoxLayout(orientation='vertical',
                            spacing=15,
                            padding=20,
                            size_hint_y= dp(0.4),
                            pos_hint={'center_x': 0.5, 'y': 0.23}
                            )


        label = Label(
            text= "[color=00ffff]Gym Manager[/color]",
            markup=True,
            font_size=sp(30),
            size_hint_x=dp(1),
            size_hint_y=dp(0.5)
            )
        
        btn_main_meno = Button(
            text= "main Menu",
            font_size=sp(20),
            radius=12,
            neon_color= "00ff00"
            )
        
        btn_main_meno.bind(on_press=self.goto_main_menu)

        btn_about = Button(
            text= "About",
            font_size=sp(20),
            neon_color="00ff00",
            radius= 12
            )
        btn_about.bind(on_press=self.about)

        btn_exit = Button(
            text='exit',
            color='ff0000',
            font_size=sp(20),
            neon_color="ff0000",
            radius= 12
            )
        btn_exit.bind(on_press=self.exit_app)

        layout.add_widget(label)
        btn_layout0.add_widget(btn_main_meno)
        btn_layout0.add_widget(btn_about)
        btn_layout0.add_widget(btn_exit)

        self.add_widget(layout)
        self.add_widget(btn_layout0)


    def about(self, instance):
        layout = BoxLayout(orientation='vertical')
        label = Label(
            text="name : Gym Manager\n\ncreater : Root53S0X\nversion : 0.1.0\nprograming langouge: python",
            font_size=sp(18)
                      )
        layout.add_widget(label)

        popup = Popup(
            title="About App",
            title_size= sp(18),
            title_color=("00ff00"),
            content=layout,
            size_hint_x=dp(0.8),
            size_hint_y=dp(0.4),
            pos_hint={'center_x': 0.5, 'y': 0.35},
            radius=50,
            neon_color = "00ff00"
          )
        popup.open()

    def goto_main_menu(self, instance):
        self.manager.current = "main_menu"

    def exit_app(self, instance):
        App.get_running_app().stop()
