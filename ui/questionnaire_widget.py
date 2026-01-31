
import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QSpacerItem, 
    QSizePolicy, QFrame, QHBoxLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap, QKeyEvent
from triage_logic import TriageLogic

class QuestionnaireWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.logic = TriageLogic()
        self.current_node_id = 'root'
        self.base_image_path = os.path.join("assets", "images")
        self.init_ui()

    def init_ui(self):
        self.setObjectName("QuestionnaireWidget")
        
        # Main Layout
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(40, 40, 40, 40)
        self.main_layout.setSpacing(10) # Reduced spacing for tighter grouping
        self.setLayout(self.main_layout)

        # Title / Welcome
        self.title_label = QLabel("Triagem Médica")
        self.title_label.setObjectName("WelcomeLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(self.title_label)
        
        # Image Label
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setFixedSize(400, 300) 
        self.image_label.setScaledContents(True)

        image_container = QWidget()
        image_layout = QHBoxLayout(image_container)
        image_layout.addWidget(self.image_label)
        image_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(image_container)

        # Question Label (PT)
        self.question_label = QLabel("")
        self.question_label.setObjectName("QuestionLabel")
        self.question_label.setWordWrap(True)
        self.question_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(self.question_label)

        # Question Label (EN) - Translation
        self.question_label_en = QLabel("")
        self.question_label_en.setObjectName("QuestionLabelEn")
        self.question_label_en.setWordWrap(True)
        self.question_label_en.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # Apply style inline or via QSS, but for simplicity here:
        self.question_label_en.setStyleSheet("font-size: 16px; color: #7f8c8d; font-style: italic;")
        self.main_layout.addWidget(self.question_label_en)

        # Spacer
        self.main_layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))

        # Buttons Container
        self.buttons_container = QWidget()
        self.buttons_layout = QVBoxLayout()
        self.buttons_container.setLayout(self.buttons_layout)
        self.main_layout.addWidget(self.buttons_container)

        # Spacer
        self.main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        # Restart Button
        self.restart_btn = QPushButton("Reiniciar Triagem")
        self.restart_btn.clicked.connect(self.restart_triage)
        self.restart_btn.hide()
        self.main_layout.addWidget(self.restart_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        # Enable focus for key events
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        # Start logic
        self.load_node(self.current_node_id)

    def load_node(self, node_id):
        self.current_node_id = node_id
        node_data = self.logic.get_node(node_id)
        
        # Clear
        self.clear_buttons()
        self.question_label_en.clear()
        
        # Update Image
        image_filename = node_data.get('image')
        if image_filename:
            image_path = os.path.join(self.base_image_path, image_filename)
            if os.path.exists(image_path):
                pixmap = QPixmap(image_path)
                self.image_label.setPixmap(pixmap.scaled(self.image_label.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
                self.image_label.show()
            else:
                self.image_label.hide()
        else:
            self.image_label.hide()

        if 'question' in node_data:
            # Question Node
            self.question_label.setText(node_data['question'])
            self.question_label.show()
            
            if 'question_en' in node_data:
                self.question_label_en.setText(node_data['question_en'])
                self.question_label_en.show()
            
            for option_text, option_data in node_data['options'].items():
                next_node_id, emoji = option_data
                btn_text = f"{emoji}  {option_text}"
                btn = QPushButton(btn_text)
                btn.clicked.connect(lambda checked, nid=next_node_id: self.load_node(nid))
                self.buttons_layout.addWidget(btn)
        
        elif 'result' in node_data:
            # Result Node
            self.show_result(node_data)
        
        # Ensure widget has focus to catch key events
        self.setFocus()

    def show_result(self, result_data):
        self.question_label.setText(f"{result_data['result']}\n\n{result_data['desc']}")
        self.question_label_en.hide()
        
        priority = result_data.get('priority', 'green')
        self.question_label.setProperty("priority", priority)
        self.question_label.style().unpolish(self.question_label)
        self.question_label.style().polish(self.question_label)

        self.restart_btn.show()

    def clear_buttons(self):
        while self.buttons_layout.count():
            item = self.buttons_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def restart_triage(self):
        self.restart_btn.hide()
        self.question_label.setProperty("priority", "")
        self.question_label.style().unpolish(self.question_label)
        self.question_label.style().polish(self.question_label)
        
        self.load_node('root')

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key.Key_Space:
            # Simulate clicking the first button
            if self.buttons_layout.count() > 0:
                first_item = self.buttons_layout.itemAt(0)
                if first_item:
                    widget = first_item.widget()
                    if isinstance(widget, QPushButton):
                        widget.animateClick()
        else:
            super().keyPressEvent(event)
