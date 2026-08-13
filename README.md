# useless-cli

Мини-CLI с командами, которые приятно печатать и бессмысленно использовать.

## Команды

- `hello [имя]` — поздороваться
- `dice --count N --sides M` — бросить кубики
- `box <текст>` — нарисовать ASCII-коробку
- `bye` — попрощаться

## Запуск

```bash
python -m useless.cli hello
python -m useless.cli hello Вася
python -m useless.cli dice --count 3 --sides 20
python -m useless.cli box "hello"
python -m useless.cli bye
```

## Структура

```
useless/
├── cli.py        # аргументы и диспетчер команд
├── dice.py       # кубики
└── messages.py   # приветствия и ASCII-коробки
tests/            # юнит-тесты
```

## Тесты

```bash
python -m unittest discover -s tests -t .
```
