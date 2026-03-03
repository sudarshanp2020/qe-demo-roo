# GreenKart E-commerce Website - Python Playwright Test Suite

Comprehensive automated test suite for the GreenKart e-commerce website using Python Playwright.

## 🎯 Website Under Test

**URL:** https://rahulshettyacademy.com/seleniumPractise/#/

GreenKart is an e-commerce platform for purchasing vegetables, fruits, and nuts online.

## 📋 Test Coverage

This test suite provides comprehensive coverage for:

### 1. Homepage Tests ([`TestGreenKartHomepage`](tests/test_greenkart.py))
- ✅ Homepage loads successfully with correct title
- ✅ Product catalog displays correctly
- ✅ All essential elements are visible (search box, cart, navigation)

### 2. Search Functionality Tests ([`TestSearchFunctionality`](tests/test_greenkart.py))
- ✅ Search filters products by keyword
- ✅ Search with multiple results
- ✅ Search with no results
- ✅ Clear search shows all products

### 3. Add to Cart Tests ([`TestAddToCart`](tests/test_greenkart.py))
- ✅ Add single item to cart
- ✅ Add multiple items to cart
- ✅ Cart icon updates correctly

### 4. Cart Page Tests ([`TestCartPage`](tests/test_greenkart.py))
- ✅ Navigate to cart page
- ✅ Cart displays added items correctly
- ✅ Correct price and quantity display
- ✅ Cart total calculation
- ✅ Promo code section exists
- ✅ Place order button functionality

### 5. End-to-End Tests ([`TestEndToEndWorkflow`](tests/test_greenkart.py))
- ✅ Complete purchase flow (search → add to cart → checkout)
- ✅ Multiple products checkout workflow

## 🛠️ Tech Stack

- **Python**: 3.8+
- **Playwright**: 1.48.0 - Browser automation
- **Pytest**: 8.3.4 - Testing framework
- **pytest-playwright**: 0.5.2 - Pytest plugin for Playwright

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/sudarshanp2020/qe-demo-roo.git
   cd qe-demo-roo
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers**
   ```bash
   playwright install chromium
   ```

## 🚀 Running Tests

### Run all tests
```bash
pytest
```

### Run tests with verbose output
```bash
pytest -v
```

### Run tests in parallel (faster execution)
```bash
pytest -n auto
```

### Run specific test class
```bash
pytest tests/test_greenkart.py::TestSearchFunctionality
```

### Run specific test
```bash
pytest tests/test_greenkart.py::TestSearchFunctionality::test_search_filters_products_by_keyword
```

### Generate HTML report
```bash
pytest --html=report.html --self-contained-html
```

### Run tests in headed mode (see browser)
```bash
pytest --headed
```

## 📁 Project Structure

```
qe-demo-roo/
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest fixtures and configuration
│   └── test_greenkart.py        # Main test file with all test cases
├── .gitignore                   # Git ignore file
├── pytest.ini                   # Pytest configuration
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🧪 Test Execution Examples

```bash
# Run only cart-related tests (if markers are added)
pytest -m cart

# Run only end-to-end tests
pytest -k "test_complete_purchase_flow or test_add_multiple_products"

# Run with specific browser
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit

# Run in headless mode (default)
pytest --headless
```

## 📊 Test Results

After running tests, you'll see output like:

```
============================= test session starts ==============================
platform darwin -- Python 3.11.5, pytest-8.3.4, pluggy-1.5.0
rootdir: /path/to/qe-demo-roo
configfile: pytest.ini
testpaths: tests
plugins: playwright-0.5.2, html-4.1.1, xdist-3.6.1
collected 19 items

tests/test_greenkart.py::TestGreenKartHomepage::test_homepage_loads_successfully PASSED
tests/test_greenkart.py::TestGreenKartHomepage::test_product_catalog_displays_correctly PASSED
tests/test_greenkart.py::TestSearchFunctionality::test_search_filters_products_by_keyword PASSED
...

============================== 19 passed in 45.23s ==============================
```

## 🔧 Configuration

### Browser Configuration
Browser settings can be modified in [`tests/conftest.py`](tests/conftest.py):
- Viewport size: 1280x720 (default)
- Headless mode: True (default)
- Browser: Chromium (default)

### Pytest Configuration
Pytest settings are in [`pytest.ini`](pytest.ini):
- Test discovery patterns
- Output formatting
- Logging configuration
- Custom markers

## 🐛 Troubleshooting

### Issue: Playwright browsers not installed
**Solution:**
```bash
playwright install chromium
```

### Issue: Tests failing due to timeout
**Solution:** Increase timeout in conftest.py or specific tests:
```python
page.wait_for_load_state("networkidle", timeout=10000)
```

### Issue: Tests failing intermittently
**Solution:** Add appropriate waits in tests:
```python
page.wait_for_timeout(500)  # Wait for 500ms
page.wait_for_selector("selector")  # Wait for element
```

## 📝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-tests`)
3. Commit your changes (`git commit -m 'Add new tests'`)
4. Push to the branch (`git push origin feature/new-tests`)
5. Create a Pull Request

## 🔗 Useful Links

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [GreenKart Website](https://rahulshettyacademy.com/seleniumPractise/)

## 📄 License

This project is for educational and testing purposes.

## 👤 Author

**Sudarshan Prasad**
- GitHub: [@sudarshanp2020](https://github.com/sudarshanp2020)
- Repository: [qe-demo-roo](https://github.com/sudarshanp2020/qe-demo-roo)

---

**Happy Testing! 🚀**