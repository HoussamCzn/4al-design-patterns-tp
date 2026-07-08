from abc import ABC, abstractmethod
from datetime import datetime
from typing import Self


class Document(ABC):
    def fetch_patient_data(self: Self):
        print("Fetching patient data...")

    def initialize_ink(self: Self):
        print("Initializing ink...")

    def verify_support(self: Self):
        print("Verifying support...")

    def start_print(self: Self):
        print("Starting print...")

    @abstractmethod
    def cut_card(self: Self):
        pass

    def finalize_card(self: Self):
        pass


class VitaleCard(Document):
    def cut_card(self: Self):
        print("Cutting card with format 'Carte Vitale'.")
