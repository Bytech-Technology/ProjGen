import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QStackedWidget, QMessageBox, QFileDialog, QTreeWidgetItem
from steps.step1_name import Step1Name
from steps.step2_type import Step2Type
from steps.step3_folders import Step3Folders
from PyQt5.QtGui import QPalette, QColor, QBrush, QPixmap, QPainter
from PyQt5.QtCore import Qt

PROJECT_TYPES = {
    "Web App": {
        "structure": [
            {"name": "src", "type": "folder", "children": [
                {"name": "index.html", "type": "file", "children": []},
                {"name": "app.js", "type": "file", "children": []},
                {"name": "styles", "type": "folder", "children": [
                    {"name": "main.css", "type": "file", "children": []},
                    {"name": "theme.css", "type": "file", "children": []}
                ]},
                {"name": "components", "type": "folder", "children": [
                    {"name": "header.js", "type": "file", "children": []},
                    {"name": "footer.js", "type": "file", "children": []}
                ]}
            ]},
            {"name": "public", "type": "folder", "children": [
                {"name": "favicon.ico", "type": "file", "children": []},
                {"name": "images", "type": "folder", "children": [
                    {"name": "logo.png", "type": "file", "children": []},
                    {"name": "background.jpg", "type": "file", "children": []}
                ]}
            ]},
            {"name": "assets", "type": "folder", "children": [
                {"name": "fonts", "type": "folder", "children": []},
                {"name": "videos", "type": "folder", "children": []},
                {"name": "audio", "type": "folder", "children": []}
            ]},
            {"name": "package.json", "type": "file", "children": []},
            {"name": "README.md", "type": "file", "children": []}
        ],
        "icon": "world.png"
    },
    "Python CLI": {
        "structure": [
            {"name": "src", "type": "folder", "children": [
                {"name": "__main__.py", "type": "file", "children": []},
                {"name": "utils.py", "type": "file", "children": []},
                {"name": "core", "type": "folder", "children": [
                    {"name": "commands.py", "type": "file", "children": []},
                    {"name": "parser.py", "type": "file", "children": []}
                ]}
            ]},
            {"name": "tests", "type": "folder", "children": [
                {"name": "test_main.py", "type": "file", "children": []},
                {"name": "test_utils.py", "type": "file", "children": []}
            ]},
            {"name": "docs", "type": "folder", "children": [
                {"name": "usage.md", "type": "file", "children": []},
                {"name": "changelog.md", "type": "file", "children": []}
            ]},
            {"name": "requirements.txt", "type": "file", "children": []},
            {"name": "README.md", "type": "file", "children": []}
        ],
        "icon": "python.png"
    },
    "Node API": {
        "structure": [
            {"name": "src", "type": "folder", "children": [
                {"name": "app.js", "type": "file", "children": []},
                {"name": "server.js", "type": "file", "children": []}
            ]},
            {"name": "routes", "type": "folder", "children": [
                {"name": "index.js", "type": "file", "children": []},
                {"name": "users.js", "type": "file", "children": []}
            ]},
            {"name": "controllers", "type": "folder", "children": [
                {"name": "userController.js", "type": "file", "children": []},
                {"name": "authController.js", "type": "file", "children": []}
            ]},
            {"name": "models", "type": "folder", "children": [
                {"name": "user.js", "type": "file", "children": []},
                {"name": "post.js", "type": "file", "children": []}
            ]},
            {"name": "middlewares", "type": "folder", "children": [
                {"name": "auth.js", "type": "file", "children": []}
            ]},
            {"name": "config", "type": "folder", "children": [
                {"name": "db.js", "type": "file", "children": []},
                {"name": "env.js", "type": "file", "children": []}
            ]},
            {"name": "package.json", "type": "file", "children": []},
            {"name": "README.md", "type": "file", "children": []}
        ],
        "icon": "node.png"
    },
    "React App": {
        "structure": [
            {"name": "public", "type": "folder", "children": [
                {"name": "index.html", "type": "file", "children": []},
                {"name": "favicon.ico", "type": "file", "children": []}
            ]},
            {"name": "src", "type": "folder", "children": [
                {"name": "index.js", "type": "file", "children": []},
                {"name": "App.js", "type": "file", "children": []},
                {"name": "components", "type": "folder", "children": [
                    {"name": "Header.js", "type": "file", "children": []},
                    {"name": "Footer.js", "type": "file", "children": []}
                ]},
                {"name": "styles", "type": "folder", "children": [
                    {"name": "App.css", "type": "file", "children": []},
                    {"name": "theme.css", "type": "file", "children": []}
                ]}
            ]},
            {"name": "package.json", "type": "file", "children": []},
            {"name": ".gitignore", "type": "file", "children": []},
            {"name": "README.md", "type": "file", "children": []}
        ],
        "icon": "react.png"
    },
    "Java Spring Boot": {
        "structure": [
            {"name": "src", "type": "folder", "children": [
                {"name": "main", "type": "folder", "children": [
                    {"name": "java", "type": "folder", "children": [
                        {"name": "com", "type": "folder", "children": [
                            {"name": "example", "type": "folder", "children": [
                                {"name": "Application.java", "type": "file", "children": []}
                            ]}
                        ]}
                    ]},
                    {"name": "resources", "type": "folder", "children": [
                        {"name": "application.properties", "type": "file", "children": []}
                    ]}
                ]},
                {"name": "test", "type": "folder", "children": [
                    {"name": "ApplicationTests.java", "type": "file", "children": []}
                ]}
            ]},
            {"name": "pom.xml", "type": "file", "children": []},
            {"name": "README.md", "type": "file", "children": []}
        ],
        "icon": "java.png"
    },
    "Unity Game": {
        "structure": [
            {"name": "Assets", "type": "folder", "children": [
                {"name": "Scenes", "type": "folder", "children": [
                    {"name": "Main.unity", "type": "file", "children": []}
                ]},
                {"name": "Scripts", "type": "folder", "children": [
                    {"name": "Player.cs", "type": "file", "children": []},
                    {"name": "Enemy.cs", "type": "file", "children": []}
                ]},
                {"name": "Prefabs", "type": "folder", "children": []},
                {"name": "Materials", "type": "folder", "children": []},
                {"name": "Animations", "type": "folder", "children": []}
            ]},
            {"name": "ProjectSettings", "type": "folder", "children": []},
            {"name": "Packages", "type": "folder", "children": []},
            {"name": "README.md", "type": "file", "children": []}
        ],
        "icon": "unity.png"
    }
}


class WizardApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Project Generator Wizard")
        self.setGeometry(100, 100, 700, 500)
        self.project_name = ""
        self.project_type = ""
        self.folders = []

        # Cargar fondo original
        self.bg_pixmap = QPixmap("fondo.jpeg")

        self.layout = QVBoxLayout()
        self.stack = QStackedWidget()
        self.layout.addWidget(self.stack)
        self.setLayout(self.layout)

        self.init_steps()

    def init_steps(self):
        # Step1
        self.step1 = Step1Name(self.on_name_confirmed)
        self.stack.addWidget(self.step1)

        # Step2
        self.step2 = Step2Type(
            PROJECT_TYPES,
            on_next=self.goto_step3,
            on_back=lambda: self.stack.setCurrentIndex(0),
            on_select_type=self.set_project_type
        )
        self.stack.addWidget(self.step2)

        # Step3
        self.step3 = Step3Folders(
            folders=[],
            on_generate=self.generate_project,
            on_back=lambda: self.stack.setCurrentIndex(1)
        )
        self.stack.addWidget(self.step3)

    def on_name_confirmed(self, name):
        self.project_name = name
        self.stack.setCurrentIndex(1)

    def set_project_type(self, ptype):
        self.project_type = ptype
        self.step3.tree.clear()

        def add_items(parent, items):
            for i in items:
                node = QTreeWidgetItem([i["name"]])

                # Set type
                node_type = i.get("type", "folder")
                node.setData(0, Qt.UserRole, node_type)

                # Set icon
                if node_type == "folder":
                    node.setIcon(0, self.step3.style().standardIcon(self.step3.style().SP_DirIcon))
                else:
                    node.setIcon(0, self.step3.style().standardIcon(self.step3.style().SP_FileIcon))

                # Add to parent or top-level
                if parent:
                    parent.addChild(node)
                else:
                    self.step3.tree.addTopLevelItem(node)

                # Recursively add children
                if i.get("children"):
                    add_items(node, i["children"])
            
        add_items(None, PROJECT_TYPES[ptype]["structure"])

    def goto_step3(self, _):
        self.stack.setCurrentIndex(2)

    def generate_project(self, tree_structure):
        path = QFileDialog.getExistingDirectory(self, "Seleccionar carpeta base")
        if not path:
            return
        project_path = os.path.join(path, self.project_name)

        def create_node(parent_path, node):
            node_path = os.path.join(parent_path, node["name"])
            if node["type"] == "folder":
                os.makedirs(node_path, exist_ok=True)
                for child in node["children"]:
                    create_node(node_path, child)
            elif node["type"] == "file":
                with open(node_path, "w", encoding="utf-8") as f:
                    f.write("")  # archivo vacío

        try:
            for top_node in tree_structure:
                create_node(project_path, top_node)
            QMessageBox.information(self, "Éxito", f"Proyecto '{self.project_name}' generado correctamente!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo generar el proyecto:\n{e}")

    def resizeEvent(self, event):
        """
        Escala y oscurece el fondo siempre que la ventana cambie de tamaño
        """
        if not self.bg_pixmap.isNull():
            scaled = self.bg_pixmap.scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
            painter = QPainter(scaled)
            painter.fillRect(scaled.rect(), QColor(0, 0, 0, 150))  # oscurece con alpha 150
            painter.end()

            palette = self.palette()
            palette.setBrush(QPalette.Window, QBrush(scaled))
            self.setPalette(palette)
            self.setAutoFillBackground(True)

        super().resizeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WizardApp()
    window.show()
    sys.exit(app.exec_())
