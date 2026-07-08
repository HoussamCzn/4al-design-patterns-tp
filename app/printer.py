from typing import Dict, Self

from app.types import InkType, PaperFormat


class Printer(object):
    def load_ink(self: Self, ink: InkType):
        print(f"Loading {ink.name.lower()} ink into the printer.")

    def verify(self: Self, format: PaperFormat):
        print(f"Verifying support for {format.value} format.")

    def print(self: Self, ink: InkType, format: PaperFormat, parameters: Dict):
        params = f", params={parameters}" if parameters else ""
        print(
            f"Printing [ink={ink.name.lower()}, format={format.value}{params}] on the printer."
        )
