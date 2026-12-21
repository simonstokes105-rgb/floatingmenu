from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.core.window import Window
import time

class ModMenu(FloatLayout):
    def __init__(self, **kwargs):
        super(ModMenu, self).__init__(**kwargs)
        
        # Create buttons
        btn_imp = Button(text="IMPOSTER", size_hint=(0.4, 0.1), pos_hint={'x': 0.1, 'y': 0.8})
        btn_imp.bind(on_press=self.toggle_imposter)
        
        btn_speed = Button(text="SPEED x2", size_hint=(0.4, 0.1), pos_hint={'x': 0.1, 'y': 0.6})
        btn_speed.bind(on_press=self.toggle_speed)
        
        self.add_widget(btn_imp)
        self.add_widget(btn_speed)

    def toggle_imposter(self, instance):
        print("Simulating: Always Imposter ON")
        # In a real APK, this would change the role memory address
        
    def toggle_speed(self, instance):
        print("Simulating: Speed x2 ON")

class FloatingModApp(App):
    def build(self):
        return ModMenu()

if __name__ == '__main__':
    FloatingModApp().run()
