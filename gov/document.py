from abc import ABC, abstractmethod
from datetime import datetime
from typing import Self


class Document(ABC):
    def recuperer_informations(self: Self):
        print("Récupération des informations du patient...")

    def preparer_encres(self: Self):
        print("Préparation des encres...")

    def verifier_papier(self: Self):
        print("Vérification du papier...")

    def imprimer(self: Self):
        print("Impression...")

    @abstractmethod
    def decouper(self: Self):
        pass

    @abstractmethod
    def operation_specifique(self: Self):
        pass


class IdentityCard(Document):
    def __init__(self: Self, number: int, name: str, birth_date: datetime):
        self.number = number
        self.name = name
        self.birth_date = birth_date

    def __str__(self: Self) -> str:
        return f"IdentityCard(number={self.number}, name={self.name}, birth_date={self.birth_date})"

    def __repr__(self: Self) -> str:
        return self.__str__()

    def decouper(self: Self):
        print("Découpage au format 'Carte'.")

    def operation_specifique(self: Self):
        print("Plastification...")


class Passport(Document):
    def __init__(self: Self, number: int, name: str, birth_date: datetime):
        self.number = number
        self.name = name
        self.birth_date = birth_date

    def __str__(self: Self) -> str:
        return f"Passport(number={self.number}, name={self.name}, birth_date={self.birth_date})"

    def __repr__(self: Self) -> str:
        return self.__str__()

    def decouper(self: Self):
        print("Découpage au format 'Livret'.")

    def operation_specifique(self: Self):
        print("Reliure...")
