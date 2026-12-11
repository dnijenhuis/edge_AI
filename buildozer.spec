[app]

# ==============================================================
# 1. APPLICATION INFORMATION
# ==============================================================

title = Edge AI Trial
package.name = edgeaitrial
package.domain = org.edgeai
version = 0.1


# ==============================================================
# 2. SOURCE FILES
# ==============================================================

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .git,.github,.venv,bin,.buildozer


# ==============================================================
# 3. PYTHON LIBRARIES
# ==============================================================

requirements = python3,kivy


# ==============================================================
# 4. APPLICATION DISPLAY SETTINGS
# ==============================================================

orientation = portrait
fullscreen = 0


# ==============================================================
# 5. ANDROID CONFIGURATION
# ==============================================================

# Target Android API 36.
android.api = 36

# Minimum supported Android API.
android.minapi = 24

# Android Native Development Kit version.
android.ndk = 29

# Target the 64-bit ARM architecture.
android.archs = arm64-v8a

# Use the Android SDK installed on the GitHub runner.
android.sdk_path = /usr/local/lib/android/sdk

# Prevent automatic updates of SDK components.
android.skip_update = True

# Automatically accept SDK license agreements.
android.accept_sdk_license = True


# ==============================================================
# 6. PYTHON-FOR-ANDROID CONFIGURATION
# ==============================================================

# Use the development branch because the current master
# branch contains a known dependency compatibility bug.
# Reference: github.com/kivy/python-for-android/issues/3411

p4a.branch = develop


[buildozer]

# ==============================================================
# 7. BUILDOZER CONFIGURATION
# ==============================================================

log_level = 2
warn_on_root = 1
