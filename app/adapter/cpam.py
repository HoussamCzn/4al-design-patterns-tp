from typing import Self

from app.document import Document
from app.printer import Printer
from app.types import InkType, PaperFormat
from cpam.document import VitaleCard


class VitaleCardAdapter(Document):
    def __init__(self: Self, printer: Printer):
        super().__init__(printer)
        self.card = VitaleCard()

    @property
    def ink_type(self: Self) -> InkType:
        return InkType.BLACK

    @property
    def paper_format(self: Self) -> PaperFormat:
        return PaperFormat.CARD

    def retrieve_info(self: Self):
        self.card.fetch_patient_data()

    def cut(self: Self):
        self.card.cut_card()

    def finalize(self: Self):
        self.card.finalize_card()
