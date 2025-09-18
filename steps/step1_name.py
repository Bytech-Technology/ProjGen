from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class Step1Name(QWidget):
    def __init__(self, on_confirm):
        super().__init__()
        self.on_confirm = on_confirm  # callback cuando se confirma el nombre
        self.initUI()

    def initUI(self):

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("Nombre del proyecto")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet("color: white;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Input
        input_container = QHBoxLayout()
        input_container.setAlignment(Qt.AlignCenter)
        self.name_input = QLineEdit()
        self.name_input.setFixedWidth(300)
        self.name_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(0,0,0,180);
                border: none;
                border-radius: 10px;
                padding: 8px;
                color: white;
            }
            QLineEdit:focus {
                background-color: rgba(0,0,0,220);
                outline: none;
            }
        """)
        input_container.addWidget(self.name_input)
        layout.addLayout(input_container)

        # Botón
        btn = QPushButton("Confirmar")
        btn.setFixedWidth(150)
        btn.setStyleSheet("""
            QPushButton {
                margin-top: 20px;
                background-color: rgba(0, 120, 255, 180);
                color: white;
                border-radius: 8px;
                padding: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(0, 150, 255, 200);
            }
        """)
        btn.clicked.connect(self.confirm_name)

        btn_container = QHBoxLayout()
        btn_container.setAlignment(Qt.AlignCenter)
        btn_container.addWidget(btn)
        layout.addLayout(btn_container)

        self.setLayout(layout)

    def confirm_name(self):
        name = self.name_input.text().strip()
        if name:
            self.on_confirm(name)
        else:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Error", "Debes ingresar un nombre")
