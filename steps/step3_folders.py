from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTreeWidget, QTreeWidgetItem, QPushButton,
    QHBoxLayout, QInputDialog, QSpacerItem, QSizePolicy
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class Step3Folders(QWidget):
    def __init__(self, folders, on_generate, on_back):
        super().__init__()
        self.folders = folders
        self.on_generate = on_generate
        self.on_back = on_back
        self.initUI()

    def initUI(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)

        # ----- Título centrado -----
        title_label = QLabel("Configura las carpetas y archivos del proyecto")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setStyleSheet("color: white;")
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)

        # ----- TreeWidget para carpetas y archivos -----
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setStyleSheet("""
            QTreeWidget {
                background-color: rgba(50, 50, 50, 200);
                color: white;
                border-radius: 12px;
                padding: 8px;
            }
            QTreeWidget::item:selected {
                background-color: rgba(0, 120, 255, 180);
            }
        """)
        self.tree.setColumnCount(1)
        self.tree.setFixedHeight(300)

        # Habilitar drag & drop
        self.tree.setDragDropMode(QTreeWidget.InternalMove)
        self.tree.setDragEnabled(True)
        self.tree.setAcceptDrops(True)
        self.tree.setDropIndicatorShown(True)

        # Cargar carpetas iniciales
        for folder in self.folders:
            item = QTreeWidgetItem([folder])
            item.setIcon(0, self.style().standardIcon(self.style().SP_DirIcon))
            item.setData(0, Qt.UserRole, "folder")
            self.tree.addTopLevelItem(item)

        main_layout.addWidget(self.tree)

        # ----- Botones agregar carpeta/archivo -----
        buttons_layout_top = QHBoxLayout()
        buttons_layout_top.setSpacing(20)

        add_folder_btn = QPushButton("Agregar carpeta")
        add_folder_btn.setFixedWidth(160)
        add_folder_btn.setStyleSheet(self._button_style())
        add_folder_btn.clicked.connect(self.add_folder)

        add_file_btn = QPushButton("Agregar archivo")
        add_file_btn.setFixedWidth(160)
        add_file_btn.setStyleSheet(self._button_style(primary=True))
        add_file_btn.clicked.connect(self.add_file)

        buttons_layout_top.addWidget(add_folder_btn)
        buttons_layout_top.addWidget(add_file_btn)

        main_layout.addLayout(buttons_layout_top)

        # ----- Spacer flexible -----
        main_layout.addSpacerItem(QSpacerItem(0, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # ----- Botones Generar y Volver -----
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(30)

        generate_btn = QPushButton("Generar proyecto")
        generate_btn.setFixedWidth(180)
        generate_btn.setStyleSheet(self._button_style(primary=True))
        generate_btn.clicked.connect(lambda: self.on_generate(self.get_tree_structure()))

        back_btn = QPushButton("Volver")
        back_btn.setFixedWidth(150)
        back_btn.setStyleSheet(self._button_style())
        back_btn.clicked.connect(self.on_back)

        buttons_layout.addWidget(back_btn, alignment=Qt.AlignLeft)
        buttons_layout.addStretch()
        buttons_layout.addWidget(generate_btn, alignment=Qt.AlignRight)

        main_layout.addLayout(buttons_layout)

        self.setLayout(main_layout)

    def add_folder(self):
        selected = self.tree.currentItem()
        folder_name, ok = QInputDialog.getText(self, "Agregar carpeta", "Nombre de la carpeta:")
        if ok and folder_name.strip():
            item = QTreeWidgetItem([folder_name.strip()])
            item.setIcon(0, self.style().standardIcon(self.style().SP_DirIcon))
            item.setData(0, Qt.UserRole, "folder")
            if selected:
                selected.addChild(item)
                selected.setExpanded(True)
            else:
                self.tree.addTopLevelItem(item)

    def add_file(self):
        selected = self.tree.currentItem()
        if not selected:
            # obligamos a que haya un folder seleccionado
            return
        file_name, ok = QInputDialog.getText(self, "Agregar archivo", "Nombre del archivo:")
        if ok and file_name.strip():
            item = QTreeWidgetItem([file_name.strip()])
            item.setIcon(0, self.style().standardIcon(self.style().SP_FileIcon))
            item.setData(0, Qt.UserRole, "file")
            selected.addChild(item)
            selected.setExpanded(True)

    def get_tree_structure(self):
        """Devuelve la estructura completa como lista anidada de dicts"""
        def recurse(item):
            children = []
            for i in range(item.childCount()):
                children.append(recurse(item.child(i)))
            node_type = item.data(0, Qt.UserRole) or "folder"
            return {"name": item.text(0), "type": node_type, "children": children}

        structure = []
        for i in range(self.tree.topLevelItemCount()):
            structure.append(recurse(self.tree.topLevelItem(i)))
        return structure

    def _button_style(self, primary=False):
        if primary:
            return """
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
            """
        else:
            return """
                QPushButton {
                    background-color: rgba(200, 200, 200, 180);
                    color: black;
                    border-radius: 8px;
                    padding: 6px;
                }
                QPushButton:hover {
                    background-color: rgba(220,220,220,220);
                }
            """
