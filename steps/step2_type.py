from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QPushButton, QGridLayout, QSizePolicy
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from widgets.card import Card

class Step2Type(QWidget):
    def __init__(self, project_types, on_next, on_back, on_select_type=None):
        super().__init__()
        self.project_types = project_types
        self.on_next = on_next
        self.on_back = on_back
        self.on_select_type = on_select_type
        self.cards = {}
        self.selected_type = None
        self.grid_layout = None
        self.initUI()

    def initUI(self):
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(20)
        self.main_layout.setContentsMargins(30, 30, 30, 30)

        # Título
        title_label = QLabel("Selecciona el tipo de proyecto")
        title_label.setFont(QFont("Arial", 14, QFont.Bold))
        title_label.setStyleSheet("color: white;")
        title_label.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(title_label)

        # Contenedor para cards
        self.cards_container = QWidget()
        self.grid_layout = QGridLayout()
        self.grid_layout.setSpacing(30)
        self.grid_layout.setContentsMargins(0,0,0,0)
        self.grid_layout.setAlignment(Qt.AlignCenter)
        self.cards_container.setLayout(self.grid_layout)
        self.main_layout.addWidget(self.cards_container)

        # Crear cards
        self.create_cards()

        # Botones
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(20)

        back_btn = QPushButton("Volver")
        back_btn.setFixedWidth(150)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(200, 200, 200, 180);
                color: black;
                border-radius: 8px;
                padding: 6px;
            }
            QPushButton:hover {
                background-color: rgba(220,220,220,220);
            }
        """)
        back_btn.clicked.connect(self.on_back)

        self.next_btn = QPushButton("Siguiente")
        self.next_btn.setFixedWidth(150)
        self.next_btn.setEnabled(False)
        self.next_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(0, 120, 255, 180);
                color: white;
                border-radius: 8px;
                padding: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(0, 150, 255, 220);
            }
            QPushButton:disabled {
                background-color: rgba(100,100,100,150);
            }
        """)
        self.next_btn.clicked.connect(lambda: self.on_next(self.selected_type))

        buttons_layout.addWidget(back_btn, alignment=Qt.AlignLeft)
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.next_btn, alignment=Qt.AlignRight)

        self.main_layout.addLayout(buttons_layout)
        self.setLayout(self.main_layout)

    def create_cards(self):
        # Limpiar grid actual
        for i in reversed(range(self.grid_layout.count())):
            widget = self.grid_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Crear cards y medir tamaño máximo
        max_width = 0
        max_height = 0
        temp_cards = []
        for name, info in self.project_types.items():
            card = Card(name, icon_path=info.get("icon"), on_select=self.select_card)
            self.cards[name] = card
            temp_cards.append(card)
            max_width = max(max_width, card.sizeHint().width())
            max_height = max(max_height, card.sizeHint().height())

        # Aplicar tamaño máximo
        for card in temp_cards:
            card.setFixedSize(max_width, max_height)

        # Reorganizar según ancho disponible
        available_width = self.cards_container.width() or 700  # fallback
        col = 0
        row = 0
        max_cols = max(1, available_width // (max_width + self.grid_layout.spacing()))
        for card in temp_cards:
            self.grid_layout.addWidget(card, row, col)
            col += 1
            if col >= max_cols:
                col = 0
                row += 1

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.create_cards()  # reorganiza cards al redimensionar

    def select_card(self, card):
        # Desmarcamos todas
        for c in self.cards.values():
            c.set_selected(False)
        # Marcamos la seleccionada
        card.set_selected(True)
        self.selected_type = card.title
        self.next_btn.setEnabled(True)

        if self.on_select_type:
            self.on_select_type(self.selected_type)
