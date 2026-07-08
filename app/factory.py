from typing import Dict, Self

from app.document import Document
from app.adapter.cpam import VitaleCardAdapter
from app.adapter.gov import IdentityCardAdapter, PassportAdapter
from app.printer import Printer
from app.types import DocumentType


class DocumentFactory(object):
    _registry: Dict[DocumentType, type[Document]] = {
        DocumentType.VITALE_CARD: VitaleCardAdapter,
        DocumentType.IDENTITY_CARD: IdentityCardAdapter,
        DocumentType.PASSPORT: PassportAdapter,
    }

    @classmethod
    def create(cls: Self, type: DocumentType, *args, **kwargs) -> Document:
        try:
            return cls._registry[type](Printer(), *args, **kwargs)
        except KeyError:
            raise ValueError(f"Document type '{type}' is unknown.")
