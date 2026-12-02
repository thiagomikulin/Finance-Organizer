from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class LabelInput(BoxLayout):
    '''
    Esta classe conterá apenas 2 elementos: o label com o título, e o valor para este (que poderá ser editado (ou não))
    '''
    def __init__(self, field: str, can_edit=False, allow_null=False, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.title = Label(text=field, size_hint=(0.5,0.5), pos_hint={'top':1}, color=(1,1,1,1))
        self.allow_null = allow_null
        if can_edit == False:
            self.campo = Label(text='------')
        else:
            self.campo = TextInput(multiline=False, size_hint=(1,0.5), pos_hint={'top':0.5})
        self.selected = self.campo.text

        self.add_widget(self.title)
        self.add_widget(self.campo)

    def retrieve_selected(self):
        if self.campo.text == '':
            return False
        return self.campo.text
