
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt

class GraphWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        
        # Keep it simple and white as requested
        self.setObjectName("GraphWidget")
        
        # Placeholder label
        self.label = QLabel("Gráfico em Tempo Real\n(Aguardando Dados)")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("GraphPlaceholderText")
        
        self.layout.addWidget(self.label)
