# ==============================================================
# PROJECT EDGE AI - PRELIMINARY SANDBOXING
# ==============================================================
# Objective:
# Develop a simple Python application that can later be packaged
# into an Android application (APK).
#
# Functionality:
# - Display one button: 'Young'.
# - Display a picture when the button is pressed.
# - Run completely offline.
# ==============================================================


# ==============================================================
# 1. IMPORT LIBRARIES
# ==============================================================

# Starts the Kivy application and handles user interactions.
from kivy.base import runTouchApp

# Creates a layout in which elements can be positioned
# horizontally or vertically.
from kivy.uix.boxlayout import BoxLayout

# Creates interactive buttons.
from kivy.uix.button import Button

# Displays images within the application.
from kivy.uix.image import Image

# Used to determine the location of files independently
# of the operating system (Windows, Linux or Android).
from pathlib import Path


# ==============================================================
# 2. DEFINE PARAMETERS AND FILE PATHS
# ==============================================================

# Determine the directory in which this Python script is stored.
# This prevents the need for hard-coded Windows file paths.
project_directory = Path(__file__).resolve().parent

# Determine the file path of the picture.
young_picture = project_directory / "young.jpg"


# ==============================================================
# 3. DEFINE FUNCTIONS
# ==============================================================

def show_young_picture(button):
    """
    Display the picture of the younger person.

    This function is executed when the user presses the
    'Young' button.

    The button parameter is automatically passed by Kivy
    when the button is pressed.
    """

    # Change the source of the image element.
    image_display.source = str(young_picture)


# ==============================================================
# 4. CREATE THE MAIN APPLICATION LAYOUT
# ==============================================================

# Create the main layout of the application.
# A vertical orientation means that elements are placed
# underneath each other.
main_layout = BoxLayout(
    orientation="vertical",
    padding=10,
    spacing=10
)


# ==============================================================
# 5. CREATE THE BUTTON
# ==============================================================

# Create the button for displaying the younger picture.
# The button occupies 15% of the available vertical space
# and the full horizontal width of the application.
young_button = Button(
    text="Young",
    font_size="24sp",
    size_hint=(1, 0.15)
)

# Bind the button to its corresponding function.
# When the button is pressed, Kivy executes the function.
young_button.bind(on_press=show_young_picture)


# ==============================================================
# 6. CREATE THE IMAGE DISPLAY
# ==============================================================

# Create an image element without an initial picture.
# The element occupies 85% of the available vertical space.
#
# The 'contain' setting ensures that the entire picture
# remains visible while maintaining its original aspect ratio.
image_display = Image(
    source="",
    size_hint=(1, 0.85),
    fit_mode="contain"
)


# ==============================================================
# 7. COMBINE THE APPLICATION COMPONENTS
# ==============================================================

# Add the button to the top of the application.
main_layout.add_widget(young_button)

# Add the image display underneath the button.
main_layout.add_widget(image_display)


# ==============================================================
# 8. START THE APPLICATION
# ==============================================================

# Only start the application when this file is executed
# directly, rather than imported by another Python script.
if __name__ == "__main__":

    # Start the Kivy application loop.
    # This keeps the application running and allows it
    # to respond to user interactions.
    runTouchApp(main_layout)