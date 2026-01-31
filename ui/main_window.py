
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout
from ui.questionnaire_widget import QuestionnaireWidget
from ui.graph_widget import GraphWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Triagem Médica")
        self.resize(1200, 800)
        
        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main Layout (Split Screen)
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        central_widget.setLayout(main_layout)
        
        # Left Panel (Questionnaire)
        self.left_panel = QuestionnaireWidget()
        main_layout.addWidget(self.left_panel, stretch=1)
        
        # Right Panel (Graph Placeholder)
        self.right_panel = GraphWidget()
        main_layout.addWidget(self.right_panel, stretch=1)

