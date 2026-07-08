from typing import Self

from app.document import Document
from gov.document import IdentityCard, Passport


class IdentityCardAdapter(Document):
    def __init__(self: Self, card: IdentityCard):
        self.card = card

    def retrieve_info(self: Self):
        self.card.recuperer_informations()

    def prepare_ink(self: Self):
        self.card.preparer_encres()

    def verify(self: Self):
        self.card.verifier_papier()

    def print(self: Self):
        self.card.imprimer()

    def cut(self: Self):
        self.card.decouper()

    def finalize(self: Self):
        self.card.operation_specifique()


class PassportAdapter(Document):
    def __init__(self: Self, passport: Passport):
        self.passport = passport

    def retrieve_info(self: Self):
        self.passport.recuperer_informations()

    def prepare_ink(self: Self):
        self.passport.preparer_encres()

    def verify(self: Self):
        self.passport.verifier_papier()

    def print(self: Self):
        self.passport.imprimer()

    def cut(self: Self):
        self.passport.decouper()

    def finalize(self: Self):
        self.passport.operation_specifique()
