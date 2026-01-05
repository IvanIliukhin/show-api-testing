"""
JSON report generator
"""
import json
from datetime import datetime
from typing import List, Dict
from pathlib import Path
from ..validators.base import TestResult


class JSONReporter:
    """Generates JSON format reports"""

    def generate(self, results: List[TestResult], api_name: str, output_file: str = None) -> str:
        """
        Generate JSON report

        Args:
            results: List of test results
            api_name: Name of the API being tested
            output_file: Optional output file path

        Returns:
            Path to generated report file
        """
        # Calculate statistics
        total_tests = len(results)
        passed = sum(1 for r in results if r.status == 'passed')
        failed = sum(1 for r in results if r.status == 'failed')
        errors = sum(1 for r in results if r.status == 'error')
        defects_found = sum(1 for r in results if r.is_defect())

        # Group by strategy
        strategy_stats = {}
        for result in results:
            strategy = result.strategy
            if strategy not in strategy_stats:
                strategy_stats[strategy] = {
                    'total': 0,
                    'passed': 0,
                    'failed': 0,
                    'errors': 0,
                    'defects': 0
                }

            strategy_stats[strategy]['total'] += 1
            if result.status == 'passed':
                strategy_stats[strategy]['passed'] += 1
            elif result.status == 'failed':
                strategy_stats[strategy]['failed'] += 1
                strategy_stats[strategy]['defects'] += 1
            elif result.status == 'error':
                strategy_stats[strategy]['errors'] += 1
                strategy_stats[strategy]['defects'] += 1

        # Build report data
        report_data = {
            'timestamp': datetime.now().isoformat(),
            'api_name': api_name,
            'summary': {
                'total_tests': total_tests,
                'passed': passed,
                'failed': failed,
                'errors': errors,
                'defects_found': defects_found,
                'success_rate': (passed / total_tests * 100) if total_tests > 0 else 0
            },
            'strategy_statistics': strategy_stats,
            'test_results': [
                {
                    'test_name': r.test_name,
                    'status': r.status,
                    'strategy': r.strategy,
                    'method': r.method,
                    'endpoint': r.endpoint,
                    'expected_status': r.expected_status,
                    'actual_status': r.actual_status,
                    'response_time': r.response_time,
                    'failures': r.failures,
                    'warnings': r.warnings,
                    'error_message': r.error_message,
                    'timestamp': r.timestamp
                }
                for r in results
            ]
        }

        # Determine output file
        if output_file is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = f"test_report_{timestamp}.json"

        # Write to file
        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)

        return str(output_path)

    def generate_comparison_report(self, strategy_results: Dict, output_file: str = None) -> str:
        """
        Generate comparison report between strategies

        Args:
            strategy_results: Dictionary with strategy statistics
            output_file: Optional output file path

        Returns:
            Path to generated report file
        """
        report_data = {
            'timestamp': datetime.now().isoformat(),
            'report_type': 'strategy_comparison',
            'strategies': strategy_results
        }

        if output_file is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = f"strategy_comparison_{timestamp}.json"

        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)

        return str(output_path)
