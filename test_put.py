import requests
from config import BASE_URL
from test_data import PUT_TEST_CASES

def test_put():
    print("=== PUT TESTS ===")
    
    passed = 0
    failed = 0
    
    for test in PUT_TEST_CASES:
        response = requests.put(f"{BASE_URL}/posts/1", json=test["data"])
        
        if response.status_code == test["expected"]:
            print(f"✅ {test['name']}: {response.status_code}")
            passed += 1
        else:
            print(f"❌ {test['name']}: ожидал {test['expected']}, получил {response.status_code}")
            failed += 1
    
    print(f"PUT результаты: {passed} passed, {failed} failed\n")
    return passed, failed