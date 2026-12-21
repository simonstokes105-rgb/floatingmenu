from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.utils import platform

class ModMenu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=24, spacing=16, **kwargs)
        b1 = Button(text="IMPOSTER", size_hint=(0.4, 0.1))
        b2 = Button(text="SPEED x2", size_hint=(0.4, 0.1))
        self.add_widget(b1)
        self.add_widget(b2)

class FloatingModApp(App):
    def build(self):
        if platform == 'android':
            from jnius import autoclass
            act = autoclass('org.kivy.android.PythonActivity').mActivity
            Settings = autoclass('android.provider.Settings')
            Intent = autoclass('android.content.Intent')
            Uri = autoclass('android.net.Uri')
            pkg = act.getPackageName()
            if not Settings.canDrawOverlays(act):
                act.startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:" + pkg)))
            else:
                autoclass(pkg + '.ServiceOverlayservice').start(act, '')
                act.moveTaskToBack(True)
        return ModMenu()

if __name__ == '__main__':
    FloatingModApp().run()
