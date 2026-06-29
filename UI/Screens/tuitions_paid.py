from GYM_MANAGER.dependencies import Screen, BoxLayout, ScrollView
from GYM_MANAGER.dependencies import Button, TextInput, Popup, Label
from GYM_MANAGER.dependencies import dp, sp, partial
from GYM_MANAGER.back_end.back_end import show_members, remain

class PaidSscreen(Screen):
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

        members = show_members()

        if not members:
            layout.add_widget(
                Label(
                text="not add member",
                size_hint_y=None,
                height=sp(40))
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
                
                btn_mem.bind(on_release=partial(self.popup_tuitions, member))
                layout.add_widget(btn_mem)
        scroll.add_widget(layout)
        self.main_layout.add_widget(scroll)

    
    def popup_tuitions(self, memebr, instanc):
        layout = BoxLayout(
            orientation='vertical',
            spacing = dp(10),
            padding = dp(10)
        )

        btn_layout =  BoxLayout(
            orientation='horizontal',
            spacing = dp(15),
            padding = dp(5)
        )
        self.date_input = TextInput(
            hint_text = "Enter Date",
            multiline = False,
            font_size=sp(18),
            neon_color= (0, 1, 0, 1),
            on_focus_color= (0, 0.5, 0, 1)
        )

        self.amount_input = TextInput(
            hint_text = "Enter Amount",
            multiline = False,
            font_size= sp(18),
            neon_color= (0, 1, 0, 1),
            on_focus_color= (0, 0.5, 0, 1)
        )

        save_btn = Button(
            text='Save',
            font_size= sp(18),
            radius= dp(5),
            neon_color= "00ff00"
        )

        save_btn.bind(on_release=partial(self.save_tuition, memebr))

        close_btn = Button(
            text='Close',
            font_size= sp(18),
            radius= dp(5),
            neon_color= "00ff00"
        )

        btn_layout.add_widget(save_btn)
        btn_layout.add_widget(close_btn)
        layout.add_widget(self.date_input)
        layout.add_widget(self.amount_input)
        layout.add_widget(btn_layout)


        popup = Popup(
            title = memebr,
            title_size = sp(20),
            neon_color= "00ff00",
            content = layout,
            size_hint_x= 0.8,
            size_hint_y= 0.4,
            pos_hint={'center_x': 0.5, 'y': 0.5}
        )

        close_btn.bind(on_release= popup.dismiss)
        save_btn.bind(on_release= popup.dismiss)
        popup.open()

    
    def save_tuition(self, member, instanc):

        date = self.date_input.text
        amount = self.amount_input.text

        if date and amount != "":
            remain(date = date , amount = amount, name = member)

            popup = Popup(
                title= "Add member",
                title_color = "33ffff",
                title_size = sp(20),
                content=Label(text='saved tuition'),
                size_hint_x= 0.8,
                size_hint_y= 0.55,
                pos_hint={'center_x': 0.5, 'y': 0.4}
            )

            popup.open()

    def back(self, instance):
        self.manager.current = "tuition_menu"