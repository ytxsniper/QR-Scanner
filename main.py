
__version__ = "1.0.0"

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.utils import platform
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle

from camera4kivy import Preview
from PIL import Image
from pyzbar.pyzbar import decode, ZBarSymbol


class QRPreview(Preview):

    def __init__(self, result_label, **kwargs):
        super().__init__(**kwargs)
        self.result_label = result_label
        self.last_result = None
        self.scanning = True

    def analyze_pixels_callback(
        self, pixels, image_size, image_pos, scale, mirror
    ):
        if not self.scanning:
            return

        try:
            image = Image.frombytes(
                "RGBA",
                image_size,
                pixels
            )

            codes = decode(
                image,
                symbols=[ZBarSymbol.QRCODE]
            )

            if codes:
                result = codes[0].data.decode(
                    "utf-8",
                    errors="replace"
                )

                if result != self.last_result:
                    self.last_result = result
                    Clock.schedule_once(
                        lambda dt: self.show_result(result)
                    )

        except Exception as error:
            print("Scanner error:", error)

    def show_result(self, result):
        self.result_label.text = (
            "[b]QR CODE FOUND[/b]\n\n" + result
        )


class QRScannerApp(App):

    def build(self):

        self.title = "QR Scanner"

        root = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10)
        )

        title = Label(
            text="[b]QR SCANNER[/b]",
            markup=True,
            font_size="24sp",
            size_hint_y=None,
            height=dp(55)
        )

        self.result = Label(
            text="Starting camera...",
            font_size="17sp",
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(115)
        )

        self.result.bind(
            size=lambda obj, size:
            setattr(obj, "text_size", size)
        )

        self.preview = QRPreview(
            result_label=self.result,
            aspect_ratio="16:9",
            size_hint=(1, 1)
        )

        root.add_widget(title)
        root.add_widget(self.preview)
        root.add_widget(self.result)

        return root

    def on_start(self):
        Clock.schedule_once(
            self.request_camera,
            0.5
        )

    def request_camera(self, dt):

        if platform == "android":

            from android.permissions import (
                request_permissions,
                Permission
            )

            request_permissions(
                [Permission.CAMERA],
                self.permission_result
            )

        else:
            self.result.text = (
                "This sample is configured for Android.\n"
                "Camera access will be enabled in the APK."
            )

    def permission_result(self, permissions, grants):

        if all(grants):
            Clock.schedule_once(
                self.start_camera,
                0.5
            )
        else:
            self.result.text = (
                "Camera permission is required."
            )

    def start_camera(self, dt=None):

        try:
            self.preview.connect_camera(
                enable_analyze_pixels=True,
                enable_video=False
            )

            self.result.text = (
                "Point your camera at a QR code."
            )

        except Exception as error:
            self.result.text = (
                "Camera error:\n" + str(error)
            )

    def on_stop(self):

        if hasattr(self, "preview"):
            self.preview.disconnect_camera()


if __name__ == "__main__":
    QRScannerApp().run()
