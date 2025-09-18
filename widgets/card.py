from PyQt5.QtWidgets import QFrame, QVBoxLayout, QLabel
from PyQt5.QtGui import QPixmap, QFont, QCursor
from PyQt5.QtCore import Qt
import os

class Card(QFrame):
    def __init__(self, title, icon_path=None, on_select=None, parent=None):
        super().__init__(parent)
        self.title = title
        self.selected = False
        self.on_select = on_select
        self.hovered = False

        self.setCursor(QCursor(Qt.PointingHandCursor))

        # Colores
        self.default_color = "rgba(255, 255, 255, 20)"
        self.hover_color = "rgba(255, 255, 255, 40)"
        self.selected_color = "rgba(23, 23, 23, 180)"
        self.update_style()

        # Layout vertical centrado
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(10)
        self.setLayout(layout)

        # Icono
        self.icon_label = QLabel()
        self.icon_label.setAlignment(Qt.AlignCenter)
        self.icon_label.setAttribute(Qt.WA_StyledBackground, False)  # <--- importante
        if icon_path and os.path.exists(icon_path):
            pixmap = QPixmap(icon_path).scaled(80, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.icon_label.setPixmap(pixmap)
        else:
            self.icon_label.setText("📁")
            self.icon_label.setFont(QFont("Arial", 32))
        self.icon_label.setStyleSheet("background: transparent;")
        layout.addWidget(self.icon_label)
        
        # Título
        self.title_label = QLabel(title)
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setFont(QFont("Arial", 12, QFont.Bold))
        self.title_label.setAttribute(Qt.WA_StyledBackground, False)  # <--- importante
        self.title_label.setStyleSheet("color: white; background: transparent;")
        layout.addWidget(self.title_label)

        # Padding y tamaño fijo
        self.setContentsMargins(12, 12, 12, 12)
        self.setFixedWidth(150)
        self.setFixedHeight(180)

    def enterEvent(self, event):
        self.hovered = True
        self.update_style()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.hovered = False
        self.update_style()
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        if self.on_select:
            self.on_select(self)

    def set_selected(self, value):
        self.selected = value
        self.update_style()

    def update_style(self):
        """Actualiza el color de fondo según estado hover o seleccionado solo para la card"""
        color = self.selected_color if self.selected else (self.hover_color if self.hovered else self.default_color)
        # Aplicamos directamente al widget, no usamos selector QFrame{}
        self.setStyleSheet(f"background-color: {color}; border-radius: 12px;")
