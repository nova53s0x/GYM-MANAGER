from GYM_MANAGER.dependencies import Screen, BoxLayout, ScrollView
from GYM_MANAGER.dependencies import Button, sp, dp, Popup, Label, partial, TextInput
from GYM_MANAGER.back_end.back_end import show_members, add_achievements
import os

class ShowMembers(Screen):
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

#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def on_pre_enter(self, *args):
        self.refresh_member()

#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def refresh_member(self):
        self.main_layout.clear_widgets()
        scroll = ScrollView(pos_hint={'center_x': 0.5, 'y': 0.4})

        layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10),
            padding= dp(20)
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
                        neon_color= "00ff00"
                        )
                    )
                
                layout.add_widget(btn_mem)
                btn_mem.bind(on_release=partial(self.member_info, member))
                
            scroll.add_widget(layout)
            self.main_layout.add_widget(scroll)

#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def member_info(self, member, instance):

        layout = BoxLayout(
            orientation='vertical',
            spacing= 15,
            padding= 10,
            )
        
        btn_info = Button(
            text = "show info",
            font_size = sp(20),
            neon_color="00ff00",
            radius=10
        )
        btn_info.bind(on_release=partial(self.show_info, member))

        btn_achievements = Button(
            text = "Show achievements",
            font_size = sp(20),
            neon_color="00ff00",
            radius=10
        )
        btn_achievements.bind(on_release= partial(self.achievements, member))

        btn_add_achievements = Button(
            text= "Add achievements",
            font_size= sp(20),
            neon_color="00ff00",
            radius=10
        )

        layout.add_widget(btn_info)
        layout.add_widget(btn_achievements)
        layout.add_widget(btn_add_achievements)

        popup = Popup(
            title = member,
            title_size = sp(20),
            title_color = "00ffff",
            content = layout ,
            size_hint_x= 0.8,
            size_hint_y= 0.4,
            neon_color= "00ff00"
        )

        btn_add_achievements.bind(
            on_press=partial(self.add_achievements, member),
            on_release=popup.dismiss
            )
        
        popup.open()
        
#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def show_info(self, member, instance):
        path = os.path.join("GYM_MANAGER","data", "members_info", f"{member}.txt")
        with open(path, "r") as f:            

            layout = Label(
                text= f"{str(f.readline())}\n{str(f.readline())}\n{str(f.readline())}\n{str(f.readline())}",
                font_size=sp(18),
                )
            popup = Popup(
                    title = "member info",
                    title_size = sp(20),
                    title_color = "00ff00",
                    content = layout,
                    size_hint_x= 0.8,
                    size_hint_y= 0.4,
                    neon_color="00ff00"
                )

        popup.open()

#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def add_achievements(self, member, instance):
        layout = BoxLayout(
            orientation='vertical',
            padding = dp(10),
            spacing = dp(10),            
            )
        
        layout_btn = BoxLayout(
            orientation='horizontal',
            spacing = dp(10),
            padding = dp(10)
        )

        save_btn = Button(
            text = "save",
            font_size= sp(17),
            size_hint_y= 0.7,
            radius= dp(5),
            neon_color="00ff00"
        )

        close_btn = Button(
            text = "close",
            font_size= sp(17),
            size_hint_y= 0.7,
            radius= dp(5),
            neon_color="00ff00"
        )
        global inp
        inp = TextInput(
            font_size= sp(18),
            # size_hint_y = 0.5,
        )

        layout.add_widget(inp)
        layout_btn.add_widget(save_btn)
        layout_btn.add_widget(close_btn)
        layout.add_widget(layout_btn)

        popup = Popup(
            title = "Add Achievements",
            title_size = sp(20),
            content = layout,
            size_hint_x= 0.8,
            size_hint_y = 0.4,
            pos_hint={'center_x': 0.5, 'y': 0.5},
            auto_dismiss = False

        )
        save_btn.bind(
            on_press=partial(self.submit, member),
            on_release= popup.dismiss
            )
        close_btn.bind(on_release=popup.dismiss)
        popup.open()

#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def submit(self, member, instance):
        achievement = str(inp.text)
        if achievement != "":
            add_achievements(achievement, member)

#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------

    def achievements(self, member, instance):

        try:
            path = os.path.join("GYM_MANAGER","data", "member_achievements", f"{member}.txt")

            with open(path, "r") as achievement:

                label = Label(
                        text = achievement.read().strip(),
                        text_size = (dp(250), None),
                        valign = "top",
                        size_hint_y= None,
                        font_size= sp(17)
                    )

                label.bind(texture_size = lambda inst, val:
                        setattr(inst, "height", val[1])
                    )

                scroll = ScrollView(size_hint=(1, 1))
                scroll.add_widget(label)

                popup = Popup(
                        title = "Achievements",
                        title_size = sp(20),
                        title_color = "00ff00",
                        content = scroll,
                        size_hint_x= 0.8,
                        size_hint_y= 0.4,
                        neon_color="00ff00"
                    )
            
            popup.open()

        except:
            popup = Popup(
                    title = "achievements",
                    title_size = sp(20),
                    title_color = "00ff00",
                    content = Label(text = "NO achievements\navailable.", font_size= sp(18) ),
                    size_hint_x= 0.8,
                    size_hint_y= 0.4,
                    neon_color="00ff00"
                )
            
            popup.open()
            
#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------
    def back(self, instance):
        self.manager.current = "main_menu"
