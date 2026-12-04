from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.button import Button

from Code.App.Interface.navbar import NavBar

class Main(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.previous = ''

        self.bar = NavBar(title = 'Personal Resource Planning', size_hint=(1, 0.2), pos_hint={'top':1})
        self.b_geral = Button(text="Geral",size_hint=(1, 0.4), pos_hint={'top':0.8})
        self.b_geral.bind(on_press=self.switch_geral)
        self.b_movimentacoes = Button(text="Movimentações",size_hint=(1, 0.4))
        self.b_movimentacoes.bind(on_press=self.switch_movimentacoes)
        self.add_widget(self.bar)
        self.add_widget(self.b_geral)
        self.add_widget(self.b_movimentacoes)

    def switch_movimentacoes(self, *args):
        self.app.switch_screen('Movimentacoes')

    def switch_geral(self, *args):
        self.app.switch_screen('Geral')