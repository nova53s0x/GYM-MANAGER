from .dependencies import App, Window, ScreenManager
from .UI.Screens.welcome_screen import WelcomeScreen
from .UI.Screens.main_menu import MainMenu
from .UI.Screens.add_member import AddMember
from .UI.Screens.show_members import ShowMembers
from .UI.Screens.tuitions import Tuition
from .UI.Screens.tuitions_paid import PaidSscreen
from .UI.Screens.tuitions_remaining import RemainScreen


Window.size=(360, 640)

class Gym_ManagerApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(WelcomeScreen(name= "main"))
        sm.add_widget(MainMenu(name= "main_menu"))
        sm.add_widget(Tuition(name= "tuition_menu"))
        sm.add_widget(AddMember(name= "add_member"))
        sm.add_widget(ShowMembers(name= "view_members"))
        sm.add_widget(PaidSscreen(name = "paid"))
        sm.add_widget(RemainScreen(name = "remain"))
        return sm
    
Gym_ManagerApp().run()
