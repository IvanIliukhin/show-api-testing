"""
Пример использования Universal API Testing Framework
"""
from src.config import APIConfigLoader
from src.runners import UniversalAPITestRunner
from src.reporting import JSONReporter


def main():
    """Пример запуска тестов программно"""

    # Загрузка конфигурации
    print("Загрузка конфигурации...")
    loader = APIConfigLoader()
    config = loader.load('configs/jsonplaceholder.yaml')

    print(f"API: {config.name}")
    print(f"Base URL: {config.base_url}")
    print(f"Endpoints: {len(config.endpoints)}\n")

    # Создание runner
    print("Создание test runner...")
    runner = UniversalAPITestRunner(config)

    # Запуск тестов (выберите нужные стратегии)
    print("\nЗапуск тестов...")
    strategies = ['boundary', 'realistic']  # Можете добавить: 'fuzzing', 'malformed', 'business'

    results = runner.run_all_tests(strategies=strategies)

    # Генерация отчета
    print("\nГенерация отчета...")
    reporter = JSONReporter()
    report_file = reporter.generate(
        results=runner.get_results(),
        api_name=config.name,
        output_file='example_test_report.json'
    )

    print(f"\nОтчет сохранен в: {report_file}")

    # Вывод статистики
    print("\n" + "="*80)
    print("СТАТИСТИКА ПО СТРАТЕГИЯМ:")
    print("="*80)

    for strategy, stats in results['strategies'].items():
        if stats['total_tests'] > 0:
            print(f"\n{strategy.capitalize()}:")
            print(f"  Всего тестов: {stats['total_tests']}")
            print(f"  Успешно: {stats['passed']}")
            print(f"  Провалено: {stats['failed']}")
            print(f"  Ошибки: {stats['errors']}")
            print(f"  Найдено дефектов: {stats['defects_found']}")
            print(f"  Время выполнения: {stats['execution_time']:.2f}s")


if __name__ == '__main__':
    main()
