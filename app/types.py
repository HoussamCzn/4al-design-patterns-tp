from enum import Enum, auto


class InkType(Enum):
    BLACK = auto()
    COLOR = auto()


class DocumentType(Enum):
    IDENTITY_CARD = auto()
    PASSPORT = auto()
    VITALE_CARD = auto()


class PaperFormat(Enum):
    CARD = "card"
    BOOKLET = "booklet"
