# Trade-offs Report – E-commerce Product Catalogue

## 1. Python Dictionaries
**Advantage:** Fast product lookup using unique IDs.

**Trade-off:** Data is stored in memory and is lost when the application closes.

## 2. Pytest Framework
**Advantage:** Simple and powerful automated testing.

**Trade-off:** Additional test code is required.

## 3. Code Coverage
**Advantage:** Helps identify untested source code.

**Trade-off:** 100% coverage does not guarantee that every possible defect has been found.

## 4. Performance
**Advantage:** The catalogue can handle 20,000 products in the performance test.

**Trade-off:** Actual performance depends on hardware and workload.

## 5. Modular Architecture
**Advantage:** Easier maintenance and debugging.

**Trade-off:** Requires multiple files and modules.

## 6. Security Considerations
- Validate all product inputs.
- Reject negative prices and stock values.
- Reject invalid product IDs.
- Avoid executing untrusted input.
- Do not store sensitive customer information.