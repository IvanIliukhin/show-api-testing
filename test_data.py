# Тестовые данные для всех типов запросов

# POST тесты
POST_TEST_CASES = [
    # Позитивные сценарии
    {"name": "Валидные данные", "data": {"title": "Test Post", "body": "Test content", "userId": 1}, "expected": 201},
    {"name": "Минимальные данные", "data": {"title": "A", "body": "B", "userId": 1}, "expected": 201},
    {"name": "Большой userId", "data": {"title": "Test", "body": "Test", "userId": 999999}, "expected": 201},
    
    # Негативные сценарии  
    {"name": "Нет title", "data": {"body": "Test content", "userId": 1}, "expected": 400},
    {"name": "Нет body", "data": {"title": "Test Title", "userId": 1}, "expected": 400},
    {"name": "Нет userId", "data": {"title": "Test Title", "body": "Test content"}, "expected": 400},
    {"name": "userId как строка", "data": {"title": "Test", "body": "Test", "userId": "one"}, "expected": 400},
    {"name": "Отрицательный userId", "data": {"title": "Test", "body": "Test", "userId": -1}, "expected": 400},
    {"name": "Пустой title", "data": {"title": "", "body": "Test content", "userId": 1}, "expected": 400},
    {"name": "Пустой body", "data": {"title": "Test Title", "body": "", "userId": 1}, "expected": 400},
]

# PUT тесты
PUT_TEST_CASES = [
    {"name": "Полное обновление валидными данными", "data": {"id": 1, "title": "Updated Title", "body": "Updated content", "userId": 1}, "expected": 200},
    {"name": "Обновление без title", "data": {"id": 1, "body": "Updated content", "userId": 1}, "expected": 400},
    {"name": "Обновление с отрицательным ID", "data": {"id": -1, "title": "Test", "body": "Test", "userId": 1}, "expected": 400},
]

# PATCH тесты  
PATCH_TEST_CASES = [
    {"name": "Обновление только title", "data": {"title": "New Title Only"}, "expected": 200},
    {"name": "Обновление только body", "data": {"body": "New Body Only"}, "expected": 200},
    {"name": "Обновление несуществующего поля", "data": {"invalidField": "value"}, "expected": 200},
]

# GET тесты
GET_TEST_CASES = [
    {"name": "Все посты", "endpoint": "/posts", "expected": 200},
    {"name": "Конкретный пост", "endpoint": "/posts/1", "expected": 200},
    {"name": "Комментарии поста", "endpoint": "/posts/1/comments", "expected": 200},
    {"name": "Несуществующий пост", "endpoint": "/posts/9999", "expected": 404},
    {"name": "Фильтр по userId", "endpoint": "/posts?userId=1", "expected": 200},
]

# DELETE тесты
DELETE_TEST_CASES = [
    {"name": "Существующий пост", "endpoint": "/posts/1", "expected": 200},
    {"name": "Несуществующий пост", "endpoint": "/posts/9999", "expected": 404},
]