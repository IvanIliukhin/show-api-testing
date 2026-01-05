# Инструкция по установке

## Установка зависимостей

### Windows

1. Откройте командную строку (cmd) или PowerShell в папке проекта

2. Активируйте виртуальное окружение (если оно у вас уже создано):
```cmd
venv\Scripts\activate
```

3. Установите зависимости:
```cmd
pip install -r requirements.txt
```

Или если у вас нет venv, установите глобально:
```cmd
pip install PyYAML Faker requests pytest
```

### Linux/Mac

1. Откройте терминал в папке проекта

2. Создайте виртуальное окружение (если еще не создано):
```bash
python3 -m venv venv
```

3. Активируйте его:
```bash
source venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Проверка установки

Проверьте, что все модули установлены:

```python
python -c "import yaml, faker, requests; print('Все зависимости установлены успешно!')"
```

## Быстрый тест

После установки зависимостей запустите пример:

```bash
# Используя CLI
python -m src.cli test -c configs/jsonplaceholder.yaml -s boundary

# Или используя example_usage.py
python example_usage.py
```

## Возможные проблемы

### Ошибка: "ModuleNotFoundError: No module named 'yaml'"
Решение: Установите PyYAML
```bash
pip install PyYAML
```

### Ошибка: "ModuleNotFoundError: No module named 'faker'"
Решение: Установите Faker
```bash
pip install Faker
```

### Ошибка: "Permission denied"
Решение: Используйте --user флаг
```bash
pip install --user -r requirements.txt
```

## Альтернативная установка (без venv)

Если не хотите использовать виртуальное окружение:

```bash
# Windows
pip install PyYAML Faker requests pytest

# Linux/Mac (может потребоваться sudo)
pip3 install PyYAML Faker requests pytest
```

## Готово!

После успешной установки вы можете:

1. Запустить тесты для JSONPlaceholder:
   ```bash
   python -m src.cli test -c configs/jsonplaceholder.yaml
   ```

2. Создать конфигурацию для своего API:
   ```bash
   cp configs/template.yaml configs/my_api.yaml
   # Отредактируйте my_api.yaml
   python -m src.cli test -c configs/my_api.yaml
   ```

3. Посмотреть информацию о конфигурации:
   ```bash
   python -m src.cli info -c configs/jsonplaceholder.yaml
   ```
