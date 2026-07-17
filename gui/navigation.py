from dataclasses import dataclass
from enum import Enum


class PageId(str, Enum):
    DASHBOARD = "dashboard"
    DOCUMENTS = "documents"
    SEARCH = "search"
    AI = "ai"
    SECURITY = "security"
    REPORTS = "reports"
    SETTINGS = "settings"


@dataclass(frozen=True)
class NavItem:
    page_id: PageId
    title: str
