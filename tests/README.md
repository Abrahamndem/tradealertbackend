# Alarttrade Test Suite

This directory contains tests for the Alarttrade application.

## Test Structure

- `conftest.py`: Shared fixtures and configuration
- `test_config.py`: Configuration validation tests
- `test_database.py`: Database connection and operation tests
- `test_api.py`: API endpoint tests
- `test_state_machine.py`: Trading signal state machine tests
- `test_quality_engine.py`: Quality analysis module tests

## Running Tests

### Prerequisites

1. Install test dependencies:
   ```bash
   pip install -r requirements-test.txt
   ```

2. For tests requiring Docker (PostgreSQL tests):
   - Docker must be installed and running
   - The `testcontainers` package will automatically manage PostgreSQL containers

### Running All Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_state_machine.py -v

# Run tests matching a pattern
pytest -k "state_machine" -v
```

### Test Categories

#### Unit Tests
- `test_config.py`: Tests configuration loading and validation
- `test_state_machine.py`: Tests the trading signal state machine logic
- `test_quality_engine.py`: Tests quality analysis calculations

#### Integration Tests
- `test_database.py`: Tests database connections and operations
- `test_api.py`: Tests API endpoints (requires running application)

### Test Environment

Tests that require a database use the `testcontainers` library to automatically
create and manage ephemeral PostgreSQL containers, ensuring tests run in isolation
without requiring a pre-existing database setup.

### Writing Tests

When adding new tests:
1. Place unit tests in appropriately named files (e.g., `test_module_name.py`)
2. Use fixtures from `conftest.py` for common setup needs
3. Follow the existing test naming conventions and structure
4. For database-related tests, use the `test_db_session` fixture
5. Keep tests focused and independent

## Continuous Integration

These tests are designed to run in CI/CD pipelines to ensure code quality and
prevent regressions.