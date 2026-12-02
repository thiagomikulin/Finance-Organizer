from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivy.uix.button import Button
from kivy.uix.widget import Widget


class NavBar(MDBoxLayout):

    def __init__(self, title, b_return=False, func_retorno=None, **kwargs):
        super().__init__(md_bg_color=(0,0,1,1), orientation='horizontal', **kwargs)
        self.title = title
        if b_return:
            self.b_return = Button(text='<--', size_hint=(0.2,0.5), pos_hint={'top':0.75})
            self.b_return.bind(on_press=func_retorno)
            self.add_widget(self.b_return)
        self.l_title = MDLabel(text=self.title, size_hint=(0.2,1), halign='center', text_color='white')
        self.space = Widget(size_hint=(0.6,1))
        self.add_widget(self.l_title)
        self.add_widget(self.space)

