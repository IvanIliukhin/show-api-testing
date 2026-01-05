"""
CLI interface for Universal API Testing Framework
"""
import sys
from pathlib import Path
from .config import APIConfigLoader
from .runners import UniversalAPITestRunner
from .reporting import JSONReporter


def main():
    """Main CLI entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Universal API Testing Framework',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run all tests
  python -m src.cli test -c configs/jsonplaceholder.yaml

  # Run specific strategies
  python -m src.cli test -c configs/api.yaml -s boundary -s fuzzing

  # Specify output file
  python -m src.cli test -c configs/api.yaml -o my_report.json
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Test command
    test_parser = subparsers.add_parser('test', help='Run API tests')
    test_parser.add_argument(
        '-c', '--config',
        required=True,
        help='Path to API configuration file (YAML)'
    )
    test_parser.add_argument(
        '-s', '--strategy',
        action='append',
        choices=['boundary', 'fuzzing', 'realistic', 'malformed', 'business'],
        help='Testing strategy to run (can be specified multiple times)'
    )
    test_parser.add_argument(
        '-o', '--output',
        default=None,
        help='Output file for test report (JSON)'
    )

    # List command
    list_parser = subparsers.add_parser('list', help='List available configurations')

    # Info command
    info_parser = subparsers.add_parser('info', help='Show API configuration info')
    info_parser.add_argument(
        '-c', '--config',
        required=True,
        help='Path to API configuration file'
    )

    args = parser.parse_args()

    if args.command == 'test':
        run_tests(args)
    elif args.command == 'list':
        list_configs()
    elif args.command == 'info':
        show_info(args)
    else:
        parser.print_help()


def run_tests(args):
    """Run API tests"""
    try:
        # Load configuration
        print(f"Loading configuration from: {args.config}")
        loader = APIConfigLoader()
        config = loader.load(args.config)

        print(f"Configuration loaded: {config.name}")
        print(f"Base URL: {config.base_url}")
        print(f"Endpoints: {len(config.endpoints)}")

        # Create and run tests
        runner = UniversalAPITestRunner(config)

        strategies = args.strategy if args.strategy else None
        if strategies:
            print(f"Running strategies: {', '.join(strategies)}")
        else:
            print("Running all available strategies")

        results = runner.run_all_tests(strategies=strategies)

        # Generate report
        reporter = JSONReporter()
        report_file = reporter.generate(
            results=runner.get_results(),
            api_name=config.name,
            output_file=args.output
        )

        print(f"\nReport saved to: {report_file}")

        # Exit with error code if there were failures
        if results['strategies']:
            total_failed = sum(s.get('failed', 0) + s.get('errors', 0)
                             for s in results['strategies'].values())
            if total_failed > 0:
                sys.exit(1)

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


def list_configs():
    """List available configuration files"""
    configs_dir = Path('configs')

    if not configs_dir.exists():
        print("No configs directory found")
        return

    yaml_files = list(configs_dir.glob('*.yaml')) + list(configs_dir.glob('*.yml'))

    if not yaml_files:
        print("No configuration files found in configs/")
        return

    print("Available configurations:")
    for config_file in yaml_files:
        print(f"  - {config_file}")


def show_info(args):
    """Show API configuration information"""
    try:
        loader = APIConfigLoader()
        config = loader.load(args.config)

        print(f"\nAPI Configuration: {config.name}")
        print(f"{'='*60}")
        print(f"Base URL: {config.base_url}")
        print(f"Version: {config.version}")
        print(f"Authentication: {config.authentication.type}")
        print(f"Timeout: {config.timeout}s")
        print(f"Max Response Time: {config.max_response_time}s")

        print(f"\nEndpoints ({len(config.endpoints)}):")
        for endpoint in config.endpoints:
            print(f"\n  {endpoint.name}: {endpoint.path}")
            for method in endpoint.methods:
                print(f"    - {method.type} (expected: {method.expected_status})")
                if method.required_fields:
                    print(f"      Required fields: {', '.join(f.name for f in method.required_fields)}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
