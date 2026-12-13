import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

PASSWORD = "1234"
Window.fullscreen = 'auto'

class LockerScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 50
        self.spacing = 20
        self.add_widget(Label(text="[b]ТЕЛЕФОН ЗАБЛОКИРОВАН[/b]", font_size='30sp', markup=True))
        self.add_widget(Label(text="Введите пароль", font_size='18sp'))
        self.password_input = TextInput(password=True, multiline=False, font_size='24sp', size_hint=(1, 0.2))
        self.add_widget(self.password_input)
        self.btn = Button(text="Разблокировать", font_size='20sp', size_hint=(1, 0.2), background_color=(0, 1, 0, 1))
        self.btn.bind(on_press=self.check_password)
        self.add_widget(self.btn)
        self.status = Label(text="", font_size='16sp', color=(1, 0, 0, 1))
        self.add_widget(self.status)

    def check_password(self, instance):
        if self.password_input.text == PASSWORD:
            self.status.text = "Разблокировано!"
            self.status.color = (0, 1, 0, 1)
            App.get_running_app().stop()
        else:
            self.status.text = "Неверный пароль!"
            self.status.color = (1, 0, 0, 1)
            self.password_input.text = ""

class LockerApp(App):
    def build(self):
        return LockerScreen()

if __name__ == '__main__':
    LockerApp().run()0
