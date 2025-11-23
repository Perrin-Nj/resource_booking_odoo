# Testing Guide for Resource Booking Module

This document provides instructions on how to execute tests for the Resource Booking module in Odoo.

## Prerequisites

Ensure you have the following installed:

- Python 3.10+
- PostgreSQL 14+
- Odoo 18 Community Edition
- Docker (if using Docker setup)

## Running Tests

### Using Pytest

1. Navigate to the module directory:

   ```bash
   cd resource_booking/addons/resource_booking
   ```

2. Run the tests using pytest:

   ```bash
   pytest --cov=./ --cov-report=html
   ```

   This command will execute all tests and generate a coverage report in HTML format.

### Test Files

The following test files are included in the module:

- `test_booking_model.py`: Contains unit tests for the Booking model.
- `test_timeslot_logic.py`: Contains unit tests for the Timeslot logic.
- `test_booking_api.py`: Contains unit tests for the API endpoints.

### Coverage Reporting

After running the tests, an HTML coverage report will be generated in the `htmlcov` directory. Open `htmlcov/index.html` in a web browser to view the coverage details.

### Code Quality Checks

To ensure PEP-8 compliance, run the following command:

```bash
flake8 .
```

This will check the code for style violations.

## Conclusion

Following these instructions will help you execute tests for the Resource Booking module effectively. Ensure that all tests pass and that the coverage is at least 70% to maintain code quality.