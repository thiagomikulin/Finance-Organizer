import kivy
from kivymd.app import MDApp
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager

from Code.App.Screens.general_screen import General
from Code.App.Screens.main_screen import Main
from Code.App.Screens.movements_screen import Movements
from Code.App.Screens.new_mv_screen import SpecificMovementScreen
from Code.dbproxy import DBProxy

class MyApp(MDApp):

    def build(self):
        self.dbproxy = DBProxy('dbcontas.sqlite')
        self.sm = ScreenManager()
        self.screens = {
            "Main":Main(app=self, name='Main'),
            "Geral":General(app=self, name='Geral'),
            "Movimentacoes":Movements(app=self, name='Movimentacoes'),
            "Nova Movimentacao":SpecificMovementScreen(app=self, name='Nova Movimentacao')
        }
        for tela in self.screens.values():
            self.sm.add_widget(tela)
        self.sm.current="Main"
        self.previous = ''

        #Depuração de tamanho de tela
        Window.size = (30*18, 30*37) #aspect ratio 18/37

        return self.sm

    def switch_screen(self, nome):
        if type(nome) == str:
            self.sm.switch_to(self.screens[nome], direction='left')
        else:
            if nome.text == '<--':
                self.previous = self.screens[self.sm.current].previous
                self.sm.switch_to(self.screens[self.previous], direction='right')