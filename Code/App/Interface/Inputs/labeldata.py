from Code.App.Interface.Inputs.labelinput import LabelInput
import re
from kivy.clock import Clock
from kivy.metrics import dp

from kivymd.uix.pickers import MDDockedDatePicker
from kivymd.uix.textfield import MDTextFieldHintText, MDTextField, MDTextFieldHelperText, MDTextFieldTrailingIcon
import datetime

class LabelData(MDTextField):
    def __init__(self, field: str, allow_null=False, **kwargs):
        super().__init__(**kwargs)
        self.allow_null = allow_null
        self.hint_text = field
        self.helper_text = "MM/DD/YYYY"
        self.helper_text_mode = 'persistent'
        self.icon_right = 'calendar'
        self.bind(focus=self.show_date_picker)

    def show_date_picker(self, field, focus):
        print('entrou')
        if focus:
            self.date_dialog = MDDockedDatePicker()
            
            # You have to control the position of the date picker dialog
            # yourself.
            self.date_dialog.pos = [
                field.center_x - self.date_dialog.width / 2,
                field.y - (self.date_dialog.height + dp(32)),
            ]
            self.date_dialog.bind(on_ok=self.select_day)
            self.date_dialog.open()

    def select_day(self, instance_date_picker):
        data = str(instance_date_picker.get_date()[0])
        data = datetime.datetime.strptime(data, '%Y-%m-%d')
        data = data.strftime('%d/%m/%Y')
        self.text = str(data)
        instance_date_picker.dismiss()



    def retrieve_selected(self):
        if self.campo.text != '':
            try:
                data = datetime.date.strptime(self.text, '%d/%m/%Y')
                data = data.strftime('%y-%m-%d')
            except:
                return False
            else:
                return data
        return False