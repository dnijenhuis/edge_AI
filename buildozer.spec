[app]

# ==============================================================
# 1. APPLICATION INFORMATION
# ==============================================================

# Application name displayed on the Android device.
title = Edge AI Trial

# Unique application identifier.
package.name = edgeaitrial
package.domain = org.edgeai

# Application version.
version = 0.1


# ==============================================================
# 2. SOURCE FILES
# ==============================================================

# Directory containing main.py and the application resources.
source.dir = .

# File extensions to include in the Android APK.
source.include_exts = py,png,jpg,jpeg,kv,atlas

# Directories that should not be included in the application.
source.exclude_dirs = .git,.github,.venv,bin,.buildozer


# ==============================================================
# 3. PYTHON LIBRARIES
# ==============================================================

# Required Python interpreter and external libraries.
requirements = python3,kivy


# ==============================================================
# 4. APPLICATION DISPLAY SETTINGS
# ==============================================================

# Display the application in portrait mode.
orientation = portrait

# Retain the Android system status bar.
fullscreen = 0


# ==============================================================
# 5. ANDROID CONFIGURATION
# ==============================================================

# Target Android API 35 (Android 15).
android.api = 35

# Minimum supported Android API.
android.minapi = 24

# Target the 64-bit ARM processor architecture.
android.archs = arm64-v8a

# Use the Android SDK installed on the GitHub runner.
android.sdk_path = /usr/local/lib/android/sdk

# Prevent Buildozer from automatically updating SDK components.
android.skip_update = True

# Automatically accept Android SDK license agreements.
android.accept_sdk_license = True


[buildozer]

# ==============================================================
# 6. BUILDOZER CONFIGURATION
# ==============================================================

# Display detailed compilation logs for troubleshooting.
log_level = 2

# Display a warning when Buildozer is executed as root.
warn_on_root = 1
