from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.uix.scrollview import ScrollView
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.effects.dampedscroll import DampedScrollEffect
from kivy.effects.scroll import ScrollEffect

from Code.App.Interface.button_row import ButtonRow
from Code.App.Interface.movement import Movement
from Code.App.Interface.navbar import NavBar

class Movements(Screen):

    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app

        self.limit = 100
        self.growth_offset = 100
        self.cur_offset = 0
        self.page = 1
        self.num_pages = 0
        self.previous = 'Main'
        self.cur_movements = [] #utilizada para detecção do scroll

        self.navbar = NavBar('Movimentações', b_return=True, func_retorno=self.app.switch_screen, size_hint=(1,0.15), pos_hint={'top':1})
        self.add_movimento = Button(text='Adicionar \nMovimentação', size_hint=(0.2,0.5), pos_hint={'top':0.75})
        self.add_movimento.bind(on_press=self.adicionar_movimento)
        self.navbar.add_widget(self.add_movimento)


        self.grid = GridLayout(cols=1, spacing=10, size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter('height'))

        #TODO transformar em filtro
        self.colunas = Movement(['ID', 'Data', 'Tipo', 'Categoria', 'Local', 'Descrição', 'Valor', 'Status', 'Vencimento', 'Banco'], size_hint=(1,None), size=(Window.width, Window.width / 20), pos_hint={'top':0.85})
        self.scroll = ScrollView(size_hint=(1,None), size=(Window.width, (Window.height // 20) * 23), pos_hint={'top':0.8}, effect_cls=ScrollEffect)
        self.paginas = ButtonRow(self.load_new_page, size_hint=(1, 0.1), pos_hint={'top':0.1})

        self.scroll.add_widget(self.grid)
        self.add_widget(self.colunas)
        self.add_widget(self.navbar)
        self.add_widget(self.scroll)
        self.add_widget(self.paginas) #Barra de páginas

    def on_pre_enter(self):
        '''
        Função para carregar a página inicial
        Tratativa separada do load_new_page, devido ao incremento da página
        '''
        self.page = 1
        self.cur_offset = 0
        self.load_movements()
        self.get_count_pages_movements()

    def load_movements(self):
        result = self.app.dbproxy.return_all(self.limit, self.cur_offset)
        self.grid.clear_widgets()
        self.cur_movements = []
        for movement_data in result:
            movement = Movement(movement_data, size_hint_y=None, height=40)
            self.cur_movements.append(movement)
            self.grid.add_widget(movement)

    def load_buttons(self):
        self.paginas.clear_widgets()
        self.paginas.load_buttons(self.num_pages)


    def load_new_page(self, instance):
        self.page = int(instance.text)
        self.cur_offset = self.growth_offset * (self.page - 1)
        self.get_count_pages_movements()
        self.load_movements()

        '''
        Esta seção permite com que o scroll volta à posiçãao do início
        Para que esta operação ocorra, primeiro, é necessário zerar a velocidade do efeito demovimento 
        (dessa forma, quando o scroll_to ocorrer, ele não terá uma força contrária)
        Após zerar, o scroll_to é feito para o movimento na posição 0 (permitindo assim subir ao topo do scroll)
        '''
        self.scroll.effect_y.velocity = 0
        self.scroll.scroll_to(self.cur_movements[0])


    def get_count_pages_movements(self):
        result = self.app.dbproxy.get_count('movimentacoes')
        self.num_pages = result // self.limit
        if result % self.limit > 0:
            self.num_pages += 1
        self.load_buttons()

    def adicionar_movimento(self, *args):
        self.app.switch_screen('Nova Movimentacao')
        



# Ideia - páginas para facilitar carregamento
#OBS: ideia não deve ser afetada por filtro