from test_get import test_get
from test_post import test_post
from test_put import test_put
from test_patch import test_patch
from test_delete import test_delete

def main():
    print("Starting full API tests...\n")
    
    total_passed = 0
    total_failed = 0
    
    # Запускаем все тесты
    results = []
    results.append(test_get())
    results.append(test_post()) 
    results.append(test_put())
    results.append(test_patch())
    results.append(test_delete())
    
    # Считаем общие результаты
    for passed, failed in results:
        total_passed += passed
        total_failed += failed
    
    print("=" * 50)
    print(f"FINAL RESULTS: {total_passed} passed, {total_failed} failed")
    print(f"Total tests: {total_passed + total_failed}")

if __name__ == "__main__":
    main()