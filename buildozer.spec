[app]

# Target a stable Android API version
android.api = 35

# Use the Android SDK available on the GitHub runner
android.sdk_path = /usr/local/lib/android/sdk

# Prevent automatic updates to newer SDK components
android.skip_update = True

# Name displayed on the phone
title = Edge AI Trial

# Unique application identifier
package.name = edgeaitrial
package.domain = org.edgeai

# Directory containing the application files
source.dir = .

# File extensions included in the APK
source.include_exts = py,png,jpg,jpeg,kv,atlas

# Application version
version = 0.1

# Required Python libraries
requirements = python3,kivy

# Screen settings
orientation = portrait
fullscreen = 0

# Processor architecture of the phone
android.archs = arm64-v8a

# Automatically accept Android SDK licenses
android.accept_sdk_license = True


[buildozer]

# Compilation logging settings
log_level = 2
warn_on_root = 1
