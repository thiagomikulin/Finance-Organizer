from kivy.uix.screenmanager import Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button

from Code.App.Interface.graph import Graph

from Code.App.Interface.navbar import NavBar
import datetime


#Tela geral, responsável por mostrar estatísticas gerais 
class General(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.previous = 'Main'
        self.navbar = NavBar('Geral', b_return=True, func_retorno=self.app.switch_screen, size_hint=(1,0.15), pos_hint={'top':1})
        self.scroll = ScrollView(size_hint=(1,0.8), pos_hint={'top':0.85})
        self.grid = GridLayout(size_hint=(1,None), cols=2)
        self.scroll.add_widget(self.grid)

        
        self.add_widget(self.navbar)
        self.add_widget(self.scroll)

    def on_pre_enter(self):
        soma_por_mes = self.app.dbproxy.get_sum_values_month()
        datas = []
        valores_ent = []
        valores_sai = []
        for item in soma_por_mes:

            data = item[1].split('-')
            data = datetime.datetime.strptime(data[0], '%m')
            data = datetime.date.strftime(data, '%b')
            if str(item[0]) == '1':
                valores_ent.append(item[2])    
            elif str(item[0]) == '2':
                datas.append(data)
                valores_sai.append(item[2])

        #Adição de Views
        self.grid.add_widget(Graph(title='Entradas e Saídas do ano', x_label='Mês', y_label='Valor', x_list=datas, y_list_1=valores_ent, y_list_2 = valores_sai)) #x - data, y - valor


        for i in range(8):
            self.grid.add_widget(Button(text=str(i), size_hint=(1, None), height=200))