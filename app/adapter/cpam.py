from typing import Self

from app.document import Document
from cpam.document import VitaleCard


class VitaleCardAdapter(Document):
    def __init__(self: Self, card: VitaleCard):
        self.card = card

    def retrieve_info(self: Self):
        self.card.fetch_patient_data()

    def prepare_ink(self: Self):
        self.card.initialize_ink()

    def verify(self: Self):
        self.card.verify_support()

    def print(self: Self):
        self.card.start_print()

    def cut(self: Self):
        self.card.cut_card()

    def finalize(self: Self):
        self.card.finalize_card()
