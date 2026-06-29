from GYM_MANAGER.dependencies import Screen, Popup, Button, ScrollView, BoxLayout, partial, dp, sp, Label
from GYM_MANAGER.back_end.back_end import show_remained
import os


class RemainScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
    

        layout = BoxLayout(
            orientation='vertical',
            size_hint_y=dp(0.05),
            size_hint_x=dp(0.23),
            pos_hint={'center_x': 0.16, 'y': 0.9},
            )
        
        self.main_layout = BoxLayout(
            orientation='vertical',
            padding= sp(10),
            pos_hint={'center_x': 0.5, 'y': -0.1}
            )
        
        btn_back = Button(
            text='back',
            font_size=sp(20),
            neon_color="ff6600",
            radius= dp(6)
            )
        btn_back.bind(on_press=self.back)

        layout.add_widget(btn_back)
        self.add_widget(layout)
        self.add_widget(self.main_layout)


    def on_pre_enter(self, *args):
        self.refresh_pag()

    def refresh_pag(self):
        self.main_layout.clear_widgets()

        scroll = ScrollView(pos_hint={'center_x': 0.5, 'y': 0.4})

        layout = BoxLayout(
            orientation='vertical',
            spacing = dp(15),
            padding = dp(15),
            size_hint_y=None
        )

        layout.bind(minimum_height=layout.setter("height"))

        members = show_remained()

        if not members:
            layout.add_widget(
                Label(
                text="not remained member",
                size_hint_y=None,
                height=sp(40),
                font_size= sp(30))
                )
            
        else:
            for member in members:
                btn_mem = (
                    Button(
                        text=member,
                        font_size=20,
                        size_hint_y=None,
                        height= sp(40),
                        radius=10,
                        neon_color = "00ff00"
                        )
                    )
                
                btn_mem.bind(on_release=partial(self.popup_remained, member))
                layout.add_widget(btn_mem)
        scroll.add_widget(layout)
        self.main_layout.add_widget(scroll)


    def popup_remained(self, member, instanc):

        path = os.path.join("GYM_MANAGER","data", "tuitions", f"{member}.txt")

        with open(path, "r") as tuition:

            label = Label(
                    text = tuition.read().strip(),
                    text_size = (dp(250), None),
                    valign = "top",
                    size_hint_y= None,
                    font_size= sp(20)
                )

            label.bind(texture_size = lambda inst, val:
                    setattr(inst, "height", val[1])
                )

            scroll = ScrollView(size_hint=(1, 1))
            scroll.add_widget(label)

            popup = Popup(
                    title = "member info",
                    title_size = sp(20),
                    title_color = "00ff00",
                    content = scroll,
                    size_hint_x= 0.8,
                    size_hint_y= 0.4,
                    neon_color="00ff00"
                )
        
        popup.open()




    def back(self, instance):
        self.manager.current = "tuition_menu"