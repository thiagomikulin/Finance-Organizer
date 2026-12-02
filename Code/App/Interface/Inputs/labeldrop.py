from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown

class LabelDrop(BoxLayout):
    def __init__(self, field: str, table_items:dict ,can_edit=False, allow_null=False, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.title = Label(text=field, size_hint=(0.5,0.5), pos_hint={'top':1}, color=(1,1,1,1))
        self.allow_null = allow_null
        self.can_edit = can_edit
        self.table_items = table_items

        self.botao = Button(text='', size_hint=(1, None))

        self.campo = DropDown(size_hint=(1,0.5))

        for item, value in table_items.items():
            btn = Button(text=f'{item} - {value}', size_hint=(1, None), height=40)
            btn.bind(on_release=lambda btn: self.campo.select(btn.text))
            self.campo.add_widget(btn)
            self.campo.select(btn.text)

        self.botao.bind(on_release=self.campo.open)
        self.campo.bind(on_select=lambda instance, x: setattr(self.botao, 'text', x))


        self.add_widget(self.title)
        self.add_widget(self.botao)
        self.add_widget(self.campo)

    def retrieve_selected(self):
        if self.botao.text == '':
            return False
        selecao = self.botao.text.split(' - ')
        #Retorna apenas o número
        return selecao[0]

