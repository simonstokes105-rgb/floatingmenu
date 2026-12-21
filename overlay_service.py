import time
import traceback
from jnius import autoclass, PythonJavaClass, java_method

LOG_PATH = "/sdcard/Download/floatingmenu_overlay.log"

def log_msg(msg):
    try:
        with open(LOG_PATH, "a") as f:
            f.write(msg + "\n")
    except Exception:
        pass

class _Runnable(PythonJavaClass):
    __javainterfaces__ = ["java/lang/Runnable"]
    __javacontext__ = "app"

    def __init__(self, fn):
        super().__init__()
        self._fn = fn

    @java_method("()V")
    def run(self):
        self._fn()

def start_overlay():
    try:
        PythonService = autoclass("org.kivy.android.PythonService")
        svc = PythonService.mService
        if svc is None:
            log_msg("PythonService.mService is None")
            return

        Build_VERSION = autoclass("android.os.Build$VERSION")
        Context = autoclass("android.content.Context")
        Settings = autoclass("android.provider.Settings")

        if Build_VERSION.SDK_INT >= 23 and not Settings.canDrawOverlays(svc):
            log_msg("canDrawOverlays is False; skipping addView")
            return

        if Build_VERSION.SDK_INT >= 26:
            NotificationChannel = autoclass("android.app.NotificationChannel")
            NotificationManager = autoclass("android.app.NotificationManager")
            NotificationCompatBuilder = autoclass("androidx.core.app.NotificationCompat$Builder")
            ch_id = "floatingmenu_overlay"
            nm = svc.getSystemService(Context.NOTIFICATION_SERVICE)
            ch = NotificationChannel(ch_id, "FloatingMenu Overlay", NotificationManager.IMPORTANCE_LOW)
            nm.createNotificationChannel(ch)
            notif = (
                NotificationCompatBuilder(svc, ch_id)
                .setContentTitle("FloatingMenu")
                .setContentText("Overlay active")
                .setSmallIcon(svc.getApplicationInfo().icon)
                .build()
            )
            svc.startForeground(1001, notif)

        wm = svc.getSystemService(Context.WINDOW_SERVICE)
        LP = autoclass("android.view.WindowManager$LayoutParams")
        LinearLayout = autoclass("android.widget.LinearLayout")
        Button = autoclass("android.widget.Button")
        JString = autoclass("java.lang.String")
        Handler = autoclass("android.os.Handler")
        Looper = autoclass("android.os.Looper")

        def add_view():
            try:
                box = LinearLayout(svc)
                box.setOrientation(1)
                for label in ("IMPOSTER", "SPEED x2"):
                    btn = Button(svc)
                    btn.setText(JString(label))
                    box.addView(btn)
                overlay_type = LP.TYPE_APPLICATION_OVERLAY if Build_VERSION.SDK_INT >= 26 else LP.TYPE_PHONE
                p = LP(-2, -2, overlay_type, LP.FLAG_NOT_FOCUSABLE, -3)
                p.gravity = 51
                p.x, p.y = 40, 200
                wm.addView(box, p)
                log_msg("Overlay view attached")
            except Exception:
                log_msg(traceback.format_exc())

        Handler(Looper.getMainLooper()).post(_Runnable(add_view))

        while True:
            time.sleep(5)
    except Exception:
        log_msg(traceback.format_exc())

if __name__ == "__main__":
    start_overlay()
