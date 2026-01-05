# Быстрый старт - 5 минут

## Шаг 1: Установка (30 секунд)

```bash
# Установите зависимости
pip install PyYAML Faker requests

# Или используйте requirements.txt
pip install -r requirements.txt
```

## Шаг 2: Первый запуск (1 минута)

Запустите тесты для примера API (JSONPlaceholder):

```bash
python -m src.cli test -c configs/jsonplaceholder.yaml -s boundary
```

Вы увидите:
```
================================================================================
Universal API Testing Framework
================================================================================
API: JSONPlaceholder API
Base URL: https://jsonplaceholder.typicode.com
================================================================================

Generated 45 test cases

[1/45] Running: Valid POST request... PASSED
[2/45] Running: Minimum length title... PASSED
...
```

## Шаг 3: Просмотр результатов (30 секунд)

После завершения:
1. Откройте сгенерированный JSON файл: `test_report_YYYYMMDD_HHMMSS.json`
2. Посмотрите статистику в консоли

## Шаг 4: Тестируем свой API (3 минуты)

### 4.1 Скопируйте шаблон

```bash
cp configs/template.yaml configs/my_api.yaml
```

### 4.2 Минимальная конфигурация

Откройте `configs/my_api.yaml` и замените:

```yaml
name: "My API"
base_url: "https://api.example.com"  # ВАШ URL

authentication:
  type: none  # Или bearer, basic, api_key

endpoints:
  - name: "test_endpoint"
    path: "/api/resource"  # ВАШ путь
    methods:
      - type: GET
        expected_status: 200
```

### 4.3 Запустите

```bash
python -m src.cli test -c configs/my_api.yaml
```

## Готово!

Вы только что:
- Установили фреймворк
- Протестировали публичный API
- Создали конфигурацию для своего API
- Запустили первые тесты

## Что дальше?

### Добавьте POST метод

```yaml
- type: POST
  expected_status: 201
  required_fields:
    - name: "title"
      type: "string"
      min_length: 1
      max_length: 100
```

### Добавьте аутентификацию

```bash
# Установите токен
export API_TOKEN="your-token"

# В конфиге:
authentication:
  type: bearer
  token: "${API_TOKEN}"
```

### Запустите больше стратегий

```bash
# Все стратегии
python -m src.cli test -c configs/my_api.yaml

# Выборочно
python -m src.cli test -c configs/my_api.yaml -s boundary -s realistic
```

## Полезные команды

```bash
# Посмотреть список конфигураций
python -m src.cli list

# Посмотреть информацию о конфигурации
python -m src.cli info -c configs/my_api.yaml

# Помощь
python -m src.cli --help
```

## Нужна помощь?

- [Полная документация](README.md)
- [Инструкция по установке](INSTALL.md)
- [Примеры конфигураций](docs/examples/README.md)
- [Пример программного использования](example_usage.py)

## Частые вопросы

**Q: Как добавить больше полей?**
```yaml
required_fields:
  - name: "field1"
    type: "string"
  - name: "field2"
    type: "integer"
    min_value: 1
```

**Q: Как изменить expected_status?**
```yaml
- type: POST
  expected_status: 201  # Измените это значение
```

**Q: Как тестировать только один метод?**
Удалите остальные методы из конфигурации или создайте отдельный конфиг.

**Q: Где хранятся отчеты?**
В корневой папке проекта: `test_report_YYYYMMDD_HHMMSS.json`

## Следующие шаги

1. Прочитайте [README.md](README.md) для глубокого понимания
2. Изучите [примеры](docs/examples/README.md)
3. Настройте свой API полностью
4. Интегрируйте в CI/CD
