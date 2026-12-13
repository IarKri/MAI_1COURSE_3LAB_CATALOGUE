## Catalogue

__Каталог библотечных книг__

## Описание

Проект разбивается на хранение информации двумя классами:

- **Book** - хранения информации о книге

    - **Пример**
    `Book`:
        `ID`: 17753873249 - идентификатор книги
        `Title`: Idiot - название книги
        `Year`: 1800 - год написания книги
        `Category`: Favourite books - категория книги
        `Author`: Dostoevskiy автор книги
        `Publisher`: Ast - издательство книги

- **Catalogue** - хранение информации о книге и о версии каталога

    - **Пример**
    `Catalogue`:
        {
            "format_version":1.0,
            "books":[
                {},
                {},
                ...

            ]

        }

## Основные команды
``` bash
    python -m catalogue add 
    python -m catalogue get
    python -m catalogue remove
    python -m catalogue find_by_category
    python -m catalogue find_by_name
    python -m catalogue length
    python -m catalogue list
    python -m catalogue contains
    python -m catalogue import books.json
    python -m catalogue --export books.json
    python -m catalogue --export storage/export.json import storage/import.json
    python -m catalogue read-only-view
```

**Важное уточнение!** - по умолчанию, если не указывать импортируемый и экспортируемый файлы, ими становятся файлы storage/export.json и storage/import.json

Если вы хотите импортировать/экспортировать собственный файл, его необходимо создать до запуска программы.

Для корректной работы программы файл должен содержать поле format_version, версия которого равняется 1.1

Также файл должен содержать поле books:[]

## Ошибки каталога

- `Incorrect entity` - Некорректная сущность
- `Duplicated ID` - Дубликат ID (Книга с таким идентификатором уже существует в каталоге)
- `Not found object` - Объект в каталоге не найден
- `Format error` - Ошибка (отсутствие) в формате версии каталога
- `CLI Config Error` - Неправильная команда 
- `Json file error` - JSON файл некорректен для взаимодействия
- `Unsupported file format` - Формат файла не поддерживается программой

## Структура проекта

``` bash
lab_03_catalogue\
    src\
        __init__.py
        __main__.py
        constants.py
        errors.py
        json_writer_reader.py
        models.py
    storage\
        export.json
        import.json
    tests\
        test_json.py
        test_models.py
    .gitignore
    pyproject.toml
    README.md
```

## Установка и создание виртуального окружения

```bash
git https://github.com/IarKri/MAI_1COURSE_3LAB_CATALOGUE
cd lab_03_catalogue
python -m venv venv
venv/Scripts/activate
pip install -e
```