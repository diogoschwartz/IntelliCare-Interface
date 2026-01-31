
import os
from PyQt6.QtWidgets import QSplashScreen, QLabel, QVBoxLayout, QWidget, QApplication
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap, QFont

class SplashScreen(QSplashScreen):
    def __init__(self):
        # Create a basic pixmap for the splash background (white)
        pixmap = QPixmap(600, 400)
        pixmap.fill(Qt.GlobalColor.white)
        super().__init__(pixmap)
        
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)

        # Layout for Splash
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Logo
        logo_label = QLabel()
        logo_path = os.path.join("assets", "images", "intellicare_logo_1769873674266.png")
        if os.path.exists(logo_path):
            logo_pixmap = QPixmap(logo_path)
            logo_label.setPixmap(logo_pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        else:
            logo_label.setText("IntelliCare")
            logo_label.setFont(QFont("Arial", 32, QFont.Weight.Bold))
        
        layout.addWidget(logo_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Text
        text_label = QLabel("Carregando Sistema de Triagem...")
        text_label.setStyleSheet("color: #3498db; font-size: 16px;")
        layout.addWidget(text_label, alignment=Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignCenter)

