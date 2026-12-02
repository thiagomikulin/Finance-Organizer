
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class ButtonRow(BoxLayout):
    def __init__(self, funcao, **kwargs):
        super().__init__(orientation='horizontal',**kwargs)
        self.funcao = funcao

    def load_buttons(self, num_botoes):
        for x in range(1, num_botoes+1):
            botao = Button(text=str(x))
            botao.bind(on_press=self.funcao)
            self.add_widget(botao)
