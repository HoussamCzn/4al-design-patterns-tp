# Printing of Official Documents

- [Printing of Official Documents](#printing-of-official-documents)
  - [Context](#context)
  - [Run](#run)
    - [Using UVicorn](#using-uvicorn)
    - [Using Python](#using-python)
  - [Design patterns](#design-patterns)
    - [Template Method](#template-method)
    - [Adapter](#adapter)
    - [Factory](#factory)
  
## Context

Printing system for the production of administrative documents (ID card, Passport, Health Insurance (Vitale) Card).

## Run

### Using UVicorn

```bash
uv venv
source .venv/bin/activate
uv run main.py
```

### Using Python

```bash
python -m venv .venv
source .venv/bin/activate
python main.py
```

## Design patterns

### Template Method

All 7 steps are identical for all documents, with some variations depending on the type of document.

I defined a `Document` class that implements the template method `render()`, which calls the 7 steps in order. Each step is implemented as a method in the `Document` class, and subclasses can override their specific steps if needed.

```python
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

    # and so on and so forth...
```

### Adapter

Both external systems are incompatible with each other and we (supposedly) cannot modify them.

I defined an adapter class for each external system that implements the `Document` interface and translates the calls to the external system's methods, the internals are encapsulated.

```python
class VitaleCardAdapter(Document):
    def __init__(self: Self, printer: Printer):
        super().__init__(printer)
        self.card = VitaleCard()

    @property
    def ink_type(self: Self) -> InkType:
        return InkType.BLACK

    @property
    def paper_format(self: Self) -> PaperFormat:
        return PaperFormat.CARD

    def retrieve_info(self: Self):
        self.card.fetch_patient_data()

    def cut(self: Self):
        self.card.cut_card()

    def finalize(self: Self):
        self.card.finalize_card()
```

### Factory

The main code must not know which external system is used, it must be able to create documents without knowing the implementation details. The different documents are handled via the base `Document` class and can be created by specifying the type of Document via `DocumentType` enum.

```python
document = DocumentFactory.create_document(DocumentType.PASSPORT)
document.render()
```
