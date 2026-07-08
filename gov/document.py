from abc import ABC, abstractmethod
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
    def decouper(self: Self):
        print("Découpage au format 'Carte'.")

    def operation_specifique(self: Self):
        print("Plastification...")


class Passport(Document):
    def decouper(self: Self):
        print("Découpage au format 'Livret'.")

    def operation_specifique(self: Self):
        print("Reliure...")
