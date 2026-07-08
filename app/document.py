from abc import ABC, abstractmethod
from typing import Dict, Self

from app.printer import Printer
from app.types import InkType, PaperFormat


class Document(ABC):
    def __init__(self: Self, printer: Printer):
        self.printer = printer

    @property
    @abstractmethod
    def ink_type(self: Self) -> InkType: ...

    @property
    @abstractmethod
    def paper_format(self: Self) -> PaperFormat: ...

    @abstractmethod
    def retrieve_info(self: Self): ...

    @abstractmethod
    def cut(self: Self): ...

    def render(self: Self):
        self.retrieve_info()
        self.prepare_ink()
        self.verify()
        self.print()
        self.cut()
        self.finalize()

    def prepare_ink(self: Self):
        self.printer.load_ink(self.ink_type)

    def verify(self: Self):
        self.printer.verify(self.paper_format)

    def print(self: Self, parameters: Dict = None):
        self.printer.print(self.ink_type, self.paper_format, parameters)

    def finalize(self: Self):
        pass
