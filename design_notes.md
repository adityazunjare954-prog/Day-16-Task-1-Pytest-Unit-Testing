# Design Notes – E-commerce Product Catalogue

## 1. Project Overview
This project implements an E-commerce Product Catalogue using Python.
It supports product creation, searching, updating, deletion and validation.

## 2. Architecture
The project follows a modular architecture.

- catalogue.py: Manages product operations.
- validators.py: Validates product information.
- exceptions.py: Defines custom exceptions.
- tests/: Contains automated test suites.
- reports/: Stores test and performance reports.

## 3. Data Structure
Python dictionaries are used to store products.
Product IDs act as unique dictionary keys.

## 4. Validation
The application validates:
- Product ID
- Product name
- Product price
- Product category
- Product stock

## 5. Testing Strategy
Pytest is used for unit and edge-case testing.

## 6. Code Coverage
Pytest-cov generates coverage reports.
The project achieved 100% code coverage in the measured source modules.

## 7. Performance
A performance test checks the catalogue's ability to handle 20,000 products.

## 8. Error Handling
Custom exceptions handle invalid products, duplicate products and missing products.