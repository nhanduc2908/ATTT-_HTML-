from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QHBoxLayout,
    QListWidget,
    QListWidgetItem,
    QStackedWidget,
)

from gui.navigation import NavItem, PageId

from gui.views.documents_page import DocumentsPage
from gui.views.search_page import SearchPage
from gui.views.ai_page import AiPage
from gui.views.security_page import SecurityPage
from gui.views.reports_page import ReportsPage
from gui.views.settings_page import SettingsPage


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("SmartDocumentSystem - Enterprise Skeleton")
        self.setMinimumSize(1000, 700)

        self._page_stack = QStackedWidget()

        # Views
        self._views: dict[PageId, QWidget] = {
            PageId.DOCUMENTS: DocumentsPage(),
            PageId.SEARCH: SearchPage(),
            PageId.AI: AiPage(),
            PageId.SECURITY: SecurityPage(),
            PageId.REPORTS: ReportsPage(),
            PageId.SETTINGS: SettingsPage(),
        }

        # Index mapping for deterministic navigation
        self._stack_index_by_page: dict[PageId, int] = {}
        for idx, (pid, view) in enumerate(self._views.items()):
            self._page_stack.addWidget(view)
            self._stack_index_by_page[pid] = idx

        # Navigation list
        self._nav = QListWidget()
        self._nav.setFixedWidth(260)

        items = [
            NavItem(PageId.DOCUMENTS, "Documents"),
            NavItem(PageId.SEARCH, "Search"),
            NavItem(PageId.AI, "AI"),
            NavItem(PageId.SECURITY, "Security"),
            NavItem(PageId.REPORTS, "Reports"),
            NavItem(PageId.SETTINGS, "Settings"),
        ]

        # Add items + keep mapping to PageId
        self._nav_map: dict[QListWidgetItem, PageId] = {}
        for it in items:
            qi = QListWidgetItem(it.title)
            self._nav.addItem(qi)
            self._nav_map[qi] = it.page_id

        self._nav.currentItemChanged.connect(self._on_nav_changed)

        # Layout
        root = QWidget()
        layout = QHBoxLayout(root)
        layout.addWidget(self._nav)
        layout.addWidget(self._page_stack)
        self.setCentralWidget(root)

        # Default page
        self._nav.setCurrentRow(0)

    def _on_nav_changed(self, current, previous) -> None:
        if current is None:
            return
        page_id = self._nav_map.get(current)
        if page_id is None:
            return
        idx = self._stack_index_by_page.get(page_id)
        if idx is not None:
            self._page_stack.setCurrentIndex(idx)
