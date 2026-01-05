"""
Universal API Test Runner
"""
import requests
import time
from typing import List, Dict, Optional
from ..config.models import APIConfig, EndpointConfig, MethodConfig
from ..generators import (
    BoundaryDataGenerator,
    FuzzingDataGenerator,
    RealisticDataGenerator,
    MalformedDataGenerator,
    BusinessLogicGenerator,
    TestCase
)
from ..validators import (
    StatusCodeValidator,
    ResponseTimeValidator,
    HeaderValidator,
    TestResult
)
from ..auth import BearerAuthHandler, BasicAuthHandler, APIKeyAuthHandler


class UniversalAPITestRunner:
    """Universal test runner for any REST API"""

    def __init__(self, api_config: APIConfig):
        """
        Initialize test runner

        Args:
            api_config: API configuration
        """
        self.api_config = api_config
        self.session = self._setup_session()
        self.results: List[TestResult] = []

        # Initialize generators
        self.generators = {
            'boundary': BoundaryDataGenerator(),
            'fuzzing': FuzzingDataGenerator(),
            'realistic': RealisticDataGenerator(),
            'malformed': MalformedDataGenerator(),
            'business': BusinessLogicGenerator()
        }

        # Initialize validators
        self.validators = [
            StatusCodeValidator(),
            ResponseTimeValidator(max_response_time=api_config.max_response_time),
            HeaderValidator()
        ]

    def _setup_session(self) -> requests.Session:
        """Setup HTTP session with authentication and headers"""
        session = requests.Session()

        # Apply global headers
        session.headers.update(self.api_config.headers)

        # Apply authentication
        auth_type = self.api_config.authentication.type.lower()

        if auth_type == 'bearer':
            handler = BearerAuthHandler(self.api_config.authentication)
            session = handler.configure_session(session)
        elif auth_type == 'basic':
            handler = BasicAuthHandler(self.api_config.authentication)
            session = handler.configure_session(session)
        elif auth_type == 'api_key':
            handler = APIKeyAuthHandler(self.api_config.authentication)
            session = handler.configure_session(session)

        return session

    def generate_test_cases(self, strategies: Optional[List[str]] = None) -> List[TestCase]:
        """
        Generate test cases for all endpoints and methods

        Args:
            strategies: List of strategy names to use. If None, use all strategies.

        Returns:
            List of generated test cases
        """
        if strategies is None:
            strategies = list(self.generators.keys())

        all_test_cases = []

        for endpoint in self.api_config.endpoints:
            for method in endpoint.methods:
                for strategy_name in strategies:
                    if strategy_name not in self.generators:
                        print(f"Warning: Unknown strategy '{strategy_name}', skipping")
                        continue

                    generator = self.generators[strategy_name]
                    test_cases = generator.generate_for_method(method, endpoint.path)
                    all_test_cases.extend(test_cases)

        return all_test_cases

    def run_test(self, test_case: TestCase) -> TestResult:
        """
        Execute a single test case

        Args:
            test_case: Test case to execute

        Returns:
            Test result
        """
        result = TestResult(
            test_name=test_case.name,
            expected_status=test_case.expected_status,
            strategy=test_case.strategy,
            method=test_case.method,
            endpoint=test_case.endpoint
        )

        try:
            # Build full URL
            url = f"{self.api_config.base_url}{test_case.endpoint}"

            # Merge headers
            headers = {**self.session.headers, **test_case.headers}

            # Execute request
            start_time = time.time()
            response = self.session.request(
                method=test_case.method,
                url=url,
                json=test_case.data if test_case.method.upper() in ['POST', 'PUT', 'PATCH'] else None,
                params=test_case.query_params,
                headers=headers,
                timeout=self.api_config.timeout
            )
            end_time = time.time()

            # Store response time
            result.response_time = end_time - start_time

            # Validate response
            for validator in self.validators:
                validator.validate(response, test_case, result)

            # If no failures were added, mark as passed
            if not result.failures and result.status != "error":
                result.mark_passed()

        except requests.exceptions.Timeout:
            result.mark_error(f"Request timeout after {self.api_config.timeout}s")
        except requests.exceptions.ConnectionError as e:
            result.mark_error(f"Connection error: {str(e)}")
        except Exception as e:
            result.mark_error(f"Unexpected error: {str(e)}")

        return result

    def run_all_tests(self, strategies: Optional[List[str]] = None) -> Dict[str, any]:
        """
        Run all tests for all configured strategies

        Args:
            strategies: List of strategy names to run. If None, run all strategies.

        Returns:
            Dictionary with aggregated results
        """
        print(f"\n{'='*80}")
        print(f"Universal API Testing Framework")
        print(f"{'='*80}")
        print(f"API: {self.api_config.name}")
        print(f"Base URL: {self.api_config.base_url}")
        print(f"{'='*80}\n")

        # Generate all test cases
        test_cases = self.generate_test_cases(strategies)
        print(f"Generated {len(test_cases)} test cases\n")

        # Group test cases by strategy
        strategy_results = {}
        for strategy in (strategies or self.generators.keys()):
            strategy_results[strategy] = {
                'total_tests': 0,
                'passed': 0,
                'failed': 0,
                'errors': 0,
                'defects_found': 0,
                'execution_time': 0,
                'critical_defects': 0
            }

        # Execute all tests
        total_start_time = time.time()

        for i, test_case in enumerate(test_cases, 1):
            print(f"[{i}/{len(test_cases)}] Running: {test_case.name}...", end=' ')

            result = self.run_test(test_case)
            self.results.append(result)

            # Update strategy statistics
            strategy = test_case.strategy
            if strategy in strategy_results:
                stats = strategy_results[strategy]
                stats['total_tests'] += 1
                stats['execution_time'] += result.response_time

                if result.status == 'passed':
                    stats['passed'] += 1
                    print("PASSED")
                elif result.status == 'failed':
                    stats['failed'] += 1
                    stats['defects_found'] += 1
                    print(f"FAILED: {result.failures[0] if result.failures else 'Unknown'}")
                elif result.status == 'error':
                    stats['errors'] += 1
                    stats['defects_found'] += 1
                    print(f"ERROR: {result.error_message}")

        total_execution_time = time.time() - total_start_time

        # Print summary
        self._print_summary(strategy_results, total_execution_time)

        return {
            'strategies': strategy_results,
            'total_execution_time': total_execution_time,
            'all_results': self.results
        }

    def _print_summary(self, strategy_results: Dict, total_time: float):
        """Print test execution summary"""
        print(f"\n{'='*80}")
        print("TEST EXECUTION SUMMARY")
        print(f"{'='*80}\n")

        print(f"{'Strategy':<20} {'Tests':<8} {'Passed':<8} {'Failed':<8} {'Errors':<8} {'Defects':<10} {'Time(s)':<10}")
        print('-' * 90)

        total_tests = 0
        total_passed = 0
        total_failed = 0
        total_errors = 0
        total_defects = 0

        for strategy, stats in strategy_results.items():
            if stats['total_tests'] > 0:
                print(f"{strategy.capitalize():<20} {stats['total_tests']:<8} {stats['passed']:<8} "
                      f"{stats['failed']:<8} {stats['errors']:<8} {stats['defects_found']:<10} "
                      f"{stats['execution_time']:<10.2f}")

                total_tests += stats['total_tests']
                total_passed += stats['passed']
                total_failed += stats['failed']
                total_errors += stats['errors']
                total_defects += stats['defects_found']

        print('-' * 90)
        print(f"{'TOTAL':<20} {total_tests:<8} {total_passed:<8} {total_failed:<8} "
              f"{total_errors:<8} {total_defects:<10} {total_time:<10.2f}")

        success_rate = (total_passed / total_tests * 100) if total_tests > 0 else 0
        print(f"\nSuccess Rate: {success_rate:.1f}%")
        print(f"Total Execution Time: {total_time:.2f}s")

    def get_results(self) -> List[TestResult]:
        """Get all test results"""
        return self.results

    def get_failures(self) -> List[TestResult]:
        """Get only failed tests"""
        return [r for r in self.results if r.status == 'failed']

    def get_errors(self) -> List[TestResult]:
        """Get only errored tests"""
        return [r for r in self.results if r.status == 'error']
