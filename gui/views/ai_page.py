from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class AiPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("AI Page (stub)"))
