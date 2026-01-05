# Примеры конфигураций для популярных API

## Как использовать эти примеры

1. Скопируйте нужный пример в папку `configs/`
2. Замените значения переменных окружения на свои
3. Запустите тесты

## ReqRes (публичный тестовый API)

```yaml
# configs/reqres.yaml
name: "ReqRes API"
base_url: "https://reqres.in/api"

authentication:
  type: none

endpoints:
  - name: "users"
    path: "/users"
    methods:
      - type: GET
        expected_status: 200

      - type: POST
        expected_status: 201
        required_fields:
          - name: "name"
            type: "string"
          - name: "job"
            type: "string"
```

Запуск:
```bash
python -m src.cli test -c configs/reqres.yaml
```

## GitHub API (с токеном)

```yaml
# configs/github.yaml
name: "GitHub API"
base_url: "https://api.github.com"

authentication:
  type: bearer
  token: "${GITHUB_TOKEN}"
  header_name: "Authorization"
  token_prefix: "Bearer"

headers:
  Accept: "application/vnd.github+json"
  X-GitHub-Api-Version: "2022-11-28"

endpoints:
  - name: "repos"
    path: "/user/repos"
    methods:
      - type: GET
        expected_status: 200

      - type: POST
        expected_status: 201
        required_fields:
          - name: "name"
            type: "string"
            min_length: 1
```

Запуск:
```bash
export GITHUB_TOKEN="your-token-here"
python -m src.cli test -c configs/github.yaml -s boundary
```

## API с Basic Auth

```yaml
# configs/basic_auth_api.yaml
name: "API with Basic Auth"
base_url: "https://api.example.com"

authentication:
  type: basic
  username: "${API_USERNAME}"
  password: "${API_PASSWORD}"

endpoints:
  - name: "resource"
    path: "/api/resource"
    methods:
      - type: GET
        expected_status: 200
```

Запуск:
```bash
export API_USERNAME="user"
export API_PASSWORD="pass"
python -m src.cli test -c configs/basic_auth_api.yaml
```

## API с API Key

```yaml
# configs/api_key_api.yaml
name: "API with API Key"
base_url: "https://api.weather.com"

authentication:
  type: api_key
  api_key: "${WEATHER_API_KEY}"
  header_name: "X-API-Key"

endpoints:
  - name: "weather"
    path: "/v1/weather"
    methods:
      - type: GET
        expected_status: 200
        query_params:
          - name: "city"
            type: "string"
            required: true
```

Запуск:
```bash
export WEATHER_API_KEY="your-api-key"
python -m src.cli test -c configs/api_key_api.yaml
```

## REST API с полным CRUD

```yaml
# configs/crud_api.yaml
name: "Full CRUD API"
base_url: "https://api.myapp.com"

authentication:
  type: bearer
  token: "${API_TOKEN}"

endpoints:
  - name: "items"
    path: "/api/v1/items"
    methods:
      # CREATE
      - type: POST
        expected_status: 201
        required_fields:
          - name: "title"
            type: "string"
            min_length: 1
            max_length: 100
          - name: "description"
            type: "string"

      # READ (list)
      - type: GET
        expected_status: 200

      # READ (single)
      - type: GET
        path: "/{id}"
        expected_status: 200

      # UPDATE
      - type: PUT
        path: "/{id}"
        expected_status: 200
        required_fields:
          - name: "title"
            type: "string"
          - name: "description"
            type: "string"

      # DELETE
      - type: DELETE
        path: "/{id}"
        expected_status: 204
```

## Советы по созданию конфигураций

### 1. Начните с простого
Сначала добавьте один эндпоинт с одним методом, протестируйте, затем расширяйте.

### 2. Используйте переменные окружения
Никогда не храните токены и пароли в конфигурационных файлах:
```yaml
token: "${API_TOKEN}"  # Хорошо
token: "sk-123456..."  # Плохо!
```

### 3. Укажите правильные границы
Проверьте документацию вашего API для min/max значений:
```yaml
- name: "age"
  type: "integer"
  min_value: 18    # Из документации API
  max_value: 120   # Из документации API
```

### 4. Тестируйте постепенно
Запускайте сначала одну стратегию:
```bash
# Сначала только boundary
python -m src.cli test -c config.yaml -s boundary

# Потом добавляйте другие
python -m src.cli test -c config.yaml -s boundary -s realistic
```

### 5. Проверяйте отчеты
После каждого запуска проверяйте JSON отчет:
```bash
cat test_report_*.json | python -m json.tool
```

## Частые проблемы

### API возвращает 401 Unauthorized
- Проверьте, что переменная окружения установлена
- Проверьте формат токена (Bearer, Basic, и т.д.)
- Проверьте, не истек ли токен

### API возвращает 429 Too Many Requests
- Уменьшите количество тестов
- Добавьте задержки между запросами (модифицируйте runner)
- Используйте меньше стратегий одновременно

### Тесты падают с Connection Error
- Проверьте base_url
- Проверьте доступность API (ping, curl)
- Проверьте firewall/proxy настройки

## Дополнительные ресурсы

- [Основная документация](../../README.md)
- [Инструкция по установке](../../INSTALL.md)
- [Шаблон конфигурации](../../configs/template.yaml)
