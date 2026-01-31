
import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer, Qt
from ui.main_window import MainWindow
from ui.splash_screen import SplashScreen

def load_stylesheet():
    style_path = os.path.join(os.path.dirname(__file__), "assets", "styles.qss")
    if os.path.exists(style_path):
        with open(style_path, "r") as f:
            return f.read()
    return ""

def main():
    app = QApplication(sys.argv)
    
    # Load and apply QSS
    stylesheet = load_stylesheet()
    app.setStyleSheet(stylesheet)
    
    # Show Splash Screen
    splash = SplashScreen()
    splash.show()
    
    # Define function to launch main window
    def show_main_window():
        global window # Keep reference
        splash.close()
        window = MainWindow()
        window.show()

    # Timer to close splash and show main window after 3 seconds
    QTimer.singleShot(3000, show_main_window)
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
