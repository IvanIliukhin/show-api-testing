import requests
from config import BASE_URL

def test_error_cases():
    """Тестирование ошибочных сценариев"""
    print("🔍 ТЕСТИРОВАНИЕ ОШИБОЧНЫХ СЦЕНАРИЕВ")
    print("=" * 50)
    
    results = {"passed": 0, "failed": 0}
    
    # Несуществующий ресурс
    print("1. ❌ Несуществующий пост GET /posts/9999")
    try:
        response = requests.get(f"{BASE_URL}/posts/9999")
        assert response.status_code == 404
        print("✅ Успех! 404 обработан корректно")
        results["passed"] += 1
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        results["failed"] += 1
    
    # Неверный URL
    print("2. ❌ Неверный URL GET /wrong-endpoint")
    try:
        response = requests.get(f"{BASE_URL}/wrong-endpoint")
        assert response.status_code == 404
        print("✅ Успех! Неверный URL обработан")
        results["passed"] += 1
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        results["failed"] += 1
    
    print("-" * 50)
    return results