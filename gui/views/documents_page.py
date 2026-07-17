from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class DocumentsPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Documents Page (stub)"))
