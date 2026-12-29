# Day 16 – Task 1: Pytest Unit Testing Suites

## Project Overview
A comprehensive Python E-commerce Product Catalogue testing project using Pytest. It validates product operations, input validation, edge cases, performance and code coverage.

## Technologies Used
- Python
- Pytest
- Pytest-Cov
- Coverage.py
- pip-audit

## Project Features
- Product CRUD operation testing
- Input validation testing
- Edge-case testing
- Performance testing with 20,000 products
- Security dependency auditing
- XML test reports
- HTML code coverage reports

## Test Results
- Total tests: 40
- Passed: 40
- Failed: 0
- Execution time: 0.64 seconds
- Code coverage: 100%

## Reports
- reports/test-results.xml
- reports/security-audit.txt
- reports/performance-report.txt
- htmlcov/index.html

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run all tests:

```bash
pytest -v
```

Generate coverage:

```bash
coverage report -m
coverage html
```

Run performance tests:

```bash
pytest tests/test_performance.py -v
```

## Conclusion
Successfully implemented a comprehensive Pytest testing suite with 40 passing tests and 100% code coverage. The project demonstrates unit testing, edge-case validation, performance testing and security auditing.