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
    def __init__(self: Self, number: int, name: str, birth_date: datetime):
        self.number = number
        self.name = name
        self.birth_date = birth_date

    def __str__(self: Self) -> str:
        return f"VitaleCard(number={self.number}, name={self.name}, birth_date={self.birth_date})"

    def __repr__(self: Self) -> str:
        return self.__str__()

    def cut_card(self: Self):
        print("Cutting card with format 'Carte Vitale'.")
