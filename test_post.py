import requests
from config import BASE_URL
from test_data import POST_TEST_CASES

def test_post():
    print("=== POST TESTS ===")
    
    passed = 0
    failed = 0
    
    for test in POST_TEST_CASES:
        response = requests.post(f"{BASE_URL}/posts", json=test["data"])
        
        if response.status_code == test["expected"]:
            print(f"✅ {test['name']}: {response.status_code}")
            passed += 1
        else:
            print(f"❌ {test['name']}: ожидал {test['expected']}, получил {response.status_code}")
            failed += 1
    
    print(f"POST результаты: {passed} passed, {failed} failed\n")
    return passed, failed