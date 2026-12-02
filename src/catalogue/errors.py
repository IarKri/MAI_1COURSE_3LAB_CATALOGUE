class CatalogueErrors(Exception):
    pass

class IncorrectEntityError(CatalogueErrors):
    pass

class DuplicatedIdError(CatalogueErrors):
    pass

class NotFoundObjectError(CatalogueErrors):
    pass

class UnsupportedFileFormatError(CatalogueErrors):
    pass

class DamagedFileError(CatalogueErrors):
    pass

class CLIConfigError(CatalogueErrors):
    pass

class JSONFileError(CatalogueErrors):
    pass