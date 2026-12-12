
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.04, 0.04, 1)

class SaadiqCalculator(App):
    def build(self):
        self.history = []

        root = BoxLayout(
            orientation='vertical',
            padding=15,
            spacing=10
        )

        title = Label(
            text='👑 SAADIQ CALCULATOR',
            font_size=25,
            color=(0.83, 0.63, 0.09, 1),
            size_hint_y=0.2
        )
        root.add_widget(title)

        self.screen = TextInput(
            text='',
            font_size=35,
            readonly=True,
            halign='right',
            multiline=False,
            size_hint_y=0.2
        )
        root.add_widget(self.screen)

        keys = [
            ['C', '⌫', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', 'H']
        ]

        grid = GridLayout(cols=4, spacing=8)

        for row in keys:
            for key in row:
                btn = Button(
                    text=key,
                    font_size=25,
                    background_normal='',
                    background_color=(0.65, 0.45, 0.07, 1)
                    if key in ['=', '+', '-', '×', '÷']
                    else (0.15, 0.15, 0.15, 1)
                )
                btn.bind(on_press=self.press)
                grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def press(self, instance):
        key = instance.text

        if key == 'C':
            self.screen.text = ''
        elif key == '⌫':
            self.screen.text = self.screen.text[:-1]
        elif key == 'H':
            self.screen.text = '\n'.join(self.history)
        elif key == '=':
            try:
                expression = self.screen.text.replace('×', '*').replace('÷', '/')
                if not all(c in '0123456789+-*/.%() ' for c in expression):
                    raise ValueError()
                result = eval(expression, {"__builtins__": {}}, {})
                if not isinstance(result, (int, float)) or not __import__('math').isfinite(result):
                    raise ValueError()
                self.history.insert(0, str(expression) + ' = ' + str(result))
                self.history = self.history[:5]
                self.screen.text = str(result)
            except Exception:
                self.screen.text = 'Error'
        else:
            if self.screen.text in ['Error'] or ' = ' in self.screen.text:
                self.screen.text = ''
            self.screen.text += key

SaadiqCalculator().run()
