class CatalogueErrors(Exception):
    pass

class IncorrectEntityError(CatalogueErrors):
    pass

class DuplicatedIdError(CatalogueErrors):
    pass

class NotFoundObjectError(CatalogueErrors):
    pass

class FormatError(CatalogueErrors):
    pass

class DamagedFileError(CatalogueErrors):
    pass

class CLIConfigError(CatalogueErrors):
    pass

class JSONFileError(CatalogueErrors):
    pass

class UnsupportedFileFormatError(CatalogueErrors):
    pass