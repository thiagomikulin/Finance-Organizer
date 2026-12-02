from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.boxlayout import MDBoxLayout
from kivy.uix.label import Label

import re
from datetime import datetime

formato_data = re.compile(r'\d{4}-\d{2}-\d{2}')

class Movement(MDBoxLayout):
    def __init__(self, movement_data, **kwargs):
        super().__init__(md_bg_color=(128,128,128,0.2), **kwargs)
        for info in movement_data:
            if info == None:
                info = '------'
            elif formato_data.match(str(info)):
                info = datetime.strptime(info, '%Y-%m-%d').date()
                info = datetime.strftime(info, "%d/%m/%Y")
                if info == '01/01/1900':
                    info = '--/--/----'
            #TODO adicionar coluna de edição
            self.add_widget(Label(text=str(info)))