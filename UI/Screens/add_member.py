from GYM_MANAGER.dependencies import Screen, BoxLayout, Button, TextInput, sp, dp
from GYM_MANAGER.dependencies import add_member, Popup, Label
class AddMember(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        self.layout = BoxLayout(
            orientation='vertical',
            spacing=dp(10),
            padding=dp(20),
            size_hint_y=0.55,
            pos_hint={'center_x': 0.5, 'y': 0.4}
            )
        
        self.add_widget(self.layout)
        
    def on_pre_enter(self, *args):
        self.refresh_pag()

    def refresh_pag(self):

        self.layout.clear_widgets()

        btn_layout = BoxLayout(
            orientation='horizontal',
            spacing = dp(20),
            padding = dp(10),
            size_hint_y= 0.8
        )

        self.name_input = TextInput(
            hint_text= "Name",
            multiline= False,
            font_size=sp(20),
            size_hint_y= 0.6,
            neon_color= (0, 1, 0, 1),
            on_focus_color= (0, 0.5, 0, 1)
            
        )

        self.last_name_input = TextInput(
            hint_text= "Last Name",
            multiline= False,
            font_size=sp(20),
            size_hint_y= 0.6,
            neon_color= (0, 1, 0, 1),
            on_focus_color= (0, 0.5, 0, 1)
        )

        self.number_phone_input = TextInput(
            hint_text= "Number Phone",
            multiline= False,
            font_size=sp(20),
            size_hint_y= 0.6,
            neon_color= (0, 1, 0, 1),
            on_focus_color= (0, 0.5, 0, 1)
        )

        self.level_input = TextInput(
            hint_text= "Level",
            multiline= False,
            font_size=sp(20),
            size_hint_y= 0.6,
            neon_color= (0, 1, 0, 1),
            on_focus_color= (0, 0.5, 0, 1)
        ) 


        btn_close = Button(
            text="close",
            font_size=sp(20),
            neon_color="ff6600",
            radius=10
        )
        
        btn_close.bind(on_press= self.back)
        btn_save = Button(
            text="save",
            font_size=sp(20),
            neon_color="33ff00",
            radius=10
        )

        btn_save.bind(on_press=self.submit)

        self.layout.add_widget(self.name_input)
        self.layout.add_widget(self.last_name_input)
        self.layout.add_widget(self.number_phone_input)
        self.layout.add_widget(self.level_input)
        btn_layout.add_widget(btn_close)
        btn_layout.add_widget(btn_save)
        self.layout.add_widget(btn_layout)

    
    def submit(self, instance):
        name = self.name_input.text
        last_name = self.last_name_input.text
        phone = self.number_phone_input.text
        level = self.level_input.text
        color = ("white", "green", "blue", "red", "black")
        if name and last_name and phone.isnumeric() and level in color:
            add_member(name=name, last_name=last_name, phone=phone, level=level)

            popup = Popup(
                title= "Add member",
                title_color = "33ffff",
                title_size = sp(20),
                content=Label(text='Added Member', font_size= sp(20)),
                size_hint_x= 0.8,
                size_hint_y= 0.55,
                pos_hint={'center_x': 0.5, 'y': 0.4}
            )
            self.back()
            popup.open()
        
        else:

            popup = Popup(
                title= "ERROR!",
                title_color = (1, 0, 0, 1),
                title_size = sp(20),
                content = Label(text = "Please enter\nall values correctly ", font_size=sp(18)),
                size_hint_x= 0.8,
                size_hint_y= 0.55,
                pos_hint={'center_x': 0.5, 'y': 0.4}
            )
            popup.open()

    def back(self, *instance):
        self.manager.current = "main_menu"

