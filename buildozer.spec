
[app]

android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True

title = QR Scanner
package.name = qrscanner
package.domain = com.myapp

source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.exclude_dirs = venv,.git,__pycache__

version = 1.0.0

requirements = python3,kivy,camera4kivy,gestures4kivy,pyzbar,libzbar,pillow

orientation = portrait
fullscreen = 0

android.permissions = CAMERA

android.api = 33
android.minapi = 23
android.archs = arm64-v8a

p4a.hook = camerax_provider/gradle_options.py

[buildozer]

log_level = 2
warn_on_root = 1
