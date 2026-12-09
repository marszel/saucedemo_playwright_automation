# SauceDemo Automation

End-to-end test automation project for the **SauceDemo** web application, built with **Python**, **Playwright**, and **Pytest** using the **Page Object Model (POM)** design pattern.

## Project Documentation
* [Master Test Plan](docs/TEST_PLAN.md)
* [Test Cases Specification](docs/TEST_CASES.md)

## Project Structure
```text
├── docs/               # Test plan and test case specifications
├── pages/              # Page Object classes (locators and page actions)
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── tests/              # Automated test suites grouped by feature
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_inventory.py
│   └── test_login.py
├── config.py           # Base URL and test credentials
├── conftest.py         # Pytest fixtures and Playwright configuration
└── pytest.ini          # Pytest execution options
```

## Setup & Installation
1. Clone the repository and navigate to the project folder:
   ```bash
   git clone https://github.com/marszel/saucedemo_playwright_automation.git
   cd saucedemo_playwright_automation
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies and Playwright browsers:
   ```bash
   pip install pytest-playwright
   playwright install chromium
   ```

## Running Tests
Run all 17 test cases in Chromium (configured in `pytest.ini`):
```bash
pytest -v
```