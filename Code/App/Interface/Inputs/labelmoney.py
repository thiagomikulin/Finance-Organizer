from Code.App.Interface.Inputs.labelinput import LabelInput
import re

class LabelMoney(LabelInput):
    def __init__(self, field: str, can_edit=False, allow_null=False, **kwargs):
        super().__init__(field, can_edit, allow_null, **kwargs)
        self.campo.bind(text=self.validate)
        self.validate(self.campo, self.campo.text)

    def validate(self, instance, value):
        if getattr(self, '_updating', False):
            return

        self._updating = True
        
        if len(self.campo.text) < 3:
            self.campo.text = 'R$ '
        else:
            texto = self.campo.text[3:]
            if len(texto) == 3:
                print(self.campo.text[0:4] + ',' + self.campo.text[4:])
                # R$ 0
                self.campo.text = self.campo.text[0:4] + ',' + self.campo.text[4:]

        self._updating = False
