from kivy.uix.screenmanager import Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.popup import Popup

from Code.App.Interface.Inputs.labeldata import LabelData
from Code.App.Interface.Inputs.labeldrop import LabelDrop
from Code.App.Interface.Inputs.labelinput import LabelInput
from Code.App.Interface.Inputs.labelmoney import LabelMoney
from Code.App.Interface.navbar import NavBar


class SpecificMovementScreen(Screen):
    '''
    Tela destinada à apresentação das informações de uma movimentação
    A ideia é permitir a navegação rápida do usuário, facilitando assim seu registro
    '''
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.previous = 'Movimentacoes'

        self.navbar = NavBar('Nova Movimentação', b_return=True, func_retorno=self.app.switch_screen, size_hint=(1,0.2), pos_hint={'top':1})
        self.edit_area = BoxLayout(orientation='vertical', size_hint=(1,0.6), pos_hint={'top':0.8})

        self.campos = {
            'id':LabelInput(field='id', can_edit=False, allow_null=True,  size_hint=(0.2,1), pos_hint={'right':0.1}),

            'data':LabelData(field='data', allow_null=True,  size_hint=(0.3,1), pos_hint={'right':0.3}),

            'tipo':LabelDrop(field='tipo', table_items = self.app.dbproxy.return_complementary('tipos'), can_edit=True, allow_null=False,  size_hint=(0.3,1), pos_hint={'right':0.6, 'top':1}), 

            'categoria':LabelDrop(field='categoria', table_items = self.app.dbproxy.return_complementary('categorias'), can_edit=True, allow_null=False,  size_hint=(0.3,1), pos_hint={'right':0.6, 'top':1}), 

            'local':LabelInput(field='local', can_edit=True, allow_null=True,  size_hint=(0.2,1), pos_hint={'right':1}),

            'descricao':LabelInput(field='descricao', can_edit=True, allow_null=True,  size_hint=(0.2,1), pos_hint={'right':1}),

            'valor':LabelMoney(field='valor', can_edit=True, allow_null=False,  size_hint=(0.2,1), pos_hint={'right':1}),

            'status':LabelDrop(field='status', table_items = self.app.dbproxy.return_complementary('status'), can_edit=True, allow_null=False,  size_hint=(0.3,1), pos_hint={'right':0.6}), 

            'vencimento':LabelData(field='vencimento', allow_null=True,  size_hint=(0.2,1), pos_hint={'right':1}),

            'banco':LabelDrop(field='banco', table_items = self.app.dbproxy.return_complementary('bancos'), can_edit=True, allow_null=False,  size_hint=(0.3,1), pos_hint={'right':0.6}), 
        }

        linha1 = BoxLayout(orientation='horizontal', size_hint=(1,0.3), pos_hint={'top':1})
        linha1.add_widget(Widget(size_hint=(0.05,1), pos_hint={'right':1}))
        linha1.add_widget(self.campos['id'])
        linha1.add_widget(self.campos['data'])
        linha1.add_widget(self.campos['tipo'])
        linha1.add_widget(Widget(size_hint=(0.05,1), pos_hint={'right':0}))
        
        linha2 = BoxLayout(orientation='horizontal', size_hint=(1,0.3), pos_hint={'top':0.7})
        linha2.add_widget(Widget(size_hint=(0.05,1), pos_hint={'right':1}))
        linha2.add_widget(self.campos['categoria'])
        linha2.add_widget(self.campos['local'])
        linha2.add_widget(self.campos['descricao'])
        linha2.add_widget(Widget(size_hint=(0.05,1), pos_hint={'right':0}))
        
        linha3 = BoxLayout(orientation='horizontal', size_hint=(1,0.3), pos_hint={'top':0.4})
        linha3.add_widget(Widget(size_hint=(0.05,1), pos_hint={'right':1}))
        linha3.add_widget(self.campos['valor'])
        linha3.add_widget(self.campos['status'])
        linha3.add_widget(self.campos['vencimento'])
        linha3.add_widget(self.campos['banco'])
        linha3.add_widget(Widget(size_hint=(0.05,1), pos_hint={'right':0}))


        self.edit_area.add_widget(linha1)
        self.edit_area.add_widget(linha2)
        self.edit_area.add_widget(linha3)

        self.confirm_buttons = BoxLayout(orientation='horizontal', size_hint=(1,0.2), pos_hint={'top':0.2})
        self.confirm = Button(text='Confirm', size_hint=(0.3,0.3), pos_hint={'top':0.5, 'right':0.2})
        self.confirm.bind(on_release=self.confirm_send)
        self.cancel = Button(text='Cancel', size_hint=(0.3,0.3), pos_hint={'top':0.5, 'right':0.7})
        self.confirm_buttons.add_widget(Widget(size_hint=(0.1,1), pos_hint={'right':1}))
        self.confirm_buttons.add_widget(self.cancel)
        self.confirm_buttons.add_widget(Widget(size_hint=(0.1,1), pos_hint={'right':0.4}))
        self.confirm_buttons.add_widget(self.confirm)
        self.confirm_buttons.add_widget(Widget(size_hint=(0.1,1), pos_hint={'right':0.1}))
        
        self.add_widget(self.navbar)
        self.add_widget(self.edit_area)
        self.add_widget(self.confirm_buttons)

    def on_pre_enter(self):
        #Se detectar que a instância (botão) que entrou na tela tem atributo id, irá carregar esse atributo nos campos
        pass

    def confirm_send(self, *args):
        to_send = {}
        for campo, widget in self.campos.items():
            if not widget.retrieve_selected():
                self.raise_error(widget)
                break
            to_send[campo] = widget.retrieve_selected()

        self.app.dbproxy.insert(to_send)

    #def cancel(self):

    def raise_error(self, widget):
        print('deu erro')
        self.popup = Popup(title='Error',)
        self.popup.add_widget()