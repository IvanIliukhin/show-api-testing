TEST_CASES = [
    # Позитивные сценарии
    {"name": "Валидные данные", 
    "data": {"title": "Test Post", "body": "Test content", "userId": 1}, 
    "expected": 201},

    {"name": "Минимальные данные", 
    "data": {"title": "A", "body": "B", "userId": 1}, 
    "expected": 201},

    {"name": "Большой userId", 
    "data": {"title": "Test", "body": "Test", "userId": 999999}, 
    "expected": 201},
    
    # Негативные сценарии  
    {"name": "Нет title", 
    "data": {"body": "Test content", "userId": 1}, 
    "expected": 400},

    {"name": "Нет body", 
    "data": {"title": "Test Title", "userId": 1}, 
    "expected": 400},

    {"name": "Нет userId", 
    "data": {"title": "Test Title", "body": "Test content"}, 
    "expected": 400},

    {"name": "userId как строка", 
    "data": {"title": "Test", "body": "Test", "userId": "one"}, 
    "expected": 400},

    {"name": "Отрицательный userId", 
    "data": {"title": "Test", "body": "Test", "userId": -1}, 
    "expected": 400},
    
    {"name": "Пустой title", 
    "data": {"title": "", "body": "Test content", "userId": 1}, 
    "expected": 400},
    
    {"name": "Пустой body", 
    "data": {"title": "Test Title", "body": "", "userId": 1}, 
    "expected": 400},
]