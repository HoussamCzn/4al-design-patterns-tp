from typing import Self

from app.document import Document
from app.printer import Printer
from app.types import InkType, PaperFormat
from gov.document import IdentityCard, Passport


class IdentityCardAdapter(Document):
    def __init__(self: Self, printer: Printer):
        super().__init__(printer)
        self.card = IdentityCard()

    @property
    def ink_type(self: Self) -> InkType:
        return InkType.BLACK

    @property
    def paper_format(self: Self) -> PaperFormat:
        return PaperFormat.CARD

    def retrieve_info(self: Self):
        self.card.recuperer_informations()

    def cut(self: Self):
        self.card.decouper()

    def finalize(self: Self):
        self.card.operation_specifique()


class PassportAdapter(Document):
    def __init__(self: Self, printer: Printer):
        super().__init__(printer)
        self.passport = Passport()

    @property
    def ink_type(self: Self) -> InkType:
        return InkType.COLOR

    @property
    def paper_format(self: Self) -> PaperFormat:
        return PaperFormat.BOOKLET

    def retrieve_info(self: Self):
        self.passport.recuperer_informations()

    def cut(self: Self):
        self.passport.decouper()

    def finalize(self: Self):
        self.passport.operation_specifique()
