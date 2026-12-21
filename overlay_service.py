from time import sleep
from jnius import autoclass, cast, PythonJavaClass, java_method

class Runnable(PythonJavaClass):
    __javainterfaces__ = ['java/lang/Runnable']
    def __init__(self, fn):
        super().__init__()
        self.fn = fn
    @java_method('()V')
    def run(self):
        self.fn()

def start_overlay():
    svc = autoclass('org.kivy.android.PythonService').mService
    ctx = autoclass('android.content.Context')
    wm = cast(autoclass('android.view.WindowManager'), svc.getSystemService(ctx.WINDOW_SERVICE))
    LP = autoclass('android.view.WindowManager$LayoutParams')
    def add_view():
        box = autoclass('android.widget.LinearLayout')(svc)
        box.setOrientation(1)
        for label in ('IMPOSTER', 'SPEED x2'):
            btn = autoclass('android.widget.Button')(svc)
            btn.setText(autoclass('java.lang.String')(label))
            box.addView(btn)
        p = LP(-2, -2, LP.TYPE_APPLICATION_OVERLAY, LP.FLAG_NOT_FOCUSABLE, -3)
        p.gravity = 51
        p.x, p.y = 40, 200
        wm.addView(box, p)
    autoclass('android.os.Handler')(autoclass('android.os.Looper').getMainLooper()).post(Runnable(add_view))
    while True:
        sleep(5)

if __name__ == '__main__':
    start_overlay()
