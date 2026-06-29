from kivy.app import App
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp, sp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.scrollview import ScrollView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
# from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex
from GYM_MANAGER.back_end.back_end import add_member
from GYM_MANAGER.UI.custom_widgets.custom_Button import Button
from GYM_MANAGER.UI.custom_widgets.custom_input import TextInput
from GYM_MANAGER.UI.custom_widgets.custom_Popup import Popup
from functools import partial
