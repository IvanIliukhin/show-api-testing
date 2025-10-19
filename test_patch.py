import requests
from config import BASE_URL
from test_data import PATCH_TEST_CASES

def test_patch():
    print("=== PATCH TESTS ===")
    
    passed = 0
    failed = 0
    
    for test in PATCH_TEST_CASES:
        response = requests.patch(f"{BASE_URL}/posts/1", json=test["data"])
        
        if response.status_code == test["expected"]:
            print(f"✅ {test['name']}: {response.status_code}")
            passed += 1
        else:
            print(f"❌ {test['name']}: ожидал {test['expected']}, получил {response.status_code}")
            failed += 1
    
    print(f"PATCH результаты: {passed} passed, {failed} failed\n")
    return passed, failed