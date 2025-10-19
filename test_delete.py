import requests
from config import BASE_URL
from test_data import DELETE_TEST_CASES

def test_delete():
    print("=== DELETE TESTS ===")
    
    passed = 0
    failed = 0
    
    for test in DELETE_TEST_CASES:
        response = requests.delete(f"{BASE_URL}{test['endpoint']}")
        
        if response.status_code == test["expected"]:
            print(f"✅ {test['name']}: {response.status_code}")
            passed += 1
        else:
            print(f"❌ {test['name']}: ожидал {test['expected']}, получил {response.status_code}")
            failed += 1
    
    print(f"DELETE результаты: {passed} passed, {failed} failed\n")
    return passed, failed