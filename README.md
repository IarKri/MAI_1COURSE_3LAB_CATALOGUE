## Catalogue

Каталог библотечных книг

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


## Установка и создание виртуального окружения

```bash
git https://github.com/IarKri/MAI_1COURSE_3LAB_CATALOGUE
cd lab_02_analyzer
python -m venv venv
venv/Scripts/activate
pip install -e
```