# Руководство по миграции с версии 1.x на 2.0

## Что изменилось?

Версия 2.0 - это **полная переработка** проекта из специализированного инструмента для тестирования JSONPlaceholder в **универсальный фреймворк** для тестирования любого REST API.

## Основные изменения

### ❌ Что удалено (старые файлы v1.x)

Эти файлы больше не используются:
- `test_data_api_testing.py` - заменен на генераторы
- `test_data_boundary.py` - заменен на `src/generators/boundary.py`
- `test_data_fuzzing.py` - заменен на `src/generators/fuzzing.py`
- `test_data_realistic.py` - заменен на `src/generators/realistic.py`
- `test_data_broken.py` - заменен на `src/generators/malformed.py`
- `test_data_business.py` - заменен на `src/generators/business.py`
- `research_runner.py` - заменен на `src/runners/universal_runner.py`
- `metrics_collector.py` - заменен на `src/reporting/json_reporter.py`
- `config.py` - заменен на YAML конфигурации

**Важно:** Старые файлы можно удалить, они добавлены в `.gitignore`

### ✅ Что добавлено (новая архитектура v2.0)

#### 1. Модульная структура
```
src/
├── config/         # Система конфигурации API
├── generators/     # Генераторы тестовых данных
├── runners/        # Универсальный test runner
├── validators/     # Валидаторы ответов
├── auth/          # Обработчики аутентификации
├── reporting/     # Система отчетности
└── cli.py         # CLI интерфейс
```

#### 2. YAML конфигурации
Вместо Python кода:
```yaml
# configs/your_api.yaml
name: "My API"
base_url: "https://api.example.com"
authentication:
  type: bearer
  token: "${API_TOKEN}"
endpoints:
  - name: "users"
    path: "/users"
    methods:
      - type: POST
        expected_status: 201
        required_fields:
          - name: "email"
            type: "string"
```

#### 3. CLI интерфейс
```bash
# Старый способ (v1.x)
python research_runner.py

# Новый способ (v2.0)
python -m src.cli test -c configs/my_api.yaml
```

#### 4. Универсальные генераторы
Автоматическая генерация тестов на основе конфигурации вместо ручного написания тестовых данных.

## Как мигрировать?

### Сценарий 1: Вы тестировали только JSONPlaceholder

**Хорошие новости!** Конфигурация уже готова:

```bash
# Старый способ
python research_runner.py

# Новый способ
python -m src.cli test -c configs/jsonplaceholder.yaml
```

Результаты будут похожими, но с улучшенной отчетностью.

### Сценарий 2: Вы модифицировали код для своего API

1. **Создайте YAML конфигурацию**

Вместо изменения Python файлов, создайте `configs/my_api.yaml`:

```yaml
name: "My Custom API"
base_url: "https://your-api.com"
authentication:
  type: bearer
  token: "${API_TOKEN}"

endpoints:
  - name: "resource"
    path: "/api/resource"
    methods:
      - type: POST
        expected_status: 201
        required_fields:
          # Скопируйте поля из вашего старого test_data файла
          - name: "field1"
            type: "string"
            min_length: 1
          - name: "field2"
            type: "integer"
            min_value: 1
```

2. **Запустите тесты**

```bash
export API_TOKEN="your-token"
python -m src.cli test -c configs/my_api.yaml
```

### Сценарий 3: У вас были кастомные генераторы данных

Если вы написали свои генераторы:

1. Изучите `src/generators/base.py`
2. Создайте класс, наследующийся от `DataGenerator`
3. Реализуйте метод `generate_for_method()`
4. Зарегистрируйте в `src/runners/universal_runner.py`

Пример:
```python
# src/generators/custom.py
from .base import DataGenerator, TestCase

class CustomDataGenerator(DataGenerator):
    def generate_for_method(self, method_config, endpoint_path):
        # Ваша логика генерации
        return [TestCase(...)]
```

## Сравнение функциональности

| Функция | v1.x | v2.0 |
|---------|------|------|
| Тестирование JSONPlaceholder | ✅ | ✅ |
| Тестирование других API | ❌ | ✅ |
| Конфигурация через YAML | ❌ | ✅ |
| CLI интерфейс | ❌ | ✅ |
| Аутентификация | ❌ | ✅ Bearer, Basic, API Key |
| Автогенерация тестов | ❌ | ✅ |
| JSON отчеты | Частично | ✅ Полные |
| Переменные окружения | ❌ | ✅ |
| Модульная архитектура | ❌ | ✅ |
| Расширяемость | Низкая | Высокая |

## Примеры миграции

### Пример 1: Простой POST тест

**Старый код (v1.x):**
```python
# test_data_realistic.py
REALISTIC_POST_TESTS = [
    {
        "name": "Realistic blog post",
        "data": {
            "title": "My first blog post",
            "body": "Today I learned API testing...",
            "userId": 1
        },
        "expected": 201
    }
]
```

**Новая конфигурация (v2.0):**
```yaml
# configs/my_api.yaml
endpoints:
  - name: "posts"
    path: "/posts"
    methods:
      - type: POST
        expected_status: 201
        required_fields:
          - name: "title"
            type: "string"
          - name: "body"
            type: "string"
          - name: "userId"
            type: "integer"
```

Фреймворк автоматически сгенерирует реалистичные тесты!

### Пример 2: Граничные значения

**Старый код (v1.x):**
```python
# test_data_boundary.py
BOUNDARY_POST_TESTS = [
    {"name": "Min length title", "data": {"title": "A", ...}, "expected": 201},
    {"name": "Empty title", "data": {"title": "", ...}, "expected": 400},
]
```

**Новая конфигурация (v2.0):**
```yaml
required_fields:
  - name: "title"
    type: "string"
    min_length: 1      # Автоматически создаст тесты для min, min-1
    max_length: 255    # И для max, max+1
```

Фреймворк автоматически создаст все граничные тесты!

## FAQ по миграции

**Q: Нужно ли удалять старые файлы?**
A: Не обязательно, но рекомендуется. Они добавлены в `.gitignore`.

**Q: Можно ли использовать старый и новый код вместе?**
A: Технически да, но не рекомендуется. Лучше полностью мигрировать.

**Q: Потеряю ли я функциональность?**
A: Нет, все функции сохранены и улучшены.

**Q: Сколько времени займет миграция?**
A: Для простых случаев - 10-15 минут. Для сложных - до часа.

**Q: Что если у меня проблемы с миграцией?**
A: Изучите [QUICKSTART.md](QUICKSTART.md) и [примеры](docs/examples/README.md).

## Преимущества миграции

1. **Универсальность**: Один фреймворк для любого API
2. **Простота**: YAML вместо Python кода
3. **Безопасность**: Переменные окружения для секретов
4. **Автоматизация**: Генерация тестов из конфигурации
5. **Расширяемость**: Легко добавлять новые стратегии
6. **Поддержка**: Активное развитие и документация

## Поддержка старых версий

Версия 1.x больше не поддерживается. Рекомендуется миграция на 2.0.

## Нужна помощь?

- [Быстрый старт](QUICKSTART.md)
- [Полная документация](README.md)
- [Примеры конфигураций](docs/examples/README.md)
- [История изменений](CHANGELOG.md)
