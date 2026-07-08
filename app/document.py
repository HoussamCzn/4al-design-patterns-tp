from abc import ABC, abstractmethod
from typing import Self


class Document(ABC):
    @abstractmethod
    def retrieve_info(self: Self):
        pass

    @abstractmethod
    def prepare_ink(self: Self):
        pass

    @abstractmethod
    def verify(self: Self):
        pass

    @abstractmethod
    def print(self: Self):
        pass

    @abstractmethod
    def cut(self: Self):
        pass

    @abstractmethod
    def finalize(self: Self):
        pass
