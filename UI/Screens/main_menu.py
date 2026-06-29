from GYM_MANAGER.dependencies import Screen, BoxLayout, Button, dp, sp

class MainMenu(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical',
                spacing= dp(15),
                padding= dp(20),
                size_hint_y= 0.5,
                pos_hint={'center_x': 0.5, 'y': 0.25}
                )
        btn_1 = Button(
            text='Add member',
            font_size=sp(20),
            neon_color="33ff00"
            )
        btn_1.bind(on_press=self.add_member)

        btn_2 = Button(
            text='members',
            font_size=sp(20),
            neon_color="00ffff"
            )
        btn_2.bind(on_press= self.show_members)

        btn_3 = Button(
            text='tuition',
            font_size=sp(20),
            neon_color="ffff00"
            )
        btn_3.bind(on_press= self.tuition)

        btn_4 = Button(
            text='back',
            color="ff9900", 
            markup= True,
            font_size=sp(20),
            neon_color="ff6600"
            )
        btn_4.bind(on_press= self.back)

        layout.add_widget(btn_1)
        layout.add_widget(btn_2)
        layout.add_widget(btn_3)
        layout.add_widget(btn_4)
        self.add_widget(layout)

    def back(self, instance):
        self.manager.current = "main"

    def tuition(self, instance):
        self.manager.current = "tuition_menu"
        
    def add_member(self, instance):
        self.manager.current = "add_member"

    def show_members(self, instance):
        self.manager.current = "view_members"