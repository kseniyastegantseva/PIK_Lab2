# Лабораторная работа № 2

Команды выполняются в терминале Ubuntu (WSL) из корневой папки проекта `PIK_Lab2`.

## Подготовка окружения

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r lab_python_oop/requirements.txt
```

## Запуск программы

```bash
.venv/bin/python main.py
```

## Запуск модульных тестов

```bash
.venv/bin/python -m unittest lab_python_oop.test_figures
```
