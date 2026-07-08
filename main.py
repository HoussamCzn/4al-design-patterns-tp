from app.factory import DocumentFactory, DocumentType


def main():
    for type in DocumentType:
        print(f"=== {type.name} ===")
        document = DocumentFactory.create(type)
        document.render()


if __name__ == "__main__":
    main()
